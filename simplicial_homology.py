from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService


class SimplicialHomology(VoiceoverScene):
    def construct(self):
        self.set_speech_service(GTTSService(lang="ko", tld="com"))

        # ── 0. Title ────────────────────────────────────────
        title = Text("Simplicial Homology", font_size=60, color=YELLOW)
        subtitle = Text("A topological tool for counting holes", font_size=28, color=GRAY)
        subtitle.next_to(title, DOWN, buff=0.3)

        with self.voiceover("안녕하세요. 오늘은 위상수학의 핵심 개념인 단체 호몰로지에 대해 알아보겠습니다."):
            self.play(Write(title))
            self.play(FadeIn(subtitle))
        self.play(FadeOut(title), FadeOut(subtitle))

        # ── 1. Simplices ─────────────────────────────────
        section = Text("Step 1: What is a Simplex?", font_size=36, color=BLUE).to_edge(UP)
        with self.voiceover("먼저 심플렉스를 이해해야 합니다. 심플렉스는 기하학적 도형의 가장 기본적인 단위입니다."):
            self.play(Write(section))

        # 0-simplex
        dot = Dot(point=LEFT * 4, color=WHITE, radius=0.12)
        label0 = Text("0-Simplex\n(Point)", font_size=22, color=GRAY).next_to(dot, DOWN)
        with self.voiceover("0차 심플렉스는 그냥 점입니다."):
            self.play(FadeIn(dot), Write(label0))

        # 1-simplex
        line = Line(LEFT * 1.5, RIGHT * 0.5, color=BLUE, stroke_width=4)
        label1 = Text("1-Simplex\n(Edge)", font_size=22, color=GRAY).next_to(line, DOWN)
        with self.voiceover("1차 심플렉스는 두 점을 잇는 선분입니다."):
            self.play(Create(line), Write(label1))

        # 2-simplex
        tri_pts = [RIGHT * 2.5 + UP * 1, RIGHT * 1.5 + DOWN * 0.5, RIGHT * 3.5 + DOWN * 0.5]
        triangle = Polygon(*tri_pts, color=GREEN, fill_color=GREEN, fill_opacity=0.3, stroke_width=3)
        label2 = Text("2-Simplex\n(Triangle)", font_size=22, color=GRAY).next_to(triangle, DOWN)
        with self.voiceover("2차 심플렉스는 세 점으로 이루어진 삼각형입니다."):
            self.play(Create(triangle), Write(label2))

        # 3-simplex
        tet_center = RIGHT * 5.2 + UP * 0.3
        A = tet_center + UP * 1.0
        B = tet_center + LEFT * 0.9 + DOWN * 0.5
        C = tet_center + RIGHT * 0.9 + DOWN * 0.5
        D = tet_center + RIGHT * 0.1

        tet = VGroup(
            Line(A, B, color=PURPLE, stroke_width=3),
            Line(A, C, color=PURPLE, stroke_width=3),
            Line(B, C, color=PURPLE, stroke_width=3),
            Line(A, D, color=PURPLE, stroke_width=2, stroke_opacity=0.6),
            Line(B, D, color=PURPLE, stroke_width=2, stroke_opacity=0.6),
            Line(C, D, color=PURPLE, stroke_width=2, stroke_opacity=0.6),
        )
        label3 = Text("3-Simplex\n(Tetrahedron)", font_size=22, color=GRAY).move_to(tet_center + DOWN * 1.2)

        with self.voiceover("그리고 3차 심플렉스는 사면체입니다. 차원이 올라갈수록 더 복잡한 도형이 됩니다."):
            self.play(Create(tet), Write(label3))

        self.wait(0.5)
        self.play(FadeOut(section), FadeOut(dot), FadeOut(label0),
                  FadeOut(line), FadeOut(label1),
                  FadeOut(triangle), FadeOut(label2),
                  FadeOut(tet), FadeOut(label3))

        # ── 2. Simplicial Complex ────────────────────────────
        section2 = Text("Step 2: Simplicial Complex", font_size=36, color=TEAL).to_edge(UP)
        with self.voiceover("이제 심플리셜 컴플렉스를 만들어 봅시다. 여러 심플렉스를 적절히 붙여서 만드는 공간입니다."):
            self.play(Write(section2))

        verts = {
            "v0": LEFT * 3 + UP * 1,
            "v1": LEFT * 1 + UP * 1.5,
            "v2": RIGHT * 0.5 + UP * 0,
            "v3": LEFT * 2 + DOWN * 1,
            "v4": RIGHT * 2 + UP * 1,
        }
        dots = {k: Dot(v, color=WHITE, radius=0.1) for k, v in verts.items()}
        labels_v = {k: Text(k, font_size=18, color=GRAY).next_to(v, UP * 0.4) for k, v in verts.items()}

        with self.voiceover("먼저 꼭짓점 다섯 개를 놓겠습니다."):
            self.play(*[FadeIn(d) for d in dots.values()])
            self.play(*[Write(l) for l in labels_v.values()])

        edges_def = [("v0", "v1"), ("v1", "v2"), ("v0", "v3"), ("v1", "v3"), ("v3", "v2"), ("v2", "v4")]
        edges = [Line(verts[a], verts[b], color=BLUE, stroke_width=3) for a, b in edges_def]

        with self.voiceover("그리고 꼭짓점들을 선분으로 연결합니다."):
            self.play(*[Create(e) for e in edges])

        face = Polygon(verts["v1"], verts["v2"], verts["v3"],
                       color=GREEN, fill_color=GREEN, fill_opacity=0.35, stroke_width=0)

        with self.voiceover("세 꼭짓점 v1, v2, v3이 삼각형을 이루면, 그 내부를 채워서 2차 심플렉스로 만들 수 있습니다."):
            self.play(FadeIn(face))

        self.wait(0.5)
        self.play(FadeOut(section2), FadeOut(face),
                  *[FadeOut(e) for e in edges],
                  *[FadeOut(d) for d in dots.values()],
                  *[FadeOut(l) for l in labels_v.values()])

        # ── 3. Boundary Operator ───────────────────────────
        section3 = Text("Step 3: Boundary Operator ∂", font_size=36, color=ORANGE).to_edge(UP)

        with self.voiceover("핵심 개념은 경계 연산자입니다. 이 연산자는 심플렉스의 경계를 구합니다."):
            self.play(Write(section3))

        ex_line = Line(LEFT * 2, RIGHT * 0, color=BLUE, stroke_width=5)
        ex_a = Dot(LEFT * 2, color=RED, radius=0.13)
        ex_b = Dot(RIGHT * 0, color=RED, radius=0.13)
        la = Text("a", font_size=24).next_to(LEFT * 2, DOWN * 0.5)
        lb = Text("b", font_size=24).next_to(RIGHT * 0, DOWN * 0.5)
        eq1 = MathTex(r"\partial[a,b] = b - a", font_size=40, color=YELLOW).shift(DOWN * 2)

        with self.voiceover("선분 a b의 경계는 끝점 b에서 시작점 a를 뺀 것입니다. 즉, b 빼기 a 입니다."):
            self.play(Create(ex_line), FadeIn(ex_a), FadeIn(ex_b), Write(la), Write(lb))
            self.play(Write(eq1))

        self.wait(0.5)
        self.play(FadeOut(ex_line), FadeOut(ex_a), FadeOut(ex_b),
                  FadeOut(la), FadeOut(lb), FadeOut(eq1))

        tp = [UP * 1.5, LEFT * 1.5 + DOWN * 0.5, RIGHT * 1.5 + DOWN * 0.5]
        tri2 = Polygon(*tp, color=GREEN, fill_color=GREEN, fill_opacity=0.3, stroke_width=3)
        tv0 = Text("v₀", font_size=22).next_to(tp[0], UP * 0.4)
        tv1 = Text("v₁", font_size=22).next_to(tp[1], LEFT * 0.4)
        tv2 = Text("v₂", font_size=22).next_to(tp[2], RIGHT * 0.4)
        eq2 = MathTex(
            r"\partial[v_0,v_1,v_2] = [v_1,v_2] - [v_0,v_2] + [v_0,v_1]",
            font_size=30, color=YELLOW
        ).shift(DOWN * 2.2)

        with self.voiceover("삼각형의 경계는 세 변의 합입니다. 부호가 교대로 바뀌는 것이 중요한 특징입니다."):
            self.play(Create(tri2), Write(tv0), Write(tv1), Write(tv2))
            self.play(Write(eq2))

        key = MathTex(r"\partial \circ \partial = 0", font_size=48, color=RED).shift(DOWN * 3.2)
        with self.voiceover("그리고 가장 중요한 성질! 경계의 경계는 항상 0입니다. 이것이 호몰로지의 핵심입니다."):
            self.play(Write(key))

        self.wait(1)
        self.play(FadeOut(section3), FadeOut(tri2), FadeOut(tv0), FadeOut(tv1),
                  FadeOut(tv2), FadeOut(eq2), FadeOut(key))

        # ── 4. Homology Groups ─────────────────────────────
        section4 = Text("Step 4: Homology Groups Hₙ", font_size=36, color=PURPLE).to_edge(UP)

        with self.voiceover("이제 호몰로지 그룹을 정의합니다."):
            self.play(Write(section4))

        defn = VGroup(
            MathTex(r"Z_n = \ker(\partial_n)", font_size=36, color=BLUE),
            MathTex(r"B_n = \text{im}(\partial_{n+1})", font_size=36, color=GREEN),
            MathTex(r"H_n = Z_n / B_n", font_size=42, color=YELLOW),
        ).arrange(DOWN, buff=0.5).shift(UP * 0.3)

        desc = VGroup(
            Text("Zₙ : cycles (boundary = 0)", font_size=24, color=BLUE),
            Text("Bₙ : boundaries (image of ∂)", font_size=24, color=GREEN),
            Text("Hₙ : cycles that are NOT boundaries → holes!", font_size=24, color=YELLOW),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 2)

        with self.voiceover("Zn은 경계가 0인 사이클의 집합, Bn은 더 높은 차원의 경계로 나타나는 것들입니다."):
            self.play(Write(defn[0]), Write(desc[0]))
            self.play(Write(defn[1]), Write(desc[1]))

        with self.voiceover("호몰로지 그룹 Hn은 Zn을 Bn으로 나눈 몫 군입니다. 즉, 사이클이지만 경계가 아닌 것들, 바로 구멍을 나타냅니다!"):
            self.play(Write(defn[2]), Write(desc[2]))

        self.wait(1)
        self.play(FadeOut(section4), FadeOut(defn), FadeOut(desc))

        # ── 5. Intuitive Example ──────────────────────────
        section5 = Text("Step 5: Intuitive Example", font_size=36, color=RED).to_edge(UP)
        with self.voiceover("직관적인 예시로 이해해 봅시다."):
            self.play(Write(section5))

        circ_pts = [
            UP * 1.8,
            UP * 0.9 + RIGHT * 1.56,
            DOWN * 0.9 + RIGHT * 1.56,
            DOWN * 1.8,
            DOWN * 0.9 + LEFT * 1.56,
            UP * 0.9 + LEFT * 1.56,
        ]
        circ_dots = [Dot(p, color=WHITE, radius=0.1) for p in circ_pts]
        circ_edges = [Line(circ_pts[i], circ_pts[(i+1) % 6], color=BLUE, stroke_width=4)
                      for i in range(6)]

        circ_label = Text("Hollow hexagon ≈ Circle", font_size=26, color=GRAY).shift(DOWN * 2.5)

        with self.voiceover("속이 빈 육각형을 봐봅시다. 꼭짓점 6개와 변 6개로 이루어져 있습니다."):
            self.play(*[FadeIn(d) for d in circ_dots])
            self.play(*[Create(e) for e in circ_edges])
            self.play(Write(circ_label))

        h0 = MathTex(r"H_0 = \mathbb{Z}", font_size=36, color=GREEN).shift(RIGHT * 4 + UP * 1)
        h1 = MathTex(r"H_1 = \mathbb{Z}", font_size=36, color=YELLOW).shift(RIGHT * 4)
        h0desc = Text("1 connected component", font_size=20, color=GREEN).next_to(h0, DOWN, buff=0.1)
        h1desc = Text("1 loop (hole)", font_size=20, color=YELLOW).next_to(h1, DOWN, buff=0.1)

        with self.voiceover("이 도형의 H0는 정수 Z입니다. 연결된 조각이 하나라는 뜻입니다."):
            self.play(Write(h0), Write(h0desc))

        with self.voiceover("그리고 H1도 정수 Z입니다. 1차원 구멍, 즉 루프가 하나 있다는 뜻입니다! 속이 비어 있죠."):
            self.play(Write(h1), Write(h1desc))

        self.wait(0.5)

        filled = Polygon(*circ_pts, color=GREEN, fill_color=GREEN, fill_opacity=0.4, stroke_width=0)
        h1_zero = MathTex(r"H_1 = 0", font_size=36, color=RED).shift(RIGHT * 4 + DOWN * 1.5)
        h1_zero_desc = Text("Hole is filled!", font_size=20, color=RED).next_to(h1_zero, DOWN, buff=0.1)

        with self.voiceover("만약 속을 채우면 어떻게 될까요? H1이 0이 됩니다. 구멍이 사라진 것이죠!"):
            self.play(FadeIn(filled))
            self.play(Write(h1_zero), Write(h1_zero_desc))

        self.wait(1)
        self.play(*[FadeOut(x) for x in [section5, filled, circ_label, h0, h1,
                                          h0desc, h1desc, h1_zero, h1_zero_desc,
                                          *circ_dots, *circ_edges]])

        # ── 6. Summary ────────────────────────────────────
        summary_title = Text("Summary", font_size=48, color=YELLOW).to_edge(UP)
        with self.voiceover("정리해 봅시다."):
            self.play(Write(summary_title))

        summary = VGroup(
            Text("• Simplex: basic building block (point, edge, triangle, tetrahedron...)", font_size=24),
            Text("• Boundary operator ∂: maps a simplex to its boundary", font_size=24),
            Text("• ∂ ∘ ∂ = 0: the boundary of a boundary is empty", font_size=24, color=ORANGE),
            Text("• Hₙ = ker(∂ₙ) / im(∂ₙ₊₁)", font_size=24),
            Text("• rank(Hₙ) = number of n-dimensional holes (Betti number)", font_size=24, color=YELLOW),
        ).arrange(DOWN, buff=0.42, aligned_edge=LEFT).shift(DOWN * 0.3)

        with self.voiceover("심플렉스는 기본 도형, 경계 연산자는 그 경계를 구하는 연산, 그리고 경계의 경계는 항상 0입니다."):
            self.play(Write(summary[0]))
            self.play(Write(summary[1]))
            self.play(Write(summary[2]))

        with self.voiceover("호몰로지 그룹 Hn의 랭크가 바로 n차원 구멍의 수, 즉 베티 수입니다. 호몰로지는 공간의 구멍을 대수적으로 세는 강력한 도구입니다."):
            self.play(Write(summary[3]))
            self.play(Write(summary[4]))

        self.wait(1)

        finale = Text("Homology is the language of holes.", font_size=38, color=YELLOW)
        finale.shift(DOWN * 2.8)
        with self.voiceover("결론적으로, 호몰로지는 공간의 구멍을 세는 언어입니다. 감사합니다!"):
            self.play(Write(finale))

        self.wait(2)
