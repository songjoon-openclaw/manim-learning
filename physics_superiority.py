from manim import *

class PhysicsSuperiority(Scene):
    def construct(self):
        # ── 0. 타이틀 ──────────────────────────────────────────
        title = Text("왜 물리학인가?", font_size=60, color=YELLOW)
        subtitle = Text("우주를 기술하는 단 하나의 언어", font_size=28, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.4)

        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP*0.3))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        # ── 1. 뉴턴의 법칙 ────────────────────────────────────
        section1 = Text("고전역학", font_size=36, color=BLUE)
        section1.to_edge(UP)
        newton = MathTex(
            r"\vec{F} = m\vec{a}",
            font_size=72
        )
        desc1 = Text("모든 운동의 근원", font_size=24, color=GRAY)
        desc1.next_to(newton, DOWN, buff=0.5)

        self.play(Write(section1))
        self.play(Write(newton))
        self.play(FadeIn(desc1))
        self.wait(1.5)

        # 포물선 운동 시뮬레이션
        dot = Dot(color=RED).move_to(LEFT*4 + DOWN*1)
        path = ParametricFunction(
            lambda t: np.array([
                -4 + 2*t,
                -1 + 2*t - 0.5*9.8*(t/3)**2,
                0
            ]),
            t_range=[0, 6],
            color=ORANGE
        )
        self.play(Create(dot))
        self.play(MoveAlongPath(dot, path), run_time=2)
        self.wait(0.5)
        self.play(FadeOut(section1), FadeOut(newton), FadeOut(desc1),
                  FadeOut(dot), FadeOut(path))

        # ── 2. 맥스웰 방정식 ──────────────────────────────────
        section2 = Text("전자기학", font_size=36, color=TEAL)
        section2.to_edge(UP)

        maxwell = VGroup(
            MathTex(r"\nabla \cdot \vec{E} = \frac{\rho}{\varepsilon_0}", font_size=40),
            MathTex(r"\nabla \cdot \vec{B} = 0", font_size=40),
            MathTex(r"\nabla \times \vec{E} = -\frac{\partial \vec{B}}{\partial t}", font_size=40),
            MathTex(r"\nabla \times \vec{B} = \mu_0\vec{J} + \mu_0\varepsilon_0\frac{\partial \vec{E}}{\partial t}", font_size=40),
        ).arrange(DOWN, buff=0.4)

        desc2 = Text("빛, 전기, 자기 — 단 4개의 방정식으로", font_size=22, color=GRAY)
        desc2.next_to(maxwell, DOWN, buff=0.5)

        self.play(Write(section2))
        for eq in maxwell:
            self.play(Write(eq), run_time=0.7)
        self.play(FadeIn(desc2))
        self.wait(2)
        self.play(FadeOut(section2), FadeOut(maxwell), FadeOut(desc2))

        # ── 3. 슈뢰딩거 방정식 ───────────────────────────────
        section3 = Text("양자역학", font_size=36, color=PURPLE)
        section3.to_edge(UP)

        schrodinger = MathTex(
            r"i\hbar\frac{\partial}{\partial t}\Psi = \hat{H}\Psi",
            font_size=68
        )
        desc3 = Text("현실의 가장 깊은 층위", font_size=24, color=GRAY)
        desc3.next_to(schrodinger, DOWN, buff=0.5)

        self.play(Write(section3))
        self.play(Write(schrodinger))
        self.play(FadeIn(desc3))

        # 파동함수 시각화
        wave = FunctionGraph(
            lambda x: 0.5 * np.exp(-0.3*(x)**2) * np.cos(3*x),
            x_range=[-4, 4],
            color=PURPLE_A,
        ).shift(DOWN*2)
        self.play(Create(wave))
        self.wait(1.5)
        self.play(FadeOut(section3), FadeOut(schrodinger),
                  FadeOut(desc3), FadeOut(wave))

        # ── 4. 아인슈타인 장 방정식 ──────────────────────────
        section4 = Text("일반상대성이론", font_size=36, color=GOLD)
        section4.to_edge(UP)

        einstein = MathTex(
            r"G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}",
            font_size=52
        )
        desc4 = Text("시공간 자체가 물리학의 무대", font_size=24, color=GRAY)
        desc4.next_to(einstein, DOWN, buff=0.5)

        self.play(Write(section4))
        self.play(Write(einstein))
        self.play(FadeIn(desc4))
        self.wait(2)
        self.play(FadeOut(section4), FadeOut(einstein), FadeOut(desc4))

        # ── 5. 피날레 ─────────────────────────────────────────
        all_eqs = VGroup(
            MathTex(r"\vec{F}=m\vec{a}", font_size=32, color=BLUE),
            MathTex(r"\nabla\times\vec{B}=\mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}", font_size=32, color=TEAL),
            MathTex(r"i\hbar\partial_t\Psi=\hat{H}\Psi", font_size=32, color=PURPLE),
            MathTex(r"G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}", font_size=32, color=GOLD),
        ).arrange(DOWN, buff=0.5)
        all_eqs.shift(LEFT*2)

        arrow = Arrow(LEFT, RIGHT, color=WHITE).next_to(all_eqs, RIGHT, buff=0.5)

        universe = Text("우주", font_size=72, color=WHITE)
        universe.next_to(arrow, RIGHT, buff=0.5)

        self.play(AnimationGroup(*[Write(eq) for eq in all_eqs], lag_ratio=0.3))
        self.play(GrowArrow(arrow))
        self.play(Write(universe))
        self.wait(1)

        final = Text("물리학은 우주의 문법이다.", font_size=36, color=YELLOW)
        final.to_edge(DOWN, buff=0.8)
        self.play(Write(final))
        self.wait(2.5)

        self.play(FadeOut(all_eqs), FadeOut(arrow),
                  FadeOut(universe), FadeOut(final))
