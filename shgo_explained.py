from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService
import numpy as np


class SHGOExplained(VoiceoverScene):
    def construct(self):
        self.set_speech_service(GTTSService(lang="ko", tld="com"))

        # ── 0. Title ─────────────────────────────────────────
        title = Text("SHGO", font_size=72, color=YELLOW)
        full = Text("Simplicial Homology Global Optimization", font_size=28, color=WHITE)
        full.next_to(title, DOWN, buff=0.3)
        tag = Text("Why topology solves global optimization", font_size=22, color=GRAY)
        tag.next_to(full, DOWN, buff=0.2)

        with self.voiceover("안녕하세요. 오늘은 단체 호몰로지를 이용한 전역 최적화 알고리즘, SHGO에 대해 깊이 있게 알아보겠습니다."):
            self.play(Write(title))
            self.play(FadeIn(full), FadeIn(tag))
        self.wait(0.5)
        self.play(FadeOut(title), FadeOut(full), FadeOut(tag))

        # ── 1. The Problem: Local Minima ─────────────────────
        sec1 = Text("Part 1: The Problem — Local Minima", font_size=32, color=BLUE).to_edge(UP)
        with self.voiceover("전역 최적화의 핵심 어려움은 지역 최솟값의 함정입니다. 왜 그런지 시각적으로 살펴봅시다."):
            self.play(Write(sec1))

        axes = Axes(
            x_range=[-4, 4, 1], y_range=[-1.5, 4, 1],
            x_length=9, y_length=5,
            axis_config={"color": GRAY},
        ).shift(DOWN * 0.3)

        def f(x):
            return 0.1 * x**4 - 0.5 * x**2 - 0.3 * np.sin(3 * x) + 0.5

        curve = axes.plot(f, color=BLUE, stroke_width=3)

        with self.voiceover("이런 복잡한 함수를 최소화한다고 생각해봅시다. 여러 골짜기, 즉 지역 최솟값이 존재합니다."):
            self.play(Create(axes), Create(curve))

        # 지역 최솟값 표시
        local_mins_x = [-1.85, 1.9]
        global_min_x = 1.9

        lm_dots = []
        for x in local_mins_x:
            y = f(x)
            d = Dot(axes.c2p(x, y), color=RED, radius=0.12)
            lm_dots.append(d)

        lm_label = Text("Local minima", font_size=22, color=RED).shift(LEFT * 3 + UP * 1.5)
        arrow1 = Arrow(lm_label.get_bottom(), axes.c2p(-1.85, f(-1.85)), color=RED, buff=0.1)

        with self.voiceover("빨간 점들이 지역 최솟값입니다. 일반적인 경사 하강법은 시작점에 따라 다른 지역 최솟값에 빠집니다."):
            self.play(*[FadeIn(d) for d in lm_dots])
            self.play(Write(lm_label), GrowArrow(arrow1))

        # 경사 하강 시뮬레이션
        start_dot = Dot(axes.c2p(-3.5, f(-3.5)), color=GREEN, radius=0.14)
        with self.voiceover("예를 들어 왼쪽에서 시작하면 왼쪽 골짜기에 갇힙니다. 전역 최솟값을 절대 찾지 못하죠."):
            self.play(FadeIn(start_dot))
            path_pts = [axes.c2p(x, f(x)) for x in np.linspace(-3.5, -1.85, 40)]
            self.play(MoveAlongPath(start_dot, VMobject().set_points_smoothly(path_pts)), run_time=2)

        global_label = Text("Global minimum", font_size=22, color=YELLOW).shift(RIGHT * 3 + UP * 1.5)
        arrow2 = Arrow(global_label.get_bottom(), axes.c2p(1.9, f(1.9)), color=YELLOW, buff=0.1)
        with self.voiceover("진짜 전역 최솟값은 오른쪽에 있는데, 왼쪽에서 시작하면 영원히 모릅니다. 이것이 전역 최적화의 핵심 문제입니다."):
            self.play(Write(global_label), GrowArrow(arrow2))

        self.wait(0.5)
        self.play(FadeOut(sec1), FadeOut(axes), FadeOut(curve),
                  *[FadeOut(d) for d in lm_dots],
                  FadeOut(lm_label), FadeOut(arrow1),
                  FadeOut(start_dot), FadeOut(global_label), FadeOut(arrow2))

        # ── 2. Key Insight: Sublevel Sets ────────────────────
        sec2 = Text("Part 2: Sublevel Sets & Topology", font_size=32, color=TEAL).to_edge(UP)
        with self.voiceover("SHGO의 핵심 인사이트는 함수의 서브레벨 집합의 위상을 분석하는 것입니다."):
            self.play(Write(sec2))

        axes2 = Axes(
            x_range=[-4, 4, 1], y_range=[-1.5, 4, 1],
            x_length=9, y_length=5,
            axis_config={"color": GRAY},
        ).shift(DOWN * 0.3)
        curve2 = axes2.plot(f, color=BLUE, stroke_width=3)
        self.play(Create(axes2), Create(curve2))

        # 서브레벨 집합 설명
        c_val = 0.3
        h_line = axes2.plot(lambda x: c_val, color=YELLOW, stroke_width=2, x_range=[-4, 4])
        c_label = MathTex(r"f(x) \leq c", font_size=32, color=YELLOW).shift(RIGHT * 4 + UP * 2)

        with self.voiceover("수평선 y = c를 그어봅시다. 이 선 아래에 있는 x들의 집합이 서브레벨 집합입니다. f(x)가 c 이하인 구간들이죠."):
            self.play(Create(h_line), Write(c_label))

        # 서브레벨 집합 하이라이트 (두 구간)
        region1 = axes2.get_area(
            axes2.plot(f, x_range=[-2.6, -1.1]),
            x_range=[-2.6, -1.1], color=YELLOW, opacity=0.3
        )
        region2 = axes2.get_area(
            axes2.plot(f, x_range=[1.1, 2.7]),
            x_range=[1.1, 2.7], color=YELLOW, opacity=0.3
        )

        comp_label = Text("2 connected components", font_size=24, color=ORANGE).shift(DOWN * 3)
        with self.voiceover("c가 낮을 때는 서브레벨 집합이 두 개의 분리된 구간으로 나뉩니다. 즉, H₀의 연결 성분이 2개입니다. 이 각각이 하나의 basin에 대응합니다!"):
            self.play(FadeIn(region1), FadeIn(region2))
            self.play(Write(comp_label))

        self.wait(1)

        # c 올리기
        c_val2 = 1.5
        h_line2 = axes2.plot(lambda x: c_val2, color=GREEN, stroke_width=2, x_range=[-4, 4])
        region3 = axes2.get_area(
            axes2.plot(f, x_range=[-3.2, 3.2]),
            x_range=[-3.2, 3.2], color=GREEN, opacity=0.2
        )
        comp_label2 = Text("1 connected component → basins merged", font_size=22, color=GREEN).shift(DOWN * 3)

        with self.voiceover("c를 올리면 두 구간이 합쳐져서 연결 성분이 1개가 됩니다. 이 순간이 바로 두 basin이 merge되는 시점입니다. 호몰로지가 이를 정확히 포착합니다."):
            self.play(FadeOut(h_line), FadeOut(region1), FadeOut(region2), FadeOut(comp_label))
            self.play(Create(h_line2), FadeIn(region3))
            self.play(Write(comp_label2))

        self.wait(1)
        self.play(FadeOut(sec2), FadeOut(axes2), FadeOut(curve2),
                  FadeOut(h_line2), FadeOut(region3), FadeOut(comp_label2), FadeOut(c_label))

        # ── 3. Persistent Homology Connection ────────────────
        sec3 = Text("Part 3: Persistence & Basin Detection", font_size=32, color=PURPLE).to_edge(UP)
        with self.voiceover("이 개념을 더 엄밀하게 만든 것이 지속 호몰로지입니다. c를 연속으로 올리면서 위상 변화를 추적합니다."):
            self.play(Write(sec3))

        # Persistence diagram 개념
        pd_axes = Axes(
            x_range=[0, 3, 0.5], y_range=[0, 3, 0.5],
            x_length=5, y_length=5,
            axis_config={"color": GRAY},
            x_axis_config={"label_direction": DOWN},
        ).shift(LEFT * 2)
        pd_xlabel = Text("Birth (c)", font_size=20, color=GRAY).next_to(pd_axes, DOWN)
        pd_ylabel = Text("Death (c)", font_size=20, color=GRAY).next_to(pd_axes, LEFT)

        diag_line = pd_axes.plot(lambda x: x, color=GRAY, stroke_width=1, x_range=[0, 3])

        with self.voiceover("지속성 다이어그램을 봅시다. 각 점은 하나의 연결 성분, 즉 basin을 나타냅니다. x축은 birth, 이 basin이 나타난 c값, y축은 death, 다른 basin에 흡수된 c값입니다."):
            self.play(Create(pd_axes), Write(pd_xlabel), Write(pd_ylabel))
            self.play(Create(diag_line))

        # 점들: 각 basin
        p1 = Dot(pd_axes.c2p(0.1, 2.8), color=RED, radius=0.1)  # global min: born early, dies late
        p2 = Dot(pd_axes.c2p(0.2, 0.8), color=ORANGE, radius=0.1)  # local min
        p3 = Dot(pd_axes.c2p(0.5, 0.7), color=ORANGE, radius=0.1)  # shallow local min

        p1_label = Text("Global basin\n(long-lived)", font_size=16, color=RED).next_to(p1, RIGHT, buff=0.1)
        p2_label = Text("Local basin", font_size=16, color=ORANGE).next_to(p2, RIGHT, buff=0.1)

        with self.voiceover("대각선에서 멀리 떨어진 점일수록 오래 살아남는 basin, 즉 중요한 극값입니다. 이것이 SHGO가 지역 최솟값의 개수와 위치를 파악하는 방법입니다."):
            self.play(FadeIn(p1), Write(p1_label))
            self.play(FadeIn(p2), FadeIn(p3), Write(p2_label))

        # 오른쪽에 설명
        insight = VGroup(
            Text("Key insight:", font_size=22, color=YELLOW),
            Text("Each H₀ component", font_size=20),
            Text("= one basin of attraction", font_size=20),
            Text("= one local minimum", font_size=20, color=GREEN),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).shift(RIGHT * 3.5)

        with self.voiceover("핵심입니다. H₀의 각 연결 성분이 정확히 하나의 basin of attraction, 즉 하나의 지역 최솟값에 대응합니다. 이게 SHGO의 이론적 토대입니다."):
            self.play(Write(insight))

        self.wait(1)
        self.play(FadeOut(sec3), FadeOut(pd_axes), FadeOut(pd_xlabel), FadeOut(pd_ylabel),
                  FadeOut(diag_line), FadeOut(p1), FadeOut(p2), FadeOut(p3),
                  FadeOut(p1_label), FadeOut(p2_label), FadeOut(insight))

        # ── 4. Building the Simplicial Complex ───────────────
        sec4 = Text("Part 4: Sampling & Simplicial Complex", font_size=30, color=ORANGE).to_edge(UP)
        with self.voiceover("이제 실제로 어떻게 구현하는지 봅시다. SHGO는 먼저 Sobol 수열로 탐색 공간을 균일하게 샘플링합니다."):
            self.play(Write(sec4))

        # 2D 예시로
        plane = Axes(
            x_range=[0, 1, 0.25], y_range=[0, 1, 0.25],
            x_length=5, y_length=5,
            axis_config={"color": GRAY},
        ).shift(LEFT * 2.5)
        plane_label = Text("Search space", font_size=20, color=GRAY).next_to(plane, DOWN)

        self.play(Create(plane), Write(plane_label))

        # Sobol 샘플 포인트 (미리 계산된 값)
        np.random.seed(42)
        sobol_pts = [
            (0.5, 0.5), (0.25, 0.75), (0.75, 0.25), (0.125, 0.375),
            (0.625, 0.875), (0.375, 0.125), (0.875, 0.625), (0.0625, 0.5625),
            (0.5625, 0.3125), (0.3125, 0.0625), (0.8125, 0.9375), (0.1875, 0.8125),
        ]

        sample_dots = [Dot(plane.c2p(x, y), color=BLUE, radius=0.08) for x, y in sobol_pts]

        with self.voiceover("Sobol 수열은 의사난수보다 훨씬 균일하게 공간을 커버합니다. 이게 중요한 이유는, 어떤 basin도 빠뜨리지 않기 위해서입니다."):
            self.play(AnimationGroup(*[FadeIn(d) for d in sample_dots], lag_ratio=0.1), run_time=2)

        # Delaunay triangulation처럼 연결
        tri_edges = [
            (0, 1), (0, 2), (0, 3), (1, 3), (1, 4), (2, 5), (2, 6),
            (3, 7), (4, 8), (5, 9), (6, 10), (7, 11), (0, 7), (1, 8),
            (2, 9), (3, 4), (5, 6),
        ]
        edges_mob = []
        for i, j in tri_edges:
            if i < len(sobol_pts) and j < len(sobol_pts):
                e = Line(
                    plane.c2p(*sobol_pts[i]),
                    plane.c2p(*sobol_pts[j]),
                    color=BLUE_A, stroke_width=1.5, stroke_opacity=0.6
                )
                edges_mob.append(e)

        with self.voiceover("그 다음, 이 샘플 점들을 Delaunay 삼각분할로 연결해서 심플리셜 컴플렉스를 만듭니다. 각 삼각형이 하나의 2-심플렉스입니다."):
            self.play(AnimationGroup(*[Create(e) for e in edges_mob], lag_ratio=0.05), run_time=2)

        # 오른쪽 설명
        right_box = VGroup(
            Text("Sobol sampling:", font_size=22, color=YELLOW),
            Text("• Low-discrepancy sequence", font_size=18),
            Text("• Covers space uniformly", font_size=18),
            Text("• No basin is missed", font_size=18, color=GREEN),
            Text(" ", font_size=10),
            Text("Delaunay triangulation:", font_size=22, color=YELLOW),
            Text("• Maximizes minimum angle", font_size=18),
            Text("• Optimal for homology", font_size=18),
            Text("• Reflects true topology", font_size=18, color=GREEN),
        ).arrange(DOWN, buff=0.18, aligned_edge=LEFT).shift(RIGHT * 3.2)

        with self.voiceover("Sobol 샘플링은 어떤 구역도 빠뜨리지 않고, Delaunay 삼각분할은 실제 위상 구조를 가장 잘 반영하는 심플리셜 컴플렉스를 만들어줍니다."):
            self.play(Write(right_box))

        self.wait(1)
        self.play(FadeOut(sec4), FadeOut(plane), FadeOut(plane_label),
                  *[FadeOut(d) for d in sample_dots],
                  *[FadeOut(e) for e in edges_mob],
                  FadeOut(right_box))

        # ── 5. H₀ Computation ────────────────────────────────
        sec5 = Text("Part 5: Computing H₀ on the Complex", font_size=30, color=GREEN).to_edge(UP)
        with self.voiceover("이제 이 심플리셜 컴플렉스 위에서 H₀를 계산합니다. H₀는 연결 성분의 수를 셉니다."):
            self.play(Write(sec5))

        # 1D 함수 위에서 심플리셜 컴플렉스
        axes3 = Axes(
            x_range=[-4, 4, 1], y_range=[-1.5, 4, 1],
            x_length=10, y_length=5,
            axis_config={"color": GRAY},
        ).shift(DOWN * 0.3)
        curve3 = axes3.plot(f, color=BLUE, stroke_width=2)
        self.play(Create(axes3), Create(curve3))

        # 샘플 점들을 함수 위에 올림
        sample_xs = np.linspace(-3.8, 3.8, 14)
        sample_ys = [f(x) for x in sample_xs]
        s_dots = [Dot(axes3.c2p(x, y), color=WHITE, radius=0.09) for x, y in zip(sample_xs, sample_ys)]

        with self.voiceover("샘플 점들을 함수 그래프 위에 올립니다."):
            self.play(AnimationGroup(*[FadeIn(d) for d in s_dots], lag_ratio=0.1))

        # c 레벨에 따른 색칠
        c_thresh = 0.5
        h_thresh = axes3.plot(lambda x: c_thresh, color=YELLOW, stroke_width=2, x_range=[-4, 4])

        below_color = GREEN
        above_color = RED_A

        colored_dots = []
        for d, (x, y) in zip(s_dots, zip(sample_xs, sample_ys)):
            if y <= c_thresh:
                colored_dots.append(d.animate.set_color(below_color))
            else:
                colored_dots.append(d.animate.set_color(above_color))

        with self.voiceover("threshold c를 설정합니다. c 이하인 점들 (초록)이 서브레벨 집합에 속하는 꼭짓점들입니다."):
            self.play(Create(h_thresh))
            self.play(AnimationGroup(*colored_dots, lag_ratio=0.05))

        # 초록 점들 사이 연결
        below_xs = [(x, y) for x, y in zip(sample_xs, sample_ys) if y <= c_thresh]
        conn_edges = []
        for i in range(len(below_xs) - 1):
            x1, y1 = below_xs[i]
            x2, y2 = below_xs[i+1]
            if abs(x1 - x2) < 1.5:  # 인접한 것만
                e = Line(axes3.c2p(x1, y1), axes3.c2p(x2, y2), color=GREEN, stroke_width=3)
                conn_edges.append(e)

        with self.voiceover("이 점들 사이의 엣지를 연결하면 심플리셜 1-체인이 됩니다. 연결된 덩어리의 수가 H₀의 rank, 즉 basin의 수입니다."):
            self.play(AnimationGroup(*[Create(e) for e in conn_edges], lag_ratio=0.1))

        # 컴포넌트 라벨
        comp1 = Text("Component 1", font_size=18, color=GREEN).shift(LEFT * 2.5 + DOWN * 3)
        comp2 = Text("Component 2", font_size=18, color=GREEN).shift(RIGHT * 2 + DOWN * 3)
        rank_label = MathTex(r"\text{rank}(H_0) = 2 \Rightarrow 2 \text{ basins}", font_size=30, color=YELLOW).shift(UP * 2.5)

        with self.voiceover("두 개의 연결 성분이 보입니다. rank H₀ = 2, 즉 두 개의 basin이 있다는 뜻입니다. SHGO는 이 두 곳 각각에서 지역 최적화를 실행합니다."):
            self.play(Write(comp1), Write(comp2), Write(rank_label))

        self.wait(1)
        self.play(FadeOut(sec5), FadeOut(axes3), FadeOut(curve3),
                  *[FadeOut(d) for d in s_dots],
                  FadeOut(h_thresh),
                  *[FadeOut(e) for e in conn_edges],
                  FadeOut(comp1), FadeOut(comp2), FadeOut(rank_label))

        # ── 6. The Full SHGO Algorithm ────────────────────────
        sec6 = Text("Part 6: The SHGO Algorithm", font_size=32, color=YELLOW).to_edge(UP)
        with self.voiceover("이제 전체 SHGO 알고리즘의 흐름을 정리해봅시다."):
            self.play(Write(sec6))

        steps = VGroup(
            VGroup(
                Text("①", font_size=28, color=YELLOW),
                Text("Sample with Sobol sequence", font_size=24),
                Text("→ uniform coverage of search space", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Text("②", font_size=28, color=YELLOW),
                Text("Build simplicial complex (Delaunay)", font_size=24),
                Text("→ triangulate the sample points", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Text("③", font_size=28, color=YELLOW),
                Text("Compute H₀ at sublevel set", font_size=24),
                Text("→ count connected components", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Text("④", font_size=28, color=YELLOW),
                Text("Each component = one basin", font_size=24),
                Text("→ identify local minimum candidates", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Text("⑤", font_size=28, color=YELLOW),
                Text("Run local optimizer in each basin", font_size=24),
                Text("→ find exact local minimum", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.2),
            VGroup(
                Text("⑥", font_size=28, color=YELLOW),
                Text("Return global minimum", font_size=24, color=GREEN),
                Text("→ minimum over all local minima", font_size=20, color=GRAY),
            ).arrange(RIGHT, buff=0.2),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).shift(DOWN * 0.2 + LEFT * 0.5)

        with self.voiceover("첫째, Sobol 수열로 샘플링합니다. 공간을 균일하게 덮습니다."):
            self.play(Write(steps[0]))
        with self.voiceover("둘째, Delaunay 삼각분할로 심플리셜 컴플렉스를 만듭니다."):
            self.play(Write(steps[1]))
        with self.voiceover("셋째, 서브레벨 집합에서 H₀를 계산합니다. 연결 성분을 셉니다."):
            self.play(Write(steps[2]))
        with self.voiceover("넷째, 각 연결 성분이 하나의 basin에 대응합니다. 지역 최솟값 후보가 식별됩니다."):
            self.play(Write(steps[3]))
        with self.voiceover("다섯째, 각 basin에서 지역 최적화 알고리즘을 실행합니다."):
            self.play(Write(steps[4]))
        with self.voiceover("마지막으로 모든 지역 최솟값 중 가장 작은 것이 전역 최솟값입니다."):
            self.play(Write(steps[5]))

        self.wait(1)
        self.play(FadeOut(sec6), FadeOut(steps))

        # ── 7. Why It Works: Theoretical Guarantee ───────────
        sec7 = Text("Part 7: Why Does It Work?", font_size=32, color=RED).to_edge(UP)
        with self.voiceover("왜 이 방법이 이론적으로 올바른지 설명하겠습니다."):
            self.play(Write(sec7))

        theorem = VGroup(
            Text("Theorem (Endres & Sandrock, 2018)", font_size=24, color=YELLOW),
            Text(" ", font_size=8),
            Text("Under regularity conditions, as n → ∞:", font_size=22),
            Text("the simplicial complex built on Sobol samples", font_size=22),
            Text("converges to the true sublevel set topology.", font_size=22, color=GREEN),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).shift(UP * 1.2 + LEFT * 1)

        box = SurroundingRectangle(theorem, color=YELLOW, buff=0.3)

        with self.voiceover("Endres와 Sandrock의 2018년 논문에서 증명된 핵심 정리입니다. 샘플 수 n이 증가할수록, Sobol 샘플로 만든 심플리셜 컴플렉스는 실제 서브레벨 집합의 위상으로 수렴합니다."):
            self.play(Write(theorem), Create(box))

        implications = VGroup(
            Text("Implications:", font_size=22, color=ORANGE),
            Text("• All basins are eventually detected", font_size=20),
            Text("• No local minimum is missed (asymptotically)", font_size=20),
            Text("• Global optimum is guaranteed to be found", font_size=20, color=GREEN),
            Text("• Efficient: local optimizer only runs where needed", font_size=20),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).shift(DOWN * 2 + LEFT * 1)

        with self.voiceover("이로부터 중요한 결론이 나옵니다. 샘플이 충분히 많으면 모든 basin이 탐지되고, 어떤 지역 최솟값도 빠뜨리지 않으며, 전역 최솟값을 반드시 찾습니다. 그리고 필요한 곳에서만 지역 최적화를 실행하므로 효율적입니다."):
            self.play(Write(implications))

        self.wait(1)
        self.play(FadeOut(sec7), FadeOut(theorem), FadeOut(box), FadeOut(implications))

        # ── 8. Comparison ────────────────────────────────────
        sec8 = Text("Part 8: SHGO vs Other Methods", font_size=32, color=TEAL).to_edge(UP)
        with self.voiceover("다른 전역 최적화 방법들과 비교해봅시다."):
            self.play(Write(sec8))

        table_data = VGroup(
            # Header
            VGroup(
                Text("Method", font_size=20, color=YELLOW),
                Text("Strategy", font_size=20, color=YELLOW),
                Text("Guarantee", font_size=20, color=YELLOW),
                Text("Efficiency", font_size=20, color=YELLOW),
            ).arrange(RIGHT, buff=0.8),
            # Row 1
            VGroup(
                Text("Random Search", font_size=18),
                Text("Random sampling", font_size=18),
                Text("None", font_size=18, color=RED),
                Text("Low", font_size=18, color=RED),
            ).arrange(RIGHT, buff=0.8),
            # Row 2
            VGroup(
                Text("Simulated Annealing", font_size=18),
                Text("Probabilistic jump", font_size=18),
                Text("Probabilistic", font_size=18, color=ORANGE),
                Text("Medium", font_size=18, color=ORANGE),
            ).arrange(RIGHT, buff=0.8),
            # Row 3
            VGroup(
                Text("Basin Hopping", font_size=18),
                Text("Random perturbation", font_size=18),
                Text("None", font_size=18, color=RED),
                Text("Medium", font_size=18, color=ORANGE),
            ).arrange(RIGHT, buff=0.8),
            # Row 4 (SHGO)
            VGroup(
                Text("SHGO", font_size=18, color=GREEN),
                Text("Topological analysis", font_size=18, color=GREEN),
                Text("Asymptotic", font_size=18, color=GREEN),
                Text("High", font_size=18, color=GREEN),
            ).arrange(RIGHT, buff=0.8),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).shift(DOWN * 0.3)

        h_line_table = Line(table_data[0].get_left(), table_data[0].get_right(), color=GRAY).next_to(table_data[0], DOWN, buff=0.1)

        with self.voiceover("무작위 탐색은 보장이 없고, 시뮬레이션 어닐링은 확률적 보장만 있습니다. Basin hopping도 보장이 없습니다. SHGO는 위상 분석으로 점근적 보장과 높은 효율성을 동시에 달성합니다."):
            self.play(Write(table_data[0]), Create(h_line_table))
            for row in table_data[1:]:
                self.play(Write(row), run_time=0.6)

        highlight = SurroundingRectangle(table_data[4], color=GREEN, buff=0.1)
        self.play(Create(highlight))
        self.wait(1)
        self.play(FadeOut(sec8), FadeOut(table_data), FadeOut(h_line_table), FadeOut(highlight))

        # ── 9. Final Summary ──────────────────────────────────
        final_title = Text("Why SHGO Works", font_size=48, color=YELLOW).to_edge(UP)
        with self.voiceover("마지막으로 SHGO가 왜 작동하는지 한 문장으로 요약합니다."):
            self.play(Write(final_title))

        core = VGroup(
            Text("The topology of sublevel sets", font_size=30, color=WHITE),
            Text("encodes the structure of basins.", font_size=30, color=WHITE),
            Text(" ", font_size=10),
            MathTex(r"H_0\bigl(\{x : f(x) \leq c\}\bigr)", font_size=36, color=BLUE),
            MathTex(r"\cong \bigoplus_{\text{basins}} \mathbb{Z}", font_size=36, color=GREEN),
            Text(" ", font_size=10),
            Text("Count the components → find every minimum.", font_size=26, color=YELLOW),
        ).arrange(DOWN, buff=0.3).shift(DOWN * 0.2)

        with self.voiceover("서브레벨 집합의 위상이 basin의 구조를 인코딩합니다. H₀가 정수의 직합과 동형인데, 각 정수가 하나의 basin에 대응합니다. 성분의 수를 세면 모든 최솟값을 찾을 수 있습니다. 이것이 SHGO의 핵심 원리입니다."):
            self.play(Write(core))

        self.wait(3)
