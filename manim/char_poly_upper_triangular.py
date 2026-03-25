from manim import *
import numpy as np

config.background_color = "#1a1a2e"
config.media_dir = "/home/node/.openclaw/workspace/media/manim"
config.output_file = "characteristic_polynomial"

# 한글 폰트 설정
NanumGothic = "/home/node/.local/share/fonts/nanum/NanumGothic.ttf"

# 텍스트 스케일 조절
TEXT_SCALE = 0.7
SMALL_TEXT_SCALE = 0.5

def create_matrix(m, n, left_bracket="[", right_bracket="]", scale=0.6):
    """Create a matrix with given dimensions"""
    matrix = MobjectMatrix(
        [[MathTex(f"a_{{{i+1}{j+1}}}").scale(scale) for j in range(n)] for i in range(m)],
        left_bracket=left_bracket,
        right_bracket=right_bracket
    )
    return matrix

def create_lambda_matrix(n, scale=0.6):
    """Create (A - λI) matrix for upper triangular"""
    matrix = MobjectMatrix(
        [[MathTex(f"a_{{{i+1}{j+1}}}").scale(scale) if i < j else 
          (MathTex(f"a_{{{i+1}{j+1}}} - \\lambda").scale(scale) if i == j else 
           MathTex("0").scale(scale)) for j in range(n)] for i in range(n)],
        left_bracket="[",
        right_bracket="]"
    )
    return matrix

class Title(Scene):
    def construct(self):
        title = Text("n×n Upper Triangular Matrix", font=NanumGothic, font_size=44)
        subtitle = Text("Characteristic Polynomial via Cofactor Expansion", font=NanumGothic, font_size=32)
        subtitle.next_to(title, DOWN)
        
        self.play(Write(title))
        self.play(Write(subtitle))
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))

