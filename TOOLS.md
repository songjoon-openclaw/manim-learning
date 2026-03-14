# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

## Video Rendering (Korean)

- Default Korean subtitle/font policy: always render with a Korean-capable font to avoid tofu/mojibake.
- Preferred font: `Noto Sans CJK KR`.
- FFmpeg subtitles filter default:
  - `subtitles=<file.srt>:charenc=UTF-8:force_style='FontName=Noto Sans CJK KR'`
- If `FontName` lookup fails, use explicit `fontfile=/path/to/NotoSansCJK-Regular.ttc`.
- Ensure host has Korean fonts installed (e.g., `fonts-noto-cjk`).

## Gemini API Models (2026-03-14 기준)

사용 가능한 모델들과 한도:

| 모델명 | 종류 | RPM | TPM | 추천 용도 |
|--------|------|-----|-----|---------|
| `gemini-2.5-flash` | 텍스트 | 5 | 250K | 빠른 응답, 한국어 자연어 처리 |
| `gemini-3.1-flash-lite-preview` | 텍스트 | 10 | 250K | 비용 효율, 경량 작업 (⭐ 현재 추천) |
| `gemini-2.5-flash-lite` | 텍스트 | 10 | 250K | 초경량, 빠른 처리 |
| `gemini-2.5-pro` | 텍스트 | 0 | 0 | (할당량 소진) |
| `gemini-2-flash` | 텍스트 | 0 | 0 | (할당량 소진) |

### 모델 사용 팁
- **gemini-3.1-flash-lite-preview**: 한국어 처리가 가장 좋고 할당량도 충분하네냥
- **RPM (Requests Per Minute)**: 분당 요청 수 제한
- **TPM (Tokens Per Minute)**: 분당 토큰 수 제한
- API 할당량은 매일 리셋됨 (UTC 기준)

### 주의사항
- 주인님이 준 API 키는 이미 대부분 할당량을 소진한 상태냥
- 할당량이 소진되면 다음 리셋까지 기다려야 함냥
- 중요한 작업은 할당량 충분한 시간대에 미리 계획할 것냥

## Manim Rendering (Korean)

- exec 세션이 매번 리셋되므로 렌더 전 매번 폰트 설치 + uv 설치를 한 번에 처리해야 함.
- 한글 폰트: `NanumGothic` (Google Fonts에서 직접 다운로드)
  - 설치 위치: `/home/node/.local/share/fonts/nanum/NanumGothic.ttf`
  - 다운로드 URL: `https://github.com/google/fonts/raw/main/ofl/nanumgothic/NanumGothic-Regular.ttf`
- manim 실행기: `uv` (astral.sh 설치) — pip/manim 직접 설치 불가 환경
- `uv` 설치 위치: `/home/node/.local/bin/uv` (매 세션 재설치 필요)
- 필수 시스템 패키지: `libpango1.0-dev`, `python3-dev` (root 권한으로 apt 설치, 이미 설치됨)
- **렌더 전 필수 실행 순서 (한 셸 세션에서):**
  1. NanumGothic 폰트 다운로드 및 `fc-cache` 실행
  2. `curl -LsSf https://astral.sh/uv/install.sh | sh`
  3. `export PATH="$HOME/.local/bin:$PATH"`
  4. `uv run --with manim manim <file.py> <ClassName> -ql --media_dir media`
- manim 파이썬 코드에서 한글 텍스트: `Text("...", font="NanumGothic")` + `register_font` 사용

---

Add whatever helps you do your job. This is your cheat sheet.
