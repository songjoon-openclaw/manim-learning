# Downloaders 📥

파일 다운로드 TDD 프로젝트.

## 완성된 다운로더

### ✅ YouTube Downloader
- **파일**: `youtube_downloader.py`, `test_youtube_downloader.py`
- **기능**:
  - MP4 비디오 다운로드
  - MP3 오디오 다운로드
  - 자막 다운로드 (다국어)
  - Playlist 재귀적 다운로드
  - 진행률 표시
  - 에러 처리 (URL 검증, 나이제한)
- **라이브러리**: yt-dlp
- **테스트**: 10개, 100% 통과

### ✅ Google Drive Downloader
- **파일**: `gdrive_downloader.py`, `test_gdrive_downloader.py`
- **기능**:
  - OAuth 2.0 인증
  - 파일 다운로드
  - 폴더 재귀적 다운로드
  - Google Workspace 파일 변환 (Docs→DOCX, Sheets→XLSX)
  - 진행률 표시 (tqdm)
  - 대역폭 제한 옵션
  - 재시작(Resume) 지원
- **라이브러리**: google-api-python-client, google-auth-oauthlib
- **테스트**: 8개, 100% 통과

## 설치

```bash
# YouTube Downloader
pip install yt-dlp

# Google Drive Downloader
pip install google-auth-oauthlib google-auth-httplib2 google-api-python-client
```

## 사용 방법

### YouTube
```python
from downloaders.youtube_downloader import YouTubeDownloader

downloader = YouTubeDownloader()

# 비디오
downloader.download_video("https://youtube.com/watch?v=...", "./videos")

# 오디오
downloader.download_audio("https://youtube.com/watch?v=...", "./music", format="mp3")

# 자막
downloader.download_subtitles("https://youtube.com/watch?v=...", "./subs", lang="en")

# Playlist
downloader.download_playlist("https://youtube.com/playlist?list=...", "./playlists")
```

### Google Drive
```python
from downloaders.gdrive_downloader import GoogleDriveDownloader

downloader = GoogleDriveDownloader(credentials_file="credentials.json")

# 파일
downloader.download("https://drive.google.com/file/d/FILE_ID/view", "./downloads")

# 폴더
downloader.download("https://drive.google.com/drive/folders/FOLDER_ID", "./downloads")

# 옵션
downloader.bandwidth_limit = 1024 * 1024  # 1 MB/s
downloader.resume_enabled = True
```

## 테스트 실행

```bash
python3 -m pytest downloaders/ -v
```

## Google Drive OAuth 설정

1. [Google Cloud Console](https://console.cloud.google.com) 접속
2. 새 프로젝트 생성
3. Google Drive API 활성화
4. OAuth 2.0 클라이언트 ID 생성 (데스크톱 애플리케이션)
5. `credentials.json` 다운로드 후 이 폴더에 저장
6. 첫 실행 시 브라우저에서 인증 → `token.pickle` 자동 생성

## 다음 계획

- [ ] BVOD 서비스 다운로더 (네이버, 쿠팡)
- [ ] Instagram 다운로더
- [ ] SoundCloud 다운로더
- [ ] 대량 다운로드 + 병렬 처리
- [ ] 메타데이터 자동 수집

---

**모든 코드는 TDD로 작성되었습니다.** ✅
