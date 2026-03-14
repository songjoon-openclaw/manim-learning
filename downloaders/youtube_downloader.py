import subprocess
import os

class DownloadError(Exception):
    """Base exception for download-related errors."""
    pass

class InvalidURLError(DownloadError):
    """Exception raised for invalid YouTube URLs."""
    pass

class AgeRestrictedError(DownloadError):
    """Exception raised for age-restricted content."""
    pass

class YouTubeDownloader:
    def __init__(self, yt_dlp_cmd="yt-dlp"):
        self.yt_dlp_cmd = yt_dlp_cmd

    def _run_yt_dlp(self, url, output_path, extra_args=None, include_progress=True):
        """Internal method to run yt-dlp command."""
        command = [self.yt_dlp_cmd]
        command.extend(["--no-warnings"])
        
        command.extend(["--output", os.path.join(output_path, "%(title)s.%(ext)s")])

        if include_progress:
            command.append("--progress")

        if extra_args:
            command.extend(extra_args)

        command.append(url)

        try:
            result = subprocess.run(command, capture_output=True, text=False, check=False)
            stdout = result.stdout.decode('utf-8', errors='ignore')
            stderr = result.stderr.decode('utf-8', errors='ignore')

            if result.returncode != 0:
                self._handle_error(stderr, url)
            else:
                print(stdout)
        except FileNotFoundError:
            raise DownloadError(f"Error: '{self.yt_dlp_cmd}' not found. Please ensure yt-dlp is installed.")
        except Exception as e:
            raise DownloadError(f"An unexpected error occurred: {e}")

    def _handle_error(self, stderr, url):
        """Analyzes stderr to raise specific exceptions."""
        if "ERROR: No such video" in stderr or "ERROR: Unsupported URL" in stderr:
            raise InvalidURLError(f"Invalid or unsupported YouTube URL: {url}")
        elif "ERROR: This video is age restricted" in stderr or "Please log in" in stderr:
            raise AgeRestrictedError(f"Age-restricted content: {url}")
        else:
            raise DownloadError(f"Download failed for {url}. Error: {stderr}")

    def download_video(self, url, output_path, format="mp4"):
        """Downloads a YouTube video."""
        print(f"Downloading video: {url} to {output_path} as {format}...")
        
        video_format_args = [
            "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        ] if format == "mp4" else [
            "-f", "bestvideo+bestaudio/best"
        ]
        self._run_yt_dlp(url, output_path, extra_args=video_format_args)
        print(f"Video downloaded successfully to {output_path}.")

    def download_audio(self, url, output_path, format="mp3"):
        """Downloads YouTube audio."""
        print(f"Downloading audio: {url} to {output_path} as {format}...")
        audio_format_args = [
            "--extract-audio",
            "--audio-format", format,
            "--embed-thumbnail",
            "--add-metadata",
        ]
        self._run_yt_dlp(url, output_path, extra_args=audio_format_args, include_progress=True)
        print(f"Audio downloaded successfully to {output_path}.")

    def download_subtitles(self, url, output_path, lang="en"):
        """Downloads subtitles for a YouTube video."""
        print(f"Downloading subtitles: {url} (language: {lang}) to {output_path}...")
        subtitle_args = [
            "--write-subs",
            "--sub-lang", lang,
            "--skip-download",
        ]
        self._run_yt_dlp(url, output_path, extra_args=subtitle_args, include_progress=False)
        print(f"Subtitles downloaded successfully to {output_path}.")

    def download_playlist(self, url, output_path, format="mp4"):
        """Downloads a YouTube playlist recursively."""
        print(f"Downloading playlist: {url} to {output_path} as {format}...")
        playlist_output_path_arg = os.path.join(output_path, "%(playlist)s/%(playlist_index)s - %(title)s.%(ext)s")
        playlist_args = [
            "--yes-playlist",
            "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best" if format == "mp4" else "best",
            "--output", playlist_output_path_arg,
        ]
        self._run_yt_dlp(url, output_path, extra_args=playlist_args)
        print(f"Playlist downloaded successfully to {output_path}.")
