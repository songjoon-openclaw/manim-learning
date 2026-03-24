#!/usr/bin/env python3
"""
LaTeX Equation Renderer using Matplotlib
수식을 이미지로 변환하는 도구 (가벼운 버전)

Usage:
    python latex_renderer.py "E = mc^2"
    python latex_renderer.py "\\\\frac{d}{dx} f(x) = h" --transparent
"""

import sys
import os
import argparse
from pathlib import Path

try:
    import matplotlib.pyplot as plt
    import matplotlib
    matplotlib.use('Agg')  # GUI 없이 백엔드
except ImportError:
    print("❌ matplotlib이 설치되어 있지 않습니다!")
    print("설치 방법: uv pip install matplotlib")
    sys.exit(1)


def render_latex(latex_code: str, output_path: str = None, 
                 transparent: bool = False, dpi: int = 150) -> str:
    """
    LaTeX 수식을 PNG 이미지로 변환 (matplotlib 사용)
    
    Args:
        latex_code: LaTeX 수식 코드
        output_path: 출력 파일 경로
        transparent: 투명 배경 여부
        dpi: 해상도
    
    Returns:
        생성된 이미지 파일 경로
    """
    # 출력 경로 설정
    if output_path is None:
        output_dir = Path.cwd() / "media/latex_images"
        output_dir.mkdir(parents=True, exist_ok=True)
        import re
        safe_name = re.sub(r'[^\w\-=+]', '_', latex_code)
        safe_name = safe_name.replace("__", "_").strip("_")
        safe_name = safe_name[:30] if len(safe_name) > 30 else safe_name
        if not safe_name:
            safe_name = "equation"
        output_path = output_dir / f"{safe_name}.png"
    else:
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # 피규어 생성
    fig = plt.figure(figsize=(8, 2))
    
    # 수식 렌더링
    # matplotlib은 기본 TeX 엔진 사용 (LaTeX 설치 불필요)
    text = fig.text(0.5, 0.5, f'${latex_code}$',
                    fontsize=20,
                    ha='center',
                    va='center')
    
    # 축 숨기기
    plt.axis('off')
    
    # 저장
    fig.savefig(output_path, 
                dpi=dpi,
                bbox_inches='tight',
                pad_inches=0.2,
                transparent=transparent)
    plt.close(fig)
    
    return str(output_path)


def main():
    parser = argparse.ArgumentParser(description="LaTeX 수식 이미지 생성기 (Matplotlib)")
    parser.add_argument("latex", nargs="?", help="LaTeX 수식 코드")
    parser.add_argument("-o", "--output", help="출력 파일 경로")
    parser.add_argument("-t", "--transparent", action="store_true", help="투명 배경")
    parser.add_argument("--dpi", type=int, default=150, help="DPI 해상도 (기본: 150)")
    parser.add_argument("--list-examples", action="store_true", help="예시 목록 보기")
    
    args = parser.parse_args()
    
    # 예시 목록
    if args.list_examples:
        examples = [
            ("E = mc^2", "아인슈타인 방정식"),
            ("\\int_{-\infty}^{+\infty} e^{-x^2} dx = \\sqrt{\\pi}", "가우시안 적분"),
            ("H_n = \\ker d_n / \\operatorname{Im} d_{n+1}", "호몰로지 군 (간단)"),
            ("\\sum_{n=1}^{\\infty} \\frac{1}{n^2} = \\frac{\\pi^2}{6}", "바젤 문제"),
            ("\\frac{d}{dx} f(x) = \\lim_{h \\to 0} \\frac{f(x+h) - f(x)}{h}", "미분의 정의"),
        ]
        print("📝 예시 수식 목록:")
        print()
        for i, (latex, desc) in enumerate(examples, 1):
            print(f"{i}. {desc}")
            print(f"   python latex_renderer.py \"{latex}\"")
            print()
        return
    
    if not args.latex:
        print("❌ 수식을 입력하세요.")
        print("예시: python latex_renderer.py \"E = mc^2\"")
        print("--list-examples 로 예시 목록 보기")
        sys.exit(1)
    
    # 수식 렌더링
    try:
        print(f"🔄 수식 렌더링 중...")
        print(f"   수식: {args.latex}")
        
        output_file = render_latex(args.latex, args.output, args.transparent, args.dpi)
        
        print(f"✅ 생성 완료: {output_file}")
        
    except Exception as e:
        print(f"❌ 오류 발생: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
