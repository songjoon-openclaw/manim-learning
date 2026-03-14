import pytest
from unittest.mock import patch, MagicMock
import os
from youtube_downloader import YouTubeDownloader, DownloadError, InvalidURLError, AgeRestrictedError

class MockCompletedProcess:
    def __init__(self, returncode, stdout="", stderr=""):
        self.returncode = returncode
        self.stdout = stdout.encode('utf-8')
        self.stderr = stderr.encode('utf-8')

@pytest.fixture
def mock_subprocess_run():
    with patch('subprocess.run') as mock_run:
        yield mock_run

def test_download_mp4_video_success(mock_subprocess_run):
    mock_subprocess_run.return_value = MockCompletedProcess(0, stdout="[download] 100% of 10.00MiB in 00:00")
    downloader = YouTubeDownloader()
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    output_path = "/tmp/video_test"
    downloader.download_video(url, output_path, format="mp4")

    mock_subprocess_run.assert_called_once()
    args = mock_subprocess_run.call_args[0][0]
    assert "yt-dlp" in args[0]
    assert url in args
    assert "-f" in args and "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best" in args
    assert "--output" in args and f"{output_path}/%(title)s.%(ext)s" in args
    assert "--progress" in args

def test_download_mp3_audio_success(mock_subprocess_run):
    mock_subprocess_run.return_value = MockCompletedProcess(0, stdout="[download] 100% of 5.00MiB in 00:00")
    downloader = YouTubeDownloader()
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    output_path = "/tmp/audio_test"
    downloader.download_audio(url, output_path)

    mock_subprocess_run.assert_called_once()
    args = mock_subprocess_run.call_args[0][0]
    assert "yt-dlp" in args[0]
    assert url in args
    assert "--extract-audio" in args
    assert "--audio-format" in args and "mp3" in args
    assert "--output" in args and f"{output_path}/%(title)s.%(ext)s" in args
    assert "--progress" in args

def test_download_subtitles_success(mock_subprocess_run):
    mock_subprocess_run.return_value = MockCompletedProcess(0, stdout="[info] Writing video subtitles to...")
    downloader = YouTubeDownloader()
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    output_path = "/tmp/subs_test"
    downloader.download_subtitles(url, output_path, lang="en")

    mock_subprocess_run.assert_called_once()
    args = mock_subprocess_run.call_args[0][0]
    assert "yt-dlp" in args[0]
    assert url in args
    assert "--write-subs" in args
    assert "--sub-lang" in args and "en" in args
    assert "--output" in args and f"{output_path}/%(title)s.%(ext)s" in args
    assert "--skip-download" in args

def test_download_playlist_success(mock_subprocess_run):
    mock_subprocess_run.return_value = MockCompletedProcess(0, stdout="[download] Downloading playlist...")
    downloader = YouTubeDownloader()
    playlist_url = "https://www.youtube.com/playlist?list=PLsomeplaylistid"
    output_path = "/tmp/playlist_test"
    downloader.download_playlist(playlist_url, output_path, format="mp4")

    mock_subprocess_run.assert_called_once()
    args = mock_subprocess_run.call_args[0][0]
    assert "yt-dlp" in args[0]
    assert playlist_url in args
    assert "--yes-playlist" in args
    assert "-f" in args and "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best" in args
    assert "--output" in args

def test_invalid_url_error_handling(mock_subprocess_run):
    mock_subprocess_run.return_value = MockCompletedProcess(1, stderr="ERROR: No such video")
    downloader = YouTubeDownloader()
    url = "https://www.youtube.com/watch?v=invalid"
    output_path = "/tmp/err_test"

    with pytest.raises(InvalidURLError):
        downloader.download_video(url, output_path)

def test_age_restricted_error_handling(mock_subprocess_run):
    mock_subprocess_run.return_value = MockCompletedProcess(1, stderr="ERROR: This video is age restricted.")
    downloader = YouTubeDownloader()
    url = "https://www.youtube.com/watch?v=agerestricted"
    output_path = "/tmp/err_test"

    with pytest.raises(AgeRestrictedError):
        downloader.download_video(url, output_path)

def test_general_download_error_handling(mock_subprocess_run):
    mock_subprocess_run.return_value = MockCompletedProcess(1, stderr="ERROR: General download failure")
    downloader = YouTubeDownloader()
    url = "https://www.youtube.com/watch?v=validbutfails"
    output_path = "/tmp/err_test"

    with pytest.raises(DownloadError):
        downloader.download_video(url, output_path)
