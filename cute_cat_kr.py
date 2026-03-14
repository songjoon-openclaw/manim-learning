from manim import *

class CuteCatKR(Scene):
    def construct(self):
        font_path = "/home/node/.local/share/fonts/nanum/NanumGothic.ttf"

        # ── 배경 ──────────────────────────────────────────
        bg = Rectangle(width=14, height=8, fill_color="#FFE4F0", fill_opacity=1, stroke_width=0)
        self.add(bg)

        # ── 얼굴 베이스 ───────────────────────────────────
        head = Circle(radius=1.8, color="#FFDCE8", fill_opacity=1, stroke_color="#FFAACC", stroke_width=3)
        head.shift(DOWN * 0.2)

        # ── 귀 ───────────────────────────────────────────
        def ear(direction):
            outer = Triangle(color="#FFAAD4", fill_opacity=1, stroke_width=0).scale(0.55)
            inner = Triangle(color="#FF80B5", fill_opacity=1, stroke_width=0).scale(0.3)
            inner.move_to(outer.get_center() + DOWN * 0.05)
            return VGroup(outer, inner)

        left_ear = ear("left")
        left_ear.move_to(head.get_top() + LEFT * 1.1 + UP * 0.55).rotate(-20 * DEGREES)
        right_ear = ear("right")
        right_ear.move_to(head.get_top() + RIGHT * 1.1 + UP * 0.55).rotate(20 * DEGREES)

        # ── 눈 ───────────────────────────────────────────
        def eye(side):
            white = Ellipse(width=0.55, height=0.5, color=WHITE, fill_opacity=1, stroke_color="#FFAACC", stroke_width=1.5)
            pupil = Ellipse(width=0.22, height=0.3, color="#3a1a5e", fill_opacity=1, stroke_width=0)
            shine1 = Dot(radius=0.07, color=WHITE).move_to(pupil.get_center() + UR * 0.05)
            shine2 = Dot(radius=0.04, color=WHITE).move_to(pupil.get_center() + DL * 0.06)
            # 속눈썹
            lashes = VGroup()
            for i, angle in enumerate([-50, -30, -10, 10, 30]):
                lash = Line(ORIGIN, UP * 0.18, color="#3a1a5e", stroke_width=2 - i * 0.2)
                lash.rotate(angle * DEGREES).move_to(white.get_top() + RIGHT * (i - 2) * 0.08 + UP * 0.04)
                lashes.add(lash)
            return VGroup(white, pupil, shine1, shine2, lashes)

        left_eye = eye("left").move_to(head.get_center() + UP * 0.45 + LEFT * 0.6)
        right_eye = eye("right").move_to(head.get_center() + UP * 0.45 + RIGHT * 0.6)

        # ── 코 ───────────────────────────────────────────
        nose = Ellipse(width=0.18, height=0.12, color="#FF80AA", fill_opacity=1, stroke_width=0)
        nose.move_to(head.get_center() + DOWN * 0.1)

        # ── 입 ───────────────────────────────────────────
        mouth_l = Arc(start_angle=PI, angle=-PI/3, radius=0.18, color="#FF80AA", stroke_width=2.5)
        mouth_r = Arc(start_angle=0, angle=-PI/3, radius=0.18, color="#FF80AA", stroke_width=2.5)
        mouth_l.next_to(nose, DOWN, buff=0.04).shift(LEFT * 0.03)
        mouth_r.next_to(nose, DOWN, buff=0.04).shift(RIGHT * 0.03)

        # ── 볼터치 ────────────────────────────────────────
        blush_l = Ellipse(width=0.55, height=0.22, color="#FFB3CC", fill_opacity=0.55, stroke_width=0)
        blush_r = blush_l.copy()
        blush_l.move_to(head.get_center() + LEFT * 0.9 + DOWN * 0.05)
        blush_r.move_to(head.get_center() + RIGHT * 0.9 + DOWN * 0.05)

        # ── 수염 ─────────────────────────────────────────
        def whiskers(side):
            sign = -1 if side == "left" else 1
            w = VGroup()
            for dy in [-0.06, 0.06, 0.18]:
                l = Line(ORIGIN, RIGHT * sign * 0.85, color="#CC88AA", stroke_width=1.5)
                l.move_to(nose.get_center() + RIGHT * sign * 0.35 + UP * dy)
                w.add(l)
            return w

        whiskers_l = whiskers("left")
        whiskers_r = whiskers("right")

        # ── 리본 ─────────────────────────────────────────
        ribbon_center = Dot(radius=0.14, color="#FF4488", fill_opacity=1)
        ribbon_l = Polygon(
            ORIGIN, LEFT * 0.38 + UP * 0.2, LEFT * 0.38 + DOWN * 0.2,
            color="#FF66AA", fill_opacity=1, stroke_width=0
        )
        ribbon_r = Polygon(
            ORIGIN, RIGHT * 0.38 + UP * 0.2, RIGHT * 0.38 + DOWN * 0.2,
            color="#FF66AA", fill_opacity=1, stroke_width=0
        )
        ribbon = VGroup(ribbon_l, ribbon_r, ribbon_center)
        ribbon.move_to(right_ear.get_top() + RIGHT * 0.2 + UP * 0.1)

        # ── 반짝이 ────────────────────────────────────────
        def sparkle(pos, size=0.12):
            lines = VGroup()
            for angle in range(0, 360, 45):
                l = Line(ORIGIN, RIGHT * size, color=YELLOW, stroke_width=2)
                l.rotate(angle * DEGREES)
                lines.add(l)
            star = VGroup(lines)
            star.move_to(pos)
            return star

        sparks = VGroup(
            sparkle(head.get_top() + LEFT * 2 + UP * 0.5, 0.14),
            sparkle(head.get_top() + RIGHT * 2.2 + UP * 0.3, 0.1),
            sparkle(head.get_top() + LEFT * 0.5 + UP * 1.0, 0.09),
        )

        # ── 텍스트 ────────────────────────────────────────
        try:
            with register_font(font_path):
                title = Text("안녕 주인님냥 ♡", font="NanumGothic", font_size=44, color="#FF4488")
        except Exception:
            title = Text("안녕 주인님냥 ♡", font_size=44, color="#FF4488")
        title.to_edge(UP, buff=0.3)

        # ── 고양이 전체 ──────────────────────────────────
        cat = VGroup(
            head,
            left_ear, right_ear,
            left_eye, right_eye,
            nose, mouth_l, mouth_r,
            blush_l, blush_r,
            whiskers_l, whiskers_r,
            ribbon,
        )

        # ── 애니메이션 ────────────────────────────────────
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(cat, shift=UP * 0.3), run_time=1)
        self.play(FadeIn(sparks), run_time=0.5)

        # 눈 깜빡임
        for _ in range(2):
            self.play(
                left_eye.animate.scale_to_fit_height(0.02, about_point=left_eye.get_center()),
                right_eye.animate.scale_to_fit_height(0.02, about_point=right_eye.get_center()),
                run_time=0.08,
            )
            self.play(
                left_eye.animate.scale_to_fit_height(0.5, about_point=left_eye.get_center()),
                right_eye.animate.scale_to_fit_height(0.5, about_point=right_eye.get_center()),
                run_time=0.1,
            )
            self.wait(0.6)

        # 리본 흔들기
        self.play(
            Rotate(ribbon, angle=15 * DEGREES, about_point=ribbon.get_center()),
            run_time=0.2,
        )
        self.play(
            Rotate(ribbon, angle=-30 * DEGREES, about_point=ribbon.get_center()),
            run_time=0.3,
        )
        self.play(
            Rotate(ribbon, angle=15 * DEGREES, about_point=ribbon.get_center()),
            run_time=0.2,
        )

        # 반짝이 펄스
        self.play(*[Flash(s.get_center(), color=YELLOW, line_length=0.15, num_lines=8) for s in sparks])

        self.wait(1)