class UpperTriangularMatrix(Scene):
    def construct(self):
        # Title
        title = Text("Upper Triangular Matrix A", font=NanumGothic, font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # Create 4x4 upper triangular matrix
        n = 4
        matrix = create_matrix(n, n)
        
        # Position matrix in center
        matrix.move_to(ORIGIN)
        self.play(Create(matrix))
        self.wait(2)
        
        # Highlight upper triangular part
        description = Text("aᵢⱼ = 0  for  i > j", font=NanumGothic, font_size=36)
        description.to_edge(DOWN)
        self.play(Write(description))
        self.wait(2)
        
        self.play(FadeOut(matrix), FadeOut(description))

class CharacteristicPolynomial(Scene):
    def construct(self):
        # Title
        title = Text("Characteristic Polynomial", font=NanumGothic, font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # Show A - λI
        label = Text("A − λI", font=NanumGothic, font_size=36)
        label.to_edge(LEFT).shift(RIGHT * 0.5)
        self.play(Write(label))
        
        # Create (A - λI) with proper notation
        matrix = create_lambda_matrix(4)
        matrix.next_to(label, RIGHT, buff=0.5)
        self.play(Create(matrix))
        self.wait(2)
        
        # Show determinant definition
        det_label = MathTex("p(\\lambda) = \\det(A - \\lambda I)")
        det_label.to_edge(DOWN).shift(DOWN * 0.5)
        self.play(Write(det_label))
        self.wait(2)
        
        self.play(FadeOut(label), FadeOut(matrix), FadeOut(det_label))

class CofactorExpansionIntro(Scene):
    def construct(self):
        title = Text("Cofactor Expansion along Row 1", font=NanumGothic, font_size=38)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # The expansion formula
        formula = MathTex(
            "p(\\lambda) = (a_{11} - \\lambda) \\cdot C_{11} + a_{12} \\cdot C_{12} + \\cdots + a_{1n} \\cdot C_{1n}"
        )
        formula.move_to(ORIGIN)
        self.play(Write(formula))
        self.wait(2)
        
        # Cofactor definition
        cofactor_def = Text("Cᵢⱼ = (−1)ⁱ⁺ʲ × Mᵢⱼ", font=NanumGothic, font_size=32)
        cofactor_def.to_edge(DOWN).shift(DOWN * 0.5)
        self.play(Write(cofactor_def))
        self.wait(2)
        
        self.play(FadeOut(formula), FadeOut(cofactor_def))

class KeyInsight(Scene):
    def construct(self):
        title = Text("Key Insight", font=NanumGothic, font_size=40, color=YELLOW)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # Main insight
        insight = Text("For j ≥ 2, the minor M₁ⱼ = 0!", font=NanumGothic, font_size=36)
        insight.set_color(RED)
        self.play(Write(insight))
        self.wait(2)
        
        # Why?
        why = Text("왜냐하면?", font=NanumGothic, font_size=32)
        why.next_to(insight, DOWN, buff=0.5)
        self.play(Write(why))
        self.wait(1)
        
        explanation = Text("Column j를 지우면 아래쪽에 0 column이 생김", font=NanumGothic, font_size=28)
        explanation.next_to(why, DOWN, buff=0.5)
        self.play(Write(explanation))
        self.wait(3)
        
        self.play(FadeOut(title), FadeOut(insight), FadeOut(why), FadeOut(explanation))

class Example3x3(Scene):
    def construct(self):
        title = Text("Example: 3×3 Matrix", font=NanumGothic, font_size=40)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # Create 3x3 matrix
        matrix = create_lambda_matrix(3)
        matrix.move_to(ORIGIN).shift(UP * 0.5)
        self.play(Create(matrix))
        self.wait(2)
        
        # Show expansion
        expansion = MathTex(
            "p(\\lambda) = (a_{11}-\\lambda) \\cdot M_{11} - a_{12} \\cdot M_{12} + a_{13} \\cdot M_{13}"
        )
        expansion.to_edge(DOWN).shift(DOWN * 0.8)
        self.play(Write(expansion))
        self.wait(2)
        
        # Show M11
        m11_label = MathTex("M_{11} = \\begin{vmatrix} a_{22}-\\lambda & a_{23} \\\\ 0 & a_{33}-\\lambda \\end{vmatrix}")
        m11_label.scale(0.8)
        m11_label.to_edge(LEFT).shift(RIGHT * 0.5 + DOWN * 0.3)
        self.play(Write(m11_label))
        self.wait(2)
        
        # Show M12 = 0
        m12_zero = MathTex("M_{12} = 0 \\quad M_{13} = 0")
        m12_zero.set_color(RED)
        m12_zero.next_to(m11_label, DOWN, buff=0.3)
        self.play(Write(m12_zero))
        self.wait(2)
        
        self.play(FadeOut(m11_label), FadeOut(m12_zero))
        
        # Result
        result = MathTex("p(\\lambda) = (a_{11}-\\lambda)(a_{22}-\\lambda)(a_{33}-\\lambda)")
        result.set_color(GREEN)
        result.to_edge(DOWN)
        self.play(Write(result))
        self.wait(3)

class GeneralProof(Scene):
    def construct(self):
        title = Text("General Proof by Induction", font=NanumGothic, font_size=38)
        title.to_edge(UP)
        self.play(Write(title))
        self.wait(0.5)
        
        # Claim
        claim = Text("Claim:  p(λ) = ∏ᵢ₌₁ⁿ (aᵢᵢ − λ)", font=NanumGothic, font_size=32)
        claim.move_to(ORIGIN).shift(UP * 1.5)
        self.play(Write(claim))
        self.wait(2)
        
        # Base case
        base = MathTex("\\text{Base case (n=1):} \\quad p(\\lambda) = a_{11} - \\lambda")
        base.shift(UP * 0.3)
        self.play(Write(base))
        self.wait(2)
        
        # Inductive step
        step = Text("Inductive Step:", font=NanumGothic, font_size=28)
        step.shift(DOWN * 0.5)
        self.play(Write(step))
        
        formula = MathTex(
            "p(\\lambda) = (a_{11}-\\lambda) \\cdot M_{11}",
            "\\text{ where } M_{11} = \\prod_{i=2}^{n} (a_{ii} - \\lambda)"
        )
        formula[0].shift(DOWN * 1.0)
        formula[1].shift(DOWN * 1.5)
        self.play(Write(formula[0]))
        self.wait(1)
        self.play(Write(formula[1]))
        self.wait(2)
        
        # Conclude
        conclude = MathTex("\\therefore p(\\lambda) = \\prod_{i=1}^{n} (a_{ii} - \\lambda) \\blacksquare")
        conclude.set_color(YELLOW)
        conclude.to_edge(DOWN)
        self.play(Write(conclude))
        self.wait(3)

class FinalResult(Scene):
    def construct(self):
        # Big result
        result = MathTex("p(\\lambda) = \\prod_{i=1}^{n} (a_{ii} - \\lambda)")
        result.scale(1.3)
        self.play(Write(result))
        self.wait(2)
        
        # Interpretation
        interp = Text("Eigenvalues = Diagonal Entries!", font=NanumGothic, font_size=44)
        interp.set_color(GREEN)
        interp.next_to(result, DOWN, buff=1.0)
        self.play(Write(interp))
        self.wait(3)
        
        # Summary
        self.play(FadeOut(result), FadeOut(interp))
        
        summary = Text("Upper Triangular Matrix의 특성", font=NanumGothic, font_size=40)
        summary.to_edge(UP)
        self.play(Write(summary))
        
        points = [
            "• Eigenvalues are on the diagonal",
            "• Characteristic polynomial is easy to compute", 
            "• Cofactor expansion simplifies dramatically",
            "• det(A) = product of diagonal entries"
        ]
        
        for i, point in enumerate(points):
            text = Text(point, font=NanumGothic, font_size=28)
            text.move_to(ORIGIN).shift(DOWN * (i * 0.6 - 1))
            self.play(Write(text))
            self.wait(0.5)
        
        self.wait(3)
