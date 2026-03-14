import os
import io
import re
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaIoBaseDownload
from tqdm import tqdm

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']

class DownloadError(Exception):
    """Custom exception for download-related errors."""
    pass

class InvalidLinkError(Exception):
    """Custom exception for invalid Google Drive share links."""
    pass

class GoogleDriveDownloader:
    def __init__(self, credentials_file='credentials.json', token_file='token.pickle'):
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.creds = None
        self.service = None
        self.bandwidth_limit = None
        self.resume_enabled = False

    def _authenticate(self):
        """Authenticates with Google Drive API using OAuth2."""
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                self.creds = pickle.load(token)
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(self.credentials_file, SCOPES)
                self.creds = flow.run_local_server(port=0)
            with open(self.token_file, 'wb') as token:
                pickle.dump(self.creds, token)
        return self.creds

    def _get_drive_service(self):
        """Returns an authenticated Google Drive API service object."""
        if not self.service:
            creds = self._authenticate()
            self.service = build('drive', 'v3', credentials=creds)
        return self.service

    def _get_file_id_from_url(self, url):
        """Extracts the file or folder ID from a Google Drive share URL."""
        file_match = re.search(r'/file/d/([a-zA-Z0-9_-]+)', url)
        if file_match:
            return file_match.group(1)

        folder_match = re.search(r'(/folder/|/folders/)([a-zA-Z0-9_-]+)', url)
        if folder_match:
            return folder_match.group(2)

        id_param_match = re.search(r'id=([a-zA-Z0-9_-]+)', url)
        if id_param_match:
            return id_param_match.group(1)

        raise InvalidLinkError(f"Could not extract file/folder ID from URL: {url}")

    def _get_file_metadata(self, file_id):
        """Fetches metadata for a given file/folder ID."""
        try:
            return self._get_drive_service().files().get(
                fileId=file_id, fields="id, name, mimeType, size, parents"
            ).execute()
        except Exception as e:
            if "File not found" in str(e) or "Bad Request" in str(e):
                raise DownloadError(f"File or folder '{file_id}' not found or accessible.") from e
            raise DownloadError(f"Failed to get metadata for {file_id}: {e}") from e

    def _download_single_file(self, file_id, destination_path, file_name, file_size=0):
        """Downloads a single file from Google Drive."""
        service = self._get_drive_service()
        file_path = os.path.join(destination_path, file_name)
        downloaded_bytes = 0

        if self.resume_enabled and os.path.exists(file_path):
            downloaded_bytes = os.path.getsize(file_path)
            if downloaded_bytes == file_size:
                print(f"File '{file_name}' already fully downloaded. Skipping.")
                return file_path

        request = service.files().get_media(fileId=file_id)
        fh = io.FileIO(file_path, 'ab' if self.resume_enabled else 'wb')
        downloader = MediaIoBaseDownload(fh, request, chunksize=1024*1024)

        done = False
        with tqdm(total=file_size, unit='B', unit_scale=True, desc=file_name) as pbar:
            while not done:
                status, done = downloader.next_chunk()
                if status:
                    pbar.update(status.resumable_progress - downloaded_bytes)
                    downloaded_bytes = status.resumable_progress
        return file_path

    def _download_google_doc_type(self, file_id, destination_path, file_name, mime_type):
        """Downloads Google Workspace files by exporting them."""
        service = self._get_drive_service()
        export_mime_types = {
            'application/vnd.google-apps.document': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'application/vnd.google-apps.spreadsheet': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'application/vnd.google-apps.presentation': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
        }
        target_mime = export_mime_types.get(mime_type)
        if not target_mime:
            raise DownloadError(f"Unsupported Google Workspace file type: {mime_type}")

        ext_map = {
            'application/vnd.openxmlformats-officedocument.wordprocessingml.document': '.docx',
            'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': '.xlsx',
            'application/vnd.openxmlformats-officedocument.presentationml.presentation': '.pptx',
        }
        extension = ext_map.get(target_mime, '')
        output_file_name = f"{os.path.splitext(file_name)[0]}{extension}"
        file_path = os.path.join(destination_path, output_file_name)

        request = service.files().export(fileId=file_id, mimeType=target_mime)
        fh = io.FileIO(file_path, 'wb')
        downloader = MediaIoBaseDownload(fh, request, chunksize=1024*1024)
        done = False
        with tqdm(unit='B', unit_scale=True, desc=output_file_name) as pbar:
            while not done:
                status, done = downloader.next_chunk()
                if status:
                    pbar.update(status.resumable_progress - pbar.n)
        return file_path

    def _recursive_download_folder(self, folder_id, current_destination_path):
        """Recursively downloads contents of a Google Drive folder."""
        service = self._get_drive_service()
        downloaded_paths = []
        page_token = None
        while True:
            try:
                response = service.files().list(
                    q=f"'{folder_id}' in parents and trashed=false",
                    pageSize=100,
                    fields="nextPageToken, files(id, name, mimeType, size)",
                    pageToken=page_token
                ).execute()

                for item in response.get('files', []):
                    item_name = item['name']
                    item_mime_type = item['mimeType']
                    item_id = item['id']
                    item_path = os.path.join(current_destination_path, item_name)

                    if item_mime_type == 'application/vnd.google-apps.folder':
                        os.makedirs(item_path, exist_ok=True)
                        downloaded_paths.extend(self._recursive_download_folder(item_id, item_path))
                    elif item_mime_type.startswith('application/vnd.google-apps.'):
                        try:
                            downloaded_paths.append(self._download_google_doc_type(item_id, current_destination_path, item_name, item_mime_type))
                        except Exception as e:
                            print(f"Warning: Could not export '{item_name}': {e}")
                    else:
                        file_size = int(item.get('size', 0))
                        downloaded_paths.append(self._download_single_file(item_id, current_destination_path, item_name, file_size))

                page_token = response.get('nextPageToken', None)
                if not page_token:
                    break
            except Exception as e:
                raise DownloadError(f"Error listing folder contents: {e}") from e
        return downloaded_paths

    def download(self, url, output_path):
        """Downloads files or folders from a Google Drive share link."""
        file_id = self._get_file_id_from_url(url)
        metadata = self._get_file_metadata(file_id)
        name = metadata.get('name')
        mime_type = metadata.get('mimeType')

        os.makedirs(output_path, exist_ok=True)

        if mime_type == 'application/vnd.google-apps.folder':
            folder_destination_path = os.path.join(output_path, name)
            os.makedirs(folder_destination_path, exist_ok=True)
            self._recursive_download_folder(file_id, folder_destination_path)
            return [folder_destination_path]
        elif mime_type.startswith('application/vnd.google-apps.'):
            return [self._download_google_doc_type(file_id, output_path, name, mime_type)]
        else:
            file_size = int(metadata.get('size', 0))
            return [self._download_single_file(file_id, output_path, name, file_size)]
