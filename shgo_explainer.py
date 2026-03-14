from manim import *


class SHGOExplainerKorean(Scene):
    def ktext(self, s, size=34, color=WHITE):
        return Text(s, font="NanumGothic", font_size=size, color=color)

    def construct(self):
        self.camera.background_color = "#0D1220"

        # Scene 1: Overview
        title = self.ktext("SHGO: Simplicial Homology Global Optimization", 38, BLUE_B)
        sub = self.ktext("전역 최적화를 위한 위상 기반 알고리즘", 30, GREY_B)
        sub.next_to(title, DOWN)
        self.play(FadeIn(title, shift=UP), FadeIn(sub, shift=UP))
        self.wait(1.2)

        p1 = self.ktext("핵심 아이디어: 탐색 공간을 단순 표본이 아니라", 30)
        p2 = self.ktext("심플렉스(단체) 구조로 보고, 위상 정보를 이용한다.", 30)
        p1.to_edge(DOWN).shift(UP * 1.0)
        p2.next_to(p1, DOWN, buff=0.2)
        self.play(Write(p1), Write(p2))
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # Scene 2: Sampling + simplices
        t2 = self.ktext("1) 샘플링으로 심플렉스 복합체 구성", 36, BLUE_C)
        t2.to_edge(UP)
        self.play(FadeIn(t2, shift=UP))

        ax = Axes(
            x_range=[0, 1, 0.2],
            y_range=[0, 1, 0.2],
            x_length=6,
            y_length=4,
            axis_config={"include_numbers": False, "color": GREY_B},
        )
        ax.shift(DOWN * 0.4)

        pts = [
            [0.1, 0.2, 0], [0.3, 0.75, 0], [0.55, 0.4, 0],
            [0.8, 0.7, 0], [0.72, 0.2, 0], [0.42, 0.15, 0]
        ]
        dots = VGroup(*[Dot(ax.c2p(p[0], p[1]), radius=0.05, color=YELLOW) for p in pts])

        tri1 = Polygon(ax.c2p(0.1, 0.2), ax.c2p(0.3, 0.75), ax.c2p(0.55, 0.4), color=TEAL, stroke_width=2)
        tri2 = Polygon(ax.c2p(0.55, 0.4), ax.c2p(0.8, 0.7), ax.c2p(0.72, 0.2), color=TEAL, stroke_width=2)
        tri3 = Polygon(ax.c2p(0.1, 0.2), ax.c2p(0.55, 0.4), ax.c2p(0.42, 0.15), color=TEAL, stroke_width=2)

        self.play(Create(ax), FadeIn(dots, lag_ratio=0.1))
        self.play(Create(tri1), Create(tri2), Create(tri3))

        s2a = self.ktext("점들을 연결해 공간의 형태를 근사한다.", 30)
        s2b = self.ktext("이 구조가 이후 전역 탐색의 지도 역할을 한다.", 30)
        s2a.to_edge(DOWN).shift(UP * 1.0)
        s2b.next_to(s2a, DOWN, buff=0.2)
        self.play(Write(s2a), Write(s2b))
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # Scene 3: Homology intuition
        t3 = self.ktext("2) 호몰로지 직관: 분리된 유망 영역 개수 추정", 34, BLUE_C)
        t3.to_edge(UP)
        self.play(FadeIn(t3, shift=UP))

        l1 = self.ktext("함수 지형의 '서로 다른 분지'를 위상적으로 구분한다.", 30)
        l2 = self.ktext("분지 수(근사 hgr 변화)는 탐색 진행/종료 판단에 쓰인다.", 30)
        l1.shift(UP * 0.5)
        l2.next_to(l1, DOWN, buff=0.35)

        c1 = Circle(radius=0.9, color=GREEN).shift(LEFT * 2.2 + DOWN * 1.1)
        c2 = Circle(radius=0.8, color=GREEN).shift(RIGHT * 0.1 + DOWN * 0.9)
        c3 = Circle(radius=0.75, color=GREEN).shift(RIGHT * 2.4 + DOWN * 1.2)
        label = self.ktext("유망 분지", 26, GREEN_A).next_to(c2, UP)

        self.play(Write(l1), Write(l2))
        self.play(Create(c1), Create(c2), Create(c3), FadeIn(label))
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # Scene 4: Local minimize on candidates
        t4 = self.ktext("3) 각 유망 영역에서 지역 최적화 실행", 36, BLUE_C)
        t4.to_edge(UP)
        self.play(FadeIn(t4, shift=UP))

        curve_ax = Axes(
            x_range=[0, 10, 1], y_range=[0, 9, 1],
            x_length=8, y_length=3.8,
            axis_config={"include_numbers": False, "color": GREY_B},
        ).shift(DOWN * 0.3)

        graph = curve_ax.plot(lambda x: 0.18*(x-1.6)**2*(x-5.2)**2/4 + 1.1, x_range=[0, 10], color=YELLOW)
        cand1 = Dot(curve_ax.c2p(1.6, 1.1), color=RED)
        cand2 = Dot(curve_ax.c2p(5.2, 1.1), color=RED)
        cand3 = Dot(curve_ax.c2p(8.3, 3.0), color=RED)
        tags = VGroup(
            self.ktext("후보 A", 22, RED).next_to(cand1, UP),
            self.ktext("후보 B", 22, RED).next_to(cand2, UP),
            self.ktext("후보 C", 22, RED).next_to(cand3, UP),
        )

        self.play(Create(curve_ax), Create(graph))
        self.play(FadeIn(VGroup(cand1, cand2, cand3), lag_ratio=0.2), FadeIn(tags))

        l4a = self.ktext("전역 탐색으로 고른 후보에만 지역 최적화를 집중한다.", 30)
        l4b = self.ktext("무작위 멀티스타트보다 평가 효율이 높다.", 30)
        l4a.to_edge(DOWN).shift(UP * 1.0)
        l4b.next_to(l4a, DOWN, buff=0.2)
        self.play(Write(l4a), Write(l4b))
        self.wait(2.2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # Scene 5: Why it works
        t5 = self.ktext("왜 전역적으로 잘 동작하는가?", 38, BLUE_B)
        self.play(FadeIn(t5, shift=UP))

        b1 = self.ktext("• 심플리셜 샘플링: 공간 커버를 구조적으로 확장", 30)
        b2 = self.ktext("• 위상 신호(hgr): 새로운 분지 발견 여부를 추적", 30)
        b3 = self.ktext("• 지역 최적화 결합: 후보마다 정밀 수렴", 30)
        b4 = self.ktext("• 기본 simplicial 샘플링은 조건부 이론 보장(특히 매끄러운 경우)을 제공", 30, GOLD)
        bullets = VGroup(b1, b2, b3, b4).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        bullets.next_to(t5, DOWN, buff=0.6)

        self.play(LaggedStart(*[FadeIn(b, shift=RIGHT*0.3) for b in bullets], lag_ratio=0.15))
        self.wait(2.8)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # Scene 6: Summary
        end_title = self.ktext("SHGO 요약", 42, GOLD)
        end1 = self.ktext("1) 샘플링으로 심플렉스 복합체를 만든다", 30)
        end2 = self.ktext("2) 호몰로지 정보를 이용해 유망 분지를 찾는다", 30)
        end3 = self.ktext("3) 분지별 지역 최적화로 전역 최소를 갱신한다", 30)
        end4 = self.ktext("핵심: 위상 + 지역해석의 결합으로 전역 탐색 효율을 높인다", 30, BLUE_B)

        summary = VGroup(end_title, end1, end2, end3, end4).arrange(DOWN, buff=0.35)
        self.play(FadeIn(summary, shift=UP))
        self.wait(3)
        self.play(FadeOut(summary))
