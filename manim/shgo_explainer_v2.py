from manim import *
import numpy as np


class SHGOExplainerV2(Scene):
    """SHGO 원리 심층 설명 영상 (v2) — 각 개념의 의미를 충분히 풀어씀."""

    def ktext(self, s, size=30, color=WHITE):
        return Text(s, font="NanumGothic", font_size=size, color=color)

    def ktitle(self, s):
        return self.ktext(s, 36, BLUE_B).to_edge(UP, buff=0.4)

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects])

    def construct(self):
        self.camera.background_color = "#0D1220"

        self.scene_1_problem()
        self.scene_2_what_is_simplex()
        self.scene_3_simplicial_complex()
        self.scene_4_sublevel_set()
        self.scene_5_homology()
        self.scene_6_algorithm_loop()
        self.scene_7_convergence()
        self.scene_8_summary()

    # ──────────────────────────────────────────
    # Scene 1: 전역 최적화의 어려움
    # ──────────────────────────────────────────
    def scene_1_problem(self):
        title = self.ktitle("전역 최적화 문제란?")
        self.play(FadeIn(title, shift=UP))

        # 다봉 함수 그래프
        ax = Axes(
            x_range=[0, 10, 2], y_range=[-2, 5, 1],
            x_length=9, y_length=4,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.2)
        func = lambda x: np.sin(x * 1.5) * 2 + 0.15 * (x - 5) ** 2 - 1
        graph = ax.plot(func, x_range=[0.3, 9.7], color=YELLOW)

        self.play(Create(ax), Create(graph))

        # 지역 최소 표시
        local1 = Dot(ax.c2p(2.1, func(2.1)), color=RED, radius=0.08)
        local2 = Dot(ax.c2p(6.3, func(6.3)), color=RED, radius=0.08)
        glob = Dot(ax.c2p(4.2, func(4.2)), color=GREEN, radius=0.1)

        l1_label = self.ktext("지역 최소", 22, RED).next_to(local1, UP, buff=0.15)
        l2_label = self.ktext("지역 최소", 22, RED).next_to(local2, UP, buff=0.15)
        g_label = self.ktext("전역 최소", 22, GREEN).next_to(glob, DOWN, buff=0.15)

        self.play(FadeIn(local1), FadeIn(local2), FadeIn(glob))
        self.play(FadeIn(l1_label), FadeIn(l2_label), FadeIn(g_label))
        self.wait(1)

        # 설명
        e1 = self.ktext(
            "함수에 여러 개의 골짜기(지역 최소)가 있을 때,", 28
        ).to_edge(DOWN, buff=1.2)
        e2 = self.ktext(
            "일반적인 경사 하강법은 가장 가까운 골짜기에 빠진다.", 28
        ).next_to(e1, DOWN, buff=0.15)
        e3 = self.ktext(
            "SHGO는 '모든 골짜기를 먼저 찾고, 그 중 가장 깊은 것을 고른다.'", 28, GOLD
        ).next_to(e2, DOWN, buff=0.15)

        self.play(Write(e1))
        self.wait(1.5)
        self.play(Write(e2))
        self.wait(1.5)
        self.play(Write(e3))
        self.wait(2.5)
        self.clear_all()

    # ──────────────────────────────────────────
    # Scene 2: 심플렉스란 무엇인가
    # ──────────────────────────────────────────
    def scene_2_what_is_simplex(self):
        title = self.ktitle("심플렉스(Simplex)란 무엇인가?")
        self.play(FadeIn(title, shift=UP))

        e1 = self.ktext(
            "심플렉스란 주어진 차원에서 가장 단순한 다면체이다.", 28
        ).next_to(title, DOWN, buff=0.5)
        self.play(Write(e1))
        self.wait(1.5)

        # 0-simplex: 점
        dot = Dot(LEFT * 4.5 + DOWN * 0.5, radius=0.1, color=YELLOW)
        dot_label = self.ktext("0차: 점", 24, YELLOW).next_to(dot, DOWN, buff=0.3)

        # 1-simplex: 선분
        line = Line(LEFT * 2.5 + DOWN * 0.2, LEFT * 1.0 + DOWN * 0.8, color=TEAL, stroke_width=3)
        l_dots = VGroup(
            Dot(LEFT * 2.5 + DOWN * 0.2, radius=0.07, color=YELLOW),
            Dot(LEFT * 1.0 + DOWN * 0.8, radius=0.07, color=YELLOW),
        )
        line_label = self.ktext("1차: 선분", 24, TEAL).next_to(line, DOWN, buff=0.3)

        # 2-simplex: 삼각형
        tri = Polygon(
            RIGHT * 0.3 + DOWN * 0.1,
            RIGHT * 1.8 + DOWN * 0.1,
            RIGHT * 1.0 + DOWN * 1.0,
            color=GREEN, fill_opacity=0.3, stroke_width=2,
        )
        tri_label = self.ktext("2차: 삼각형", 24, GREEN).next_to(tri, DOWN, buff=0.3)

        # 3-simplex: 사면체 (2D 투영)
        tet_pts = [
            RIGHT * 3.0 + DOWN * 0.1,
            RIGHT * 4.5 + DOWN * 0.1,
            RIGHT * 3.7 + DOWN * 1.0,
            RIGHT * 3.9 + DOWN * 0.3,
        ]
        tet_faces = VGroup(
            Polygon(tet_pts[0], tet_pts[1], tet_pts[2], color=PURPLE, fill_opacity=0.15, stroke_width=1.5),
            Polygon(tet_pts[0], tet_pts[1], tet_pts[3], color=PURPLE, fill_opacity=0.1, stroke_width=1.5),
            Polygon(tet_pts[0], tet_pts[2], tet_pts[3], color=PURPLE, fill_opacity=0.1, stroke_width=1.5),
            Polygon(tet_pts[1], tet_pts[2], tet_pts[3], color=PURPLE, fill_opacity=0.1, stroke_width=1.5),
        )
        tet_label = self.ktext("3차: 사면체", 24, PURPLE).next_to(tet_faces, DOWN, buff=0.3)

        self.play(FadeIn(dot), FadeIn(dot_label))
        self.play(Create(line), FadeIn(l_dots), FadeIn(line_label))
        self.play(Create(tri), FadeIn(tri_label))
        self.play(Create(tet_faces), FadeIn(tet_label))
        self.wait(1.5)

        e2 = self.ktext(
            "n차원 심플렉스는 n+1개의 꼭짓점을 가지며,", 28
        ).to_edge(DOWN, buff=0.9)
        e3 = self.ktext(
            "공간을 빈틈없이 채우는 타일링의 기본 단위로 사용된다.", 28
        ).next_to(e2, DOWN, buff=0.15)
        self.play(Write(e2), Write(e3))
        self.wait(2.5)
        self.clear_all()

    # ──────────────────────────────────────────
    # Scene 3: 심플렉스 복합체로 탐색 공간 분할
    # ──────────────────────────────────────────
    def scene_3_simplicial_complex(self):
        title = self.ktitle("탐색 공간을 심플렉스로 분할하기")
        self.play(FadeIn(title, shift=UP))

        e1 = self.ktext(
            "SHGO는 탐색 공간의 경계를 꼭짓점으로 삼아", 28
        ).next_to(title, DOWN, buff=0.35)
        e2 = self.ktext(
            "심플렉스(삼각형)들로 공간을 빈틈없이 분할한다.", 28
        ).next_to(e1, DOWN, buff=0.12)
        self.play(Write(e1), Write(e2))
        self.wait(1.5)

        # 좌표계 + 삼각 분할
        ax = Axes(
            x_range=[0, 1, 0.25], y_range=[0, 1, 0.25],
            x_length=5, y_length=5,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.5)

        # 격자점 (4x4 정도)
        grid_pts = []
        for i in range(5):
            for j in range(5):
                grid_pts.append([i / 4, j / 4])
        dots = VGroup(*[
            Dot(ax.c2p(p[0], p[1]), radius=0.04, color=YELLOW) for p in grid_pts
        ])

        # 삼각형 분할 (대각선으로 자른 격자)
        tris = VGroup()
        for i in range(4):
            for j in range(4):
                bl = ax.c2p(i / 4, j / 4)
                br = ax.c2p((i + 1) / 4, j / 4)
                tl = ax.c2p(i / 4, (j + 1) / 4)
                tr = ax.c2p((i + 1) / 4, (j + 1) / 4)
                t1 = Polygon(bl, br, tr, color=TEAL, stroke_width=1, fill_opacity=0.05)
                t2 = Polygon(bl, tl, tr, color=TEAL, stroke_width=1, fill_opacity=0.05)
                tris.add(t1, t2)

        self.play(Create(ax), FadeIn(dots, lag_ratio=0.02))
        self.play(Create(tris, lag_ratio=0.01))
        self.wait(1)

        e3 = self.ktext(
            "각 꼭짓점에서 목적함수 f(x)를 평가한다.", 28
        ).to_edge(DOWN, buff=1.0)
        e4 = self.ktext(
            "이렇게 하면 함수값의 '지형도'를 구조적으로 얻을 수 있다.", 28
        ).next_to(e3, DOWN, buff=0.12)
        e5 = self.ktext(
            "무작위 샘플링과 달리, 빈 공간 없이 전체를 커버한다.", 28, GOLD
        ).next_to(e4, DOWN, buff=0.12)

        self.play(Write(e3))
        self.wait(1.2)
        self.play(Write(e4))
        self.wait(1.2)
        self.play(Write(e5))
        self.wait(2)
        self.clear_all()

    # ──────────────────────────────────────────
    # Scene 4: Sublevel Set 직관
    # ──────────────────────────────────────────
    def scene_4_sublevel_set(self):
        title = self.ktitle("Sublevel Set: 골짜기를 찾는 핵심 도구")
        self.play(FadeIn(title, shift=UP))

        e1 = self.ktext(
            "임계값 c를 정하고, f(x) ≤ c인 영역만 남겨보자.", 28
        ).next_to(title, DOWN, buff=0.4)
        self.play(Write(e1))
        self.wait(1.5)

        # 함수 그래프
        ax = Axes(
            x_range=[0, 10, 2], y_range=[-1, 5, 1],
            x_length=9, y_length=3.5,
            axis_config={"include_numbers": False, "color": GREY_B},
            tips=False,
        ).shift(DOWN * 0.3)

        func = lambda x: 0.08 * (x - 2) ** 2 * (x - 7) ** 2 / 3 + 0.3 * np.sin(x * 2) + 0.5
        graph = ax.plot(func, x_range=[0.5, 9.5], color=YELLOW, stroke_width=2.5)

        self.play(Create(ax), Create(graph))

        # 임계선 c
        c_val = 2.0
        c_line = ax.plot(lambda x: c_val, x_range=[0.5, 9.5], color=RED_A, stroke_width=1.5)
        c_label = self.ktext("임계값 c", 22, RED_A).next_to(ax.c2p(9.5, c_val), RIGHT, buff=0.1)
        self.play(Create(c_line), FadeIn(c_label))
        self.wait(0.8)

        # 음영 처리 (sublevel 영역 2개)
        area1 = ax.get_area(graph, x_range=[1.2, 3.5], bounded_graph=ax.plot(lambda x: c_val, x_range=[1.2, 3.5]),
                            color=GREEN, opacity=0.3)
        area2 = ax.get_area(graph, x_range=[5.5, 8.5], bounded_graph=ax.plot(lambda x: c_val, x_range=[5.5, 8.5]),
                            color=GREEN, opacity=0.3)

        self.play(FadeIn(area1), FadeIn(area2))

        # 라벨
        v1 = self.ktext("valley A", 22, GREEN_A).move_to(ax.c2p(2.3, 1.0))
        v2 = self.ktext("valley B", 22, GREEN_A).move_to(ax.c2p(7.0, 1.0))
        self.play(FadeIn(v1), FadeIn(v2))
        self.wait(1)

        e2 = self.ktext(
            "이 '초수준 집합'은 서로 분리된 연결 성분으로 나뉜다.", 28
        ).to_edge(DOWN, buff=0.95)
        e3 = self.ktext(
            "각 연결 성분 안에 지역 최소가 정확히 하나 존재한다.", 28
        ).next_to(e2, DOWN, buff=0.12)
        e4 = self.ktext(
            "따라서 연결 성분의 개수 = 발견해야 할 골짜기의 수.", 28, GOLD
        ).next_to(e3, DOWN, buff=0.12)

        self.play(Write(e2))
        self.wait(1.5)
        self.play(Write(e3))
        self.wait(1.5)
        self.play(Write(e4))
        self.wait(2.5)
        self.clear_all()

    # ──────────────────────────────────────────
    # Scene 5: 호몰로지와 H₀
    # ──────────────────────────────────────────
    def scene_5_homology(self):
        title = self.ktitle("호몰로지: 연결 성분의 수를 세는 수학적 도구")
        self.play(FadeIn(title, shift=UP))

        e1 = self.ktext(
            "0차 호몰로지 그룹 H₀의 rank는", 28
        ).next_to(title, DOWN, buff=0.4)
        e2 = self.ktext(
            "공간의 연결 성분(connected component) 개수와 같다.", 28
        ).next_to(e1, DOWN, buff=0.12)
        self.play(Write(e1), Write(e2))
        self.wait(2)

        # 시각화: 3개 연결 성분
        comp1 = VGroup(
            Dot(LEFT * 3.5 + DOWN * 0.5, radius=0.06, color=YELLOW),
            Dot(LEFT * 3.0 + DOWN * 1.0, radius=0.06, color=YELLOW),
            Dot(LEFT * 4.0 + DOWN * 1.2, radius=0.06, color=YELLOW),
            Line(LEFT * 3.5 + DOWN * 0.5, LEFT * 3.0 + DOWN * 1.0, color=TEAL, stroke_width=2),
            Line(LEFT * 3.0 + DOWN * 1.0, LEFT * 4.0 + DOWN * 1.2, color=TEAL, stroke_width=2),
            Line(LEFT * 3.5 + DOWN * 0.5, LEFT * 4.0 + DOWN * 1.2, color=TEAL, stroke_width=2),
        )
        comp2 = VGroup(
            Dot(LEFT * 0.5 + DOWN * 0.7, radius=0.06, color=YELLOW),
            Dot(LEFT * 0.0 + DOWN * 1.3, radius=0.06, color=YELLOW),
            Dot(RIGHT * 0.5 + DOWN * 0.5, radius=0.06, color=YELLOW),
            Dot(RIGHT * 0.3 + DOWN * 1.4, radius=0.06, color=YELLOW),
            Line(LEFT * 0.5 + DOWN * 0.7, LEFT * 0.0 + DOWN * 1.3, color=TEAL, stroke_width=2),
            Line(LEFT * 0.5 + DOWN * 0.7, RIGHT * 0.5 + DOWN * 0.5, color=TEAL, stroke_width=2),
            Line(RIGHT * 0.5 + DOWN * 0.5, RIGHT * 0.3 + DOWN * 1.4, color=TEAL, stroke_width=2),
            Line(LEFT * 0.0 + DOWN * 1.3, RIGHT * 0.3 + DOWN * 1.4, color=TEAL, stroke_width=2),
        )
        comp3 = VGroup(
            Dot(RIGHT * 3.0 + DOWN * 0.8, radius=0.06, color=YELLOW),
            Dot(RIGHT * 3.8 + DOWN * 1.1, radius=0.06, color=YELLOW),
            Line(RIGHT * 3.0 + DOWN * 0.8, RIGHT * 3.8 + DOWN * 1.1, color=TEAL, stroke_width=2),
        )

        bg1 = SurroundingRectangle(comp1, color=GREEN, buff=0.2, corner_radius=0.1)
        bg2 = SurroundingRectangle(comp2, color=GREEN, buff=0.2, corner_radius=0.1)
        bg3 = SurroundingRectangle(comp3, color=GREEN, buff=0.2, corner_radius=0.1)

        self.play(
            FadeIn(comp1), FadeIn(comp2), FadeIn(comp3),
            Create(bg1), Create(bg2), Create(bg3),
        )

        rank_text = self.ktext("rank(H₀) = 3 → 연결 성분 3개", 30, GOLD).shift(DOWN * 2.3)
        self.play(Write(rank_text))
        self.wait(1.5)

        e3 = self.ktext(
            "SHGO는 심플렉스 복합체의 sublevel set에서", 28
        ).to_edge(DOWN, buff=0.7)
        e4 = self.ktext(
            "H₀ rank를 근사 계산하여 골짜기 개수를 추정한다.", 28
        ).next_to(e3, DOWN, buff=0.12)
        self.play(Write(e3), Write(e4))
        self.wait(1.5)

        e5 = self.ktext(
            "반복 간 rank 변화(Δhgr)가 0이면 → 새 골짜기 없음 → 종료 가능.", 28, GOLD
        ).next_to(e4, DOWN, buff=0.12)
        self.play(Write(e5))
        self.wait(2.5)
        self.clear_all()

    # ──────────────────────────────────────────
    # Scene 6: 알고리즘 전체 루프
    # ──────────────────────────────────────────
    def scene_6_algorithm_loop(self):
        title = self.ktitle("SHGO 알고리즘 전체 흐름")
        self.play(FadeIn(title, shift=UP))

        steps = [
            ("① 초기 샘플링", "탐색 공간의 경계와 내부에 점을 배치한다."),
            ("② 심플렉스 복합체 구성", "점들을 연결하여 공간을 삼각형으로 분할한다."),
            ("③ 함수값 평가", "각 꼭짓점에서 f(x)를 계산한다."),
            ("④ Sublevel set 분석", "임계값 이하 영역의 연결 성분 수를 센다 (≈ H₀ rank)."),
            ("⑤ 유망 영역 선정", "각 연결 성분에서 가장 낮은 꼭짓점을 후보로 선택한다."),
            ("⑥ 지역 최적화", "후보 점에서 지역 탐색(예: SLSQP)을 실행한다."),
            ("⑦ 종료 판정", "Δhgr = 0이면 새 골짜기 없음 → 최적해 반환."),
        ]

        prev = title
        step_texts = []
        for i, (step, desc) in enumerate(steps):
            s = self.ktext(step, 28, BLUE_C)
            d = self.ktext(desc, 26, GREY_A)
            if i == 0:
                s.next_to(title, DOWN, buff=0.45)
            else:
                s.next_to(step_texts[-1][1], DOWN, buff=0.22)
            d.next_to(s, DOWN, buff=0.08)
            step_texts.append((s, d))
            self.play(FadeIn(s, shift=RIGHT * 0.3), FadeIn(d, shift=RIGHT * 0.3), run_time=0.5)
            self.wait(0.8)

        self.wait(2)
        self.clear_all()

    # ──────────────────────────────────────────
    # Scene 7: 왜 수렴하는가
    # ──────────────────────────────────────────
    def scene_7_convergence(self):
        title = self.ktitle("왜 전역 최적해에 수렴하는가?")
        self.play(FadeIn(title, shift=UP))

        points = [
            ("심플리셜 분할은 빈틈없이 공간을 커버한다.",
             "→ 반복할수록 분할이 세밀해져, 모든 골짜기가 결국 발견된다."),
            ("H₀ rank는 골짜기 수의 상한을 제공한다.",
             "→ 새 분지가 나타나지 않으면, 더 탐색할 영역이 없다는 신호이다."),
            ("각 골짜기에 지역 최적화를 적용하므로,",
             "→ 발견된 모든 지역 최소 중 가장 작은 값이 전역 최소이다."),
            ("Lipschitz 연속 함수에 대해 유한 시간 내 수렴이 보장된다.",
             "(비매끄러운 함수에서도 기본 simplicial 샘플링 시 경험적으로 수렴.)"),
        ]

        prev = title
        for i, (line1, line2) in enumerate(points):
            l1 = self.ktext(line1, 28)
            l2 = self.ktext(line2, 26, GREY_A)
            if i == 0:
                l1.next_to(title, DOWN, buff=0.45)
            else:
                l1.next_to(prev, DOWN, buff=0.28)
            l2.next_to(l1, DOWN, buff=0.08)
            prev = l2
            self.play(FadeIn(l1, shift=RIGHT * 0.3), run_time=0.4)
            self.play(FadeIn(l2, shift=RIGHT * 0.3), run_time=0.4)
            self.wait(1.2)

        self.wait(2)
        self.clear_all()

    # ──────────────────────────────────────────
    # Scene 8: 요약
    # ──────────────────────────────────────────
    def scene_8_summary(self):
        title = self.ktext("SHGO 요약", 42, GOLD)
        title.to_edge(UP, buff=0.6)
        self.play(FadeIn(title, shift=UP))

        lines = [
            "1) 심플렉스 복합체로 탐색 공간을 구조적으로 분할한다.",
            "2) Sublevel set의 연결 성분(H₀ rank)으로 골짜기 수를 추정한다.",
            "3) 각 골짜기에서 지역 최적화를 실행한다.",
            "4) Δhgr = 0이면 새 골짜기가 없으므로 탐색을 종료한다.",
        ]

        prev = title
        vg = VGroup()
        for i, line in enumerate(lines):
            t = self.ktext(line, 28)
            t.next_to(prev, DOWN, buff=0.35)
            prev = t
            vg.add(t)
            self.play(FadeIn(t, shift=UP * 0.2), run_time=0.5)
            self.wait(1)

        core = self.ktext(
            "핵심: 위상 수학(호몰로지)이 '아직 찾지 못한 골짜기가 있는가?'라는\n"
            "질문에 답을 주고, 이것이 전역 탐색의 효율과 완전성을 동시에 보장한다.",
            26, BLUE_B,
        )
        core.next_to(prev, DOWN, buff=0.5)
        self.play(FadeIn(core, shift=UP))
        self.wait(3)
        self.clear_all()
