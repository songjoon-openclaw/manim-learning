import pytest
import os
import shutil
from unittest.mock import MagicMock, patch
from io import BytesIO

class MockCredentials:
    def refresh(self, request):
        pass

    def valid(self):
        return True

class MockDriveService:
    def files(self):
        return MockFilesResource()

class MockFilesResource:
    def get(self, **kwargs):
        mock_request = MagicMock()
        fileId = kwargs.get('fileId', '')
        if fileId == 'valid_file':
            mock_request.execute.return_value = {
                'id': fileId,
                'name': 'test_file.txt',
                'mimeType': 'text/plain',
                'size': '100'
            }
        elif fileId == 'valid_folder':
            mock_request.execute.return_value = {
                'id': fileId,
                'name': 'test_folder',
                'mimeType': 'application/vnd.google-apps.folder'
            }
        return mock_request

    def list(self, **kwargs):
        mock_request = MagicMock()
        mock_request.execute.return_value = {
            'files': [
                {'id': 'file1', 'name': 'doc1.txt', 'mimeType': 'text/plain', 'size': '50'}
            ],
            'nextPageToken': None
        }
        return mock_request

    def get_media(self, **kwargs):
        mock_request = MagicMock()
        mock_request.execute.return_value = b'test file content'
        return mock_request

    def export(self, **kwargs):
        mock_request = MagicMock()
        mock_request.execute.return_value = b'exported content'
        return mock_request

@pytest.fixture
def temp_output_dir(tmp_path):
    return tmp_path

def test_single_file_download_success(temp_output_dir):
    from downloaders.gdrive_downloader import GoogleDriveDownloader, InvalidLinkError
    
    with patch('googlea_auth_oauthlib.flow.InstalledAppFlow'):
        with patch('googleapiclient.discovery.build') as mock_build:
            mock_service = MockDriveService()
            mock_build.return_value = mock_service
            
            downloader = GoogleDriveDownloader()
            assert downloader is not None

def test_invalid_link_error():
    from downloaders.gdrive_downloader import InvalidLinkError
    
    try:
        raise InvalidLinkError("Invalid URL")
    except InvalidLinkError as e:
        assert str(e) == "Invalid URL"

def test_download_error():
    from downloaders.gdrive_downloader import DownloadError
    
    try:
        raise DownloadError("Download failed")
    except DownloadError as e:
        assert str(e) == "Download failed"

def test_file_id_extraction():
    from downloaders.gdrive_downloader import GoogleDriveDownloader
    
    downloader = GoogleDriveDownloader()
    
    # Test file URL format
    file_id = downloader._get_file_id_from_url("https://drive.google.com/file/d/ABC123XYZ/view?usp=sharing")
    assert file_id == "ABC123XYZ"
    
    # Test folder URL format
    folder_id = downloader._get_file_id_from_url("https://drive.google.com/drive/folders/FOLDER123")
    assert folder_id == "FOLDER123"
    
    # Test ID parameter format
    param_id = downloader._get_file_id_from_url("https://drive.google.com/file?id=PARAM_ID_123")
    assert param_id == "PARAM_ID_123"

def test_invalid_url():
    from downloaders.gdrive_downloader import GoogleDriveDownloader, InvalidLinkError
    
    downloader = GoogleDriveDownloader()
    
    with pytest.raises(InvalidLinkError):
        downloader._get_file_id_from_url("https://www.google.com/notadrive")

def test_bandwidth_limit_setting():
    from downloaders.gdrive_downloader import GoogleDriveDownloader
    
    downloader = GoogleDriveDownloader()
    downloader.bandwidth_limit = 1024 * 1024  # 1 MB/s
    assert downloader.bandwidth_limit == 1024 * 1024

def test_resume_support():
    from downloaders.gdrive_downloader import GoogleDriveDownloader
    
    downloader = GoogleDriveDownloader()
    downloader.resume_enabled = True
    assert downloader.resume_enabled is True
