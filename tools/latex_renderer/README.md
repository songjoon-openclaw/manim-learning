# LaTeX Renderer (Manim)

LaTeX 수식을 고품질 이미지로 변환하는 도구

## 설치

```bash
cd tools/latex_renderer
uv pip install -r requirements.txt
```

## 사용법

### CLI

```bash
# 기본 사용
python latex_renderer.py "E = mc^2"

# 출력 파일 지정
python latex_renderer.py "H_n = \\ker d_n" -o output.png

# 투명 배경
python latex_renderer.py "f(x) = x^2" -t

# 예시 목록
python latex_renderer.py --list-examples
```

### Python API

```python
from latex_renderer import render_latex

# 간단한 수식
path = render_latex("E = mc^2")

# 복잡한 수식
latex = r"\\frac{d}{dx} f(x) = \\lim_{h \\to 0} \\frac{f(x+h) - f(x)}{h}"
path = render_latex(latex, output_path="derivative.png", transparent=True)
```

## 출력 위치

- 기본: `media/latex_images/`
- 파일명: 수식 내용 기반 자동 생성

## 예시

```bash
# 호몰로지 군
python latex_renderer.py "H_n = \\ker d_n / \\operatorname{Im} d_{n+1}"

# 가우시안 적분
python latex_renderer.py "\\int_{-\\infty}^{+\\infty} e^{-x^2} dx = \\sqrt{\\pi}"

# 아인슈타인 방정식
python latex_renderer.py "G_{\\mu\\nu} + \\Lambda g_{\\mu\\nu} = \\frac{8\\pi G}{c^4} T_{\\mu\\nu}"
```