---
name: latex-renderer
description: 'Render LaTeX equations as high-quality images using Manim'
---

# LaTeX Renderer

## Usage

```python
from tools.latex_renderer.latex_renderer import render_latex

# Render equation to PNG
path = render_latex("H_n = \\ker d_n / \\operatorname{Im} d_{n+1}")
```

## CLI

```bash
python tools/latex_renderer/latex_renderer.py "E = mc^2"
```