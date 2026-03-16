from manim import *

FONT = "NanumGothic"

def kt(text, **kwargs):
    defaults = {"font": FONT, "font_size": 32, "color": WHITE}
    defaults.update(kwargs)
    return Text(text, **defaults)

def mt(text, **kwargs):
    defaults = {"font_size": 32, "color": WHITE}
    defaults.update(kwargs)
    return Text(text, **defaults)

class TriangulationShort(Scene):
    def construct(self):
        # Vertical format: 1080x1920 → config handles it
        self.camera.background_color = "#0d1117"

        # ========== HOOK (0-5s) ==========
        hook = kt("모든 도형은", font_size=44, color=WHITE).shift(UP * 0.5)
        hook2 = kt("삼각형으로 쪼갤 수 있다", font_size=44, color=YELLOW).next_to(hook, DOWN, buff=0.3)
        q_mark = mt("?", font_size=80, color=YELLOW).next_to(hook2, DOWN, buff=0.5)

        self.play(Write(hook), run_time=0.8)
        self.play(Write(hook2), run_time=0.8)
        self.play(FadeIn(q_mark, scale=1.5), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(hook, hook2, q_mark))

        # ========== TITLE (5-8s) ==========
        title = kt("삼각분할", font_size=52, color=YELLOW)
        title_en = mt("Triangulation", font_size=36, color=BLUE_C).next_to(title, DOWN, buff=0.3)
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(title_en), run_time=0.5)
        self.wait(1)
        self.play(FadeOut(title, title_en))

        # ========== PART 1: Simple polygon triangulation (8-20s) ==========
        p1 = kt("1. 다각형의 삼각분할", font_size=36, color=YELLOW).to_edge(UP, buff=0.5)
        self.play(Write(p1), run_time=0.6)

        # Pentagon
        pentagon = RegularPolygon(n=5, radius=1.8, color=BLUE).shift(DOWN * 0.3)
        self.play(Create(pentagon), run_time=1)
        self.wait(0.5)

        # Triangulate: draw diagonals from vertex 0
        vertices = pentagon.get_vertices()
        diags = []
        for i in [2, 3]:
            line = Line(vertices[0], vertices[i], color=YELLOW, stroke_width=2)
            diags.append(line)

        self.play(*[Create(d) for d in diags], run_time=1)
        self.wait(0.5)

        # Highlight triangles
        tri_colors = [RED_C, GREEN_C, BLUE_C]
        triangles = []
        tri_vertex_sets = [
            [vertices[0], vertices[1], vertices[2]],
            [vertices[0], vertices[2], vertices[3]],
            [vertices[0], vertices[3], vertices[4]],
        ]
        for verts, col in zip(tri_vertex_sets, tri_colors):
            tri = Polygon(*verts, fill_color=col, fill_opacity=0.3, stroke_width=0)
            triangles.append(tri)

        for tri in triangles:
            self.play(FadeIn(tri), run_time=0.3)

        count = mt("3개의 삼각형!", font_size=28, color=GREEN).shift(DOWN * 2.5)
        self.play(FadeIn(count))
        self.wait(1)
        self.play(FadeOut(*self.mobjects))

        # ========== PART 2: Why? (20-30s) ==========
        why = kt("왜 삼각분할을 할까?", font_size=40, color=YELLOW).shift(UP * 1)
        self.play(Write(why), run_time=0.8)

        reasons = [
            "복잡한 도형 → 단순한 조각",
            "넓이 계산이 쉬워진다",
            "위상적 성질을 알 수 있다",
        ]
        reason_mobs = []
        for i, r in enumerate(reasons):
            bullet = kt(f"• {r}", font_size=26, color=WHITE).shift(DOWN * (0.2 + i * 0.7))
            reason_mobs.append(bullet)
            self.play(FadeIn(bullet, shift=RIGHT * 0.3), run_time=0.5)

        self.wait(1.5)
        self.play(FadeOut(*self.mobjects))

        # ========== PART 3: Torus triangulation (30-45s) ==========
        p3 = kt("2. 곡면도 삼각분할 가능!", font_size=36, color=YELLOW).to_edge(UP, buff=0.5)
        self.play(Write(p3), run_time=0.6)

        # Torus as rectangle identification
        rect = Rectangle(width=3, height=2.4, color=BLUE).shift(DOWN * 0.3)
        self.play(Create(rect), run_time=0.8)

        # Arrows on edges to show identification
        corners = [
            rect.get_corner(UL), rect.get_corner(UR),
            rect.get_corner(DR), rect.get_corner(DL)
        ]

        # Top/bottom arrows (same direction = torus)
        top_arr = Arrow(corners[0] + RIGHT * 0.5, corners[1] + LEFT * 0.5,
                       buff=0, color=RED, stroke_width=3).shift(UP * 0.1)
        bot_arr = Arrow(corners[3] + RIGHT * 0.5, corners[2] + LEFT * 0.5,
                       buff=0, color=RED, stroke_width=3).shift(DOWN * 0.1)
        # Left/right arrows
        left_arr = Arrow(corners[0] + DOWN * 0.5, corners[3] + UP * 0.5,
                        buff=0, color=GREEN, stroke_width=3).shift(LEFT * 0.1)
        right_arr = Arrow(corners[1] + DOWN * 0.5, corners[2] + UP * 0.5,
                         buff=0, color=GREEN, stroke_width=3).shift(RIGHT * 0.1)

        self.play(Create(top_arr), Create(bot_arr), run_time=0.5)
        self.play(Create(left_arr), Create(right_arr), run_time=0.5)

        torus_label = kt("토러스 (T²)", font_size=24, color=GREY).next_to(rect, DOWN, buff=0.5)
        self.play(FadeIn(torus_label))

        # Triangulate the rectangle
        # Diagonal lines
        diag1 = Line(corners[0], corners[2], color=YELLOW, stroke_width=2)
        mid_top = (corners[0] + corners[1]) / 2
        mid_bot = (corners[3] + corners[2]) / 2
        vert_mid = Line(mid_top, mid_bot, color=YELLOW, stroke_width=2)

        self.play(Create(diag1), Create(vert_mid), run_time=0.8)
        self.wait(1)

        # Euler characteristic
        euler = kt("오일러 수: V - E + F = 0", font_size=28, color=YELLOW).shift(DOWN * 2.5)
        self.play(Write(euler), run_time=1)
        self.wait(1.5)
        self.play(FadeOut(*self.mobjects))

        # ========== PART 4: Euler characteristic (45-55s) ==========
        p4 = kt("3. 오일러 특성수", font_size=36, color=YELLOW).to_edge(UP, buff=0.5)
        self.play(Write(p4), run_time=0.6)

        formula = mt("χ = V − E + F", font_size=44, color=WHITE).shift(UP * 0.5)
        self.play(Write(formula), run_time=1)

        examples = [
            ("구 (S²)", "χ = 2"),
            ("토러스 (T²)", "χ = 0"),
            ("사영평면 (RP²)", "χ = 1"),
        ]
        ex_group = VGroup()
        for i, (name, chi) in enumerate(examples):
            name_t = kt(name, font_size=26, color=BLUE_C).shift(LEFT * 1.5 + DOWN * (0.5 + i * 0.7))
            chi_t = mt(chi, font_size=26, color=YELLOW).shift(RIGHT * 1.5 + DOWN * (0.5 + i * 0.7))
            row = VGroup(name_t, chi_t)
            ex_group.add(row)
            self.play(FadeIn(row), run_time=0.4)

        self.wait(0.5)

        key = kt("삼각분할이 달라도\nχ는 항상 같다!", font_size=26, color=GREEN).shift(DOWN * 2.8)
        self.play(Write(key), run_time=1)
        self.wait(1.5)
        self.play(FadeOut(*self.mobjects))

        # ========== PART 5: Connection to homology (55-60s) ==========
        finale = kt("삼각분할에서\n호몰로지가 탄생했다", font_size=38, color=YELLOW)
        self.play(Write(finale), run_time=1)
        self.wait(0.5)

        connection = kt("꼭짓점, 변, 면 → 사슬 복체\n→ 호몰로지 군 Hₙ", font_size=26, color=WHITE).shift(DOWN * 1.5)
        self.play(FadeIn(connection), run_time=1)
        self.wait(1)

        # End card
        self.play(FadeOut(*self.mobjects))
        end1 = kt("삼각분할 = 위상수학의 시작", font_size=32, color=YELLOW)
        end2 = kt("다음: 단체적 집합 (Simplicial Sets)", font_size=24, color=GREY).next_to(end1, DOWN, buff=0.5)
        self.play(Write(end1), run_time=0.8)
        self.play(FadeIn(end2), run_time=0.5)
        self.wait(2)
        self.play(FadeOut(end1, end2))
