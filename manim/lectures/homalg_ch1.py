from manim import *

# No LaTeX available — use Text only with NanumGothic for Korean, default for math symbols
FONT = "NanumGothic"

def mt(text, **kwargs):
    """Math-style text using monospace look"""
    defaults = {"font_size": 32, "color": WHITE}
    defaults.update(kwargs)
    return Text(text, **defaults)

def kt(text, **kwargs):
    """Korean text with NanumGothic"""
    defaults = {"font": FONT, "font_size": 28, "color": WHITE}
    defaults.update(kwargs)
    return Text(text, **defaults)

class HomologicalAlgebraCh1(Scene):
    def construct(self):
        self.camera.background_color = BLACK

        # ============================================================
        # PART 1: Title & Introduction
        # ============================================================
        title = kt("호몰로지 대수의 방법", font_size=48, color=YELLOW)
        subtitle_en = Text("Methods of Homological Algebra", font_size=28, color=WHITE).next_to(title, DOWN, buff=0.3)
        chapter = kt("Chapter I: 복체와 코호몰로지", font_size=32, color=BLUE).next_to(subtitle_en, DOWN, buff=0.5)
        authors = Text("Gelfand & Manin", font_size=24, color=GREY).next_to(chapter, DOWN, buff=0.3)

        self.play(Write(title), run_time=2)
        self.play(FadeIn(subtitle_en), run_time=1)
        self.play(FadeIn(chapter), FadeIn(authors), run_time=1)
        self.wait(2)
        self.play(FadeOut(title, subtitle_en, chapter, authors))

        # Holes in spaces
        hole_title = kt("구멍을 측정하는 도구", font_size=36, color=YELLOW).to_edge(UP)
        self.play(Write(hole_title))

        # S^1
        circle = Circle(radius=0.8, color=BLUE).shift(LEFT * 4)
        s1_label = mt("S¹", font_size=32).next_to(circle, DOWN)
        s1_hole = kt("1차원 구멍 1개", font_size=20, color=GREEN).next_to(s1_label, DOWN, buff=0.2)

        # S^2
        sphere = Circle(radius=0.8, color=RED)
        sphere_shade = Ellipse(width=1.6, height=0.5, color=RED, stroke_opacity=0.5).move_to(sphere)
        s2_label = mt("S²", font_size=32).next_to(sphere, DOWN)
        s2_hole = kt("2차원 구멍 1개", font_size=20, color=GREEN).next_to(s2_label, DOWN, buff=0.2)

        # T^2
        torus_outer = Ellipse(width=2.0, height=1.2, color=PURPLE).shift(RIGHT * 4)
        torus_inner = Ellipse(width=0.6, height=0.4, color=PURPLE).move_to(torus_outer)
        t2_label = mt("T²", font_size=32).next_to(torus_outer, DOWN)
        t2_hole = kt("1차원 구멍 2개", font_size=20, color=GREEN).next_to(t2_label, DOWN, buff=0.2)

        self.play(Create(circle), Write(s1_label), run_time=1)
        self.play(FadeIn(s1_hole))
        self.play(Create(sphere), Create(sphere_shade), Write(s2_label), run_time=1)
        self.play(FadeIn(s2_hole))
        self.play(Create(torus_outer), Create(torus_inner), Write(t2_label), run_time=1)
        self.play(FadeIn(t2_hole))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # ============================================================
        # PART 2: Chain Complexes & d²=0
        # ============================================================
        p2_title = kt("사슬 복체 (Chain Complex)", font_size=40, color=YELLOW)
        self.play(Write(p2_title))
        self.wait(1)
        self.play(p2_title.animate.to_edge(UP).scale(0.7))

        # Chain complex diagram using boxes and arrows
        nodes = []
        labels = ["···", "Cₙ₊₁", "Cₙ", "Cₙ₋₁", "···"]
        x_positions = [-5, -2.5, 0.5, 3.5, 6]
        for i, (label, x) in enumerate(zip(labels, x_positions)):
            if label == "···":
                node = mt(label, font_size=36).move_to(RIGHT * x)
            else:
                box = RoundedRectangle(width=1.5, height=0.8, corner_radius=0.1, color=BLUE).move_to(RIGHT * x)
                txt = mt(label, font_size=28, color=BLUE).move_to(box)
                node = VGroup(box, txt)
            nodes.append(node)

        arrows = []
        arrow_labels = ["", "dₙ₊₁", "dₙ", ""]
        for i in range(len(nodes) - 1):
            start = nodes[i].get_right()
            end = nodes[i + 1].get_left()
            arr = Arrow(start, end, buff=0.1, color=WHITE, stroke_width=2)
            arrows.append(arr)

        for node in nodes:
            self.play(FadeIn(node), run_time=0.4)
        for i, arr in enumerate(arrows):
            self.play(Create(arr), run_time=0.3)
            if i == 1:
                lbl = mt("dₙ₊₁", font_size=24, color=YELLOW).next_to(arr, UP, buff=0.1)
                self.play(Write(lbl), run_time=0.3)
            elif i == 2:
                lbl = mt("dₙ", font_size=24, color=YELLOW).next_to(arr, UP, buff=0.1)
                self.play(Write(lbl), run_time=0.3)
        self.wait(1)

        # d² = 0
        d_sq = mt("dₙ ∘ dₙ₊₁ = 0", font_size=40, color=RED).shift(DOWN * 1.5)
        d_sq_box = SurroundingRectangle(d_sq, color=RED, buff=0.2)
        self.play(Write(d_sq), Create(d_sq_box), run_time=1.5)
        self.wait(1)

        slogan = kt("\"경계의 경계는 없다\"", font_size=28, color=GREEN).shift(DOWN * 2.8)
        self.play(FadeIn(slogan))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # Example
        ex_title = kt("예시", font_size=32, color=GREEN).to_edge(UP)
        self.play(Write(ex_title))

        ex_nodes_labels = ["0", "ℤ", "ℤ", "ℤ/2ℤ", "0"]
        ex_x = [-5, -2.5, 0.5, 3.5, 6]
        ex_nodes = []
        for label, x in zip(ex_nodes_labels, ex_x):
            node = mt(label, font_size=32, color=BLUE).move_to(RIGHT * x)
            ex_nodes.append(node)

        ex_arrows = []
        for i in range(len(ex_nodes) - 1):
            arr = Arrow(ex_nodes[i].get_right(), ex_nodes[i + 1].get_left(), buff=0.15, stroke_width=2)
            ex_arrows.append(arr)

        times2 = mt("×2", font_size=22, color=YELLOW).next_to(ex_arrows[1], UP, buff=0.1)

        for n in ex_nodes:
            self.play(FadeIn(n), run_time=0.3)
        for a in ex_arrows:
            self.play(Create(a), run_time=0.3)
        self.play(Write(times2))

        check = mt("d² = 0  ✓", font_size=36, color=GREEN).shift(DOWN * 1.5)
        self.play(Write(check))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # ============================================================
        # PART 3: Cohomology Hⁿ = Ker/Im
        # ============================================================
        p3_title = kt("코호몰로지 (Cohomology)", font_size=40, color=YELLOW)
        self.play(Write(p3_title))
        self.wait(1)
        self.play(p3_title.animate.to_edge(UP).scale(0.7))

        coh_formula = mt("Hⁿ(C•) = Ker(dⁿ) / Im(dⁿ⁻¹)", font_size=36, color=WHITE).shift(UP * 2)
        self.play(Write(coh_formula), run_time=2)
        self.wait(1)

        # Nested circles
        big_c = Circle(radius=2.2, color=WHITE, stroke_width=2).shift(DOWN * 0.8)
        mid_c = Circle(radius=1.5, color=BLUE, stroke_width=2).shift(DOWN * 0.8)
        small_c = Circle(radius=0.8, color=GREEN, stroke_width=2).shift(DOWN * 0.8)

        big_l = mt("Cⁿ", font_size=24, color=WHITE).next_to(big_c, UR, buff=0.1)
        mid_l = mt("Ker(dⁿ)", font_size=20, color=BLUE).next_to(mid_c, LEFT, buff=0.3)
        small_l = mt("Im(dⁿ⁻¹)", font_size=18, color=GREEN).move_to(small_c)

        self.play(Create(big_c), Write(big_l), run_time=1)
        self.play(Create(mid_c), Write(mid_l), run_time=1)
        self.play(Create(small_c), Write(small_l), run_time=1)
        self.wait(1)

        # Highlight gap = H^n
        gap = Annulus(inner_radius=0.8, outer_radius=1.5, color=YELLOW, fill_opacity=0.3, stroke_width=0).shift(DOWN * 0.8)
        hn_lbl = mt("Hⁿ", font_size=36, color=YELLOW).shift(DOWN * 0.8 + RIGHT * 2.5)

        self.play(FadeIn(gap), run_time=1)
        self.play(Write(hn_lbl))
        self.wait(1)

        interp = kt("\"닫혀 있지만 사소하지 않은 것들\"", font_size=22, color=YELLOW).shift(DOWN * 3.2)
        self.play(FadeIn(interp))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # Computation example
        comp_title = kt("계산 예시", font_size=32, color=GREEN).to_edge(UP)
        self.play(Write(comp_title))

        ex_complex = mt("0 → ℤ →(×3) ℤ → 0", font_size=36).shift(UP * 1.5)
        self.play(Write(ex_complex), run_time=1.5)

        h1_calc = mt("H₁ = Ker(d₁)/Im(d₂) = 0", font_size=28).shift(UP * 0.3)
        h0_calc = mt("H₀ = ℤ / 3ℤ = ℤ/3ℤ", font_size=28, color=YELLOW).shift(DOWN * 0.7)

        self.play(Write(h1_calc), run_time=1.5)
        self.play(Write(h0_calc), run_time=1.5)
        h0_box = SurroundingRectangle(h0_calc, color=YELLOW, buff=0.15)
        self.play(Create(h0_box))

        meaning = kt("\"3으로 나누는 것에 대한 장애물\"", font_size=22, color=GREEN).shift(DOWN * 2)
        self.play(FadeIn(meaning))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # ============================================================
        # PART 4: Exact Sequences
        # ============================================================
        p4_title = kt("완전열 (Exact Sequences)", font_size=40, color=YELLOW)
        self.play(Write(p4_title))
        self.wait(1)
        self.play(p4_title.animate.to_edge(UP).scale(0.7))

        ses_label = kt("짧은 완전열 (Short Exact Sequence)", font_size=26, color=BLUE).shift(UP * 2)
        self.play(Write(ses_label))

        # Short exact sequence with boxes
        ses_items = ["0", "A", "B", "C", "0"]
        ses_x = [-5, -2.8, -0.3, 2.2, 4.5]
        ses_nodes = []
        for label, x in zip(ses_items, ses_x):
            if label in ("A", "B", "C"):
                box = RoundedRectangle(width=1.2, height=0.7, corner_radius=0.1, color=BLUE).move_to(RIGHT * x + UP * 0.5)
                txt = mt(label, font_size=30, color=BLUE).move_to(box)
                node = VGroup(box, txt)
            else:
                node = mt(label, font_size=30).move_to(RIGHT * x + UP * 0.5)
            ses_nodes.append(node)

        ses_arrows = []
        for i in range(len(ses_nodes) - 1):
            arr = Arrow(ses_nodes[i].get_right(), ses_nodes[i + 1].get_left(), buff=0.1, stroke_width=2)
            ses_arrows.append(arr)

        i_lbl = mt("i", font_size=22, color=YELLOW).next_to(ses_arrows[1], UP, buff=0.05)
        p_lbl = mt("p", font_size=22, color=YELLOW).next_to(ses_arrows[2], UP, buff=0.05)

        for j, node in enumerate(ses_nodes):
            self.play(FadeIn(node), run_time=0.4)
            if j < len(ses_arrows):
                self.play(Create(ses_arrows[j]), run_time=0.3)
        self.play(Write(i_lbl), Write(p_lbl))
        self.wait(1)

        # Properties
        prop1 = kt("i : 단사 (injective)", font_size=22, color=GREEN).shift(DOWN * 0.5 + LEFT * 2)
        prop2 = kt("p : 전사 (surjective)", font_size=22, color=GREEN).shift(DOWN * 1.2 + LEFT * 2)
        prop3 = mt("Ker(p) = Im(i)", font_size=28, color=RED).shift(DOWN * 2.2)
        prop3_box = SurroundingRectangle(prop3, color=RED, buff=0.15)

        self.play(Write(prop1), run_time=0.8)
        self.play(Write(prop2), run_time=0.8)
        self.play(Write(prop3), Create(prop3_box), run_time=1)
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # Long exact sequence
        les_title = kt("긴 완전열 (Long Exact Sequence)", font_size=32, color=YELLOW).to_edge(UP)
        self.play(Write(les_title))

        les_premise = mt("0 → A• →(f) B• →(g) C• → 0", font_size=28).shift(UP * 2)
        self.play(Write(les_premise), run_time=1.5)

        implies = mt("⇓", font_size=48, color=YELLOW).shift(UP * 1)
        self.play(Write(implies))

        les_line1 = mt("··· → Hⁿ⁻¹(C•) →(δ)", font_size=24).shift(DOWN * 0 + LEFT * 1.5)
        les_line2 = mt("Hⁿ(A•) →(f*) Hⁿ(B•) →(g*) Hⁿ(C•) →(δ)", font_size=24).shift(DOWN * 1)
        les_line3 = mt("Hⁿ⁺¹(A•) → ···", font_size=24).shift(DOWN * 2 + LEFT * 1.5)

        self.play(Write(les_line1), run_time=1.5)
        self.play(Write(les_line2), run_time=2)
        self.play(Write(les_line3), run_time=1)

        delta_note = kt("δ : 연결 사상 (connecting homomorphism)", font_size=20, color=RED).shift(DOWN * 3)
        self.play(FadeIn(delta_note))
        self.wait(3)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # ============================================================
        # PART 5: Chain Homotopy
        # ============================================================
        p5_title = kt("사슬 호모토피 (Chain Homotopy)", font_size=40, color=YELLOW)
        self.play(Write(p5_title))
        self.wait(1)
        self.play(p5_title.animate.to_edge(UP).scale(0.7))

        # Diagram: A_n and B_n with vertical arrows f, g and diagonal s
        a_n = mt("Aₙ", font_size=28, color=BLUE).shift(LEFT * 2 + UP * 1.5)
        a_np1 = mt("Aₙ₊₁", font_size=28, color=BLUE).shift(LEFT * 5 + UP * 1.5)
        a_nm1 = mt("Aₙ₋₁", font_size=28, color=BLUE).shift(RIGHT * 1 + UP * 1.5)

        b_n = mt("Bₙ", font_size=28, color=RED).shift(LEFT * 2 + DOWN * 1)
        b_np1 = mt("Bₙ₊₁", font_size=28, color=RED).shift(LEFT * 5 + DOWN * 1)
        b_nm1 = mt("Bₙ₋₁", font_size=28, color=RED).shift(RIGHT * 1 + DOWN * 1)

        da1 = Arrow(a_np1.get_right(), a_n.get_left(), buff=0.1, stroke_width=2)
        da2 = Arrow(a_n.get_right(), a_nm1.get_left(), buff=0.1, stroke_width=2)
        db1 = Arrow(b_np1.get_right(), b_n.get_left(), buff=0.1, stroke_width=2)
        db2 = Arrow(b_n.get_right(), b_nm1.get_left(), buff=0.1, stroke_width=2)

        f_arr = Arrow(a_n.get_bottom(), b_n.get_top(), buff=0.1, color=GREEN, stroke_width=2).shift(LEFT * 0.15)
        g_arr = Arrow(a_n.get_bottom(), b_n.get_top(), buff=0.1, color=PURPLE, stroke_width=2).shift(RIGHT * 0.15)
        f_lbl = mt("f", font_size=20, color=GREEN).next_to(f_arr, LEFT, buff=0.1)
        g_lbl = mt("g", font_size=20, color=PURPLE).next_to(g_arr, RIGHT, buff=0.1)

        s_arr = Arrow(a_n.get_bottom() + LEFT * 0.3, b_np1.get_top() + RIGHT * 0.3, buff=0.1, color=YELLOW, stroke_width=2)
        s_lbl = mt("sₙ", font_size=20, color=YELLOW).next_to(s_arr, UL, buff=0.05)

        self.play(
            FadeIn(a_np1), FadeIn(a_n), FadeIn(a_nm1),
            FadeIn(b_np1), FadeIn(b_n), FadeIn(b_nm1),
            run_time=1
        )
        self.play(Create(da1), Create(da2), Create(db1), Create(db2), run_time=1)
        self.play(Create(f_arr), Write(f_lbl), Create(g_arr), Write(g_lbl), run_time=1)
        self.play(Create(s_arr), Write(s_lbl), run_time=1)
        self.wait(1)

        hom_formula = mt("f - g = d∘s + s∘d", font_size=32, color=YELLOW).shift(DOWN * 2.5)
        hom_box = SurroundingRectangle(hom_formula, color=YELLOW, buff=0.15)
        self.play(Write(hom_formula), Create(hom_box), run_time=1.5)

        result = kt("호모토피한 사상 → 같은 코호몰로지 사상", font_size=22, color=GREEN).shift(DOWN * 3.5)
        self.play(FadeIn(result))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # Quasi-isomorphism
        qi_title = kt("유사동형 (Quasi-isomorphism)", font_size=36, color=YELLOW).to_edge(UP)
        self.play(Write(qi_title))

        qi_def = mt("f : A• → B•  가 유사동형", font_size=28).shift(UP * 1.5)
        qi_cond = mt("⟺  f* : Hₙ(A•) → Hₙ(B•) 이 모든 n에서 동형", font_size=24, color=BLUE).shift(UP * 0.5)
        self.play(Write(qi_def), run_time=1)
        self.play(Write(qi_cond), run_time=1.5)

        qi_note1 = kt("호모토피 동치 ⟹ 유사동형", font_size=24, color=GREEN).shift(DOWN * 0.5)
        qi_note2 = kt("역은 일반적으로 성립하지 않음!", font_size=24, color=RED).shift(DOWN * 1.3)
        self.play(Write(qi_note1), run_time=1)
        self.play(Write(qi_note2), run_time=1)

        qi_philosophy = kt("\"복체를 유사동형 위에서 동일시하라\"", font_size=22, color=YELLOW).shift(DOWN * 2.5)
        qi_phil_sub = kt("— 도래 범주의 핵심 철학", font_size=20, color=GREY).next_to(qi_philosophy, DOWN, buff=0.2)
        self.play(FadeIn(qi_philosophy), FadeIn(qi_phil_sub))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # ============================================================
        # PART 6: Mapping Cone
        # ============================================================
        p6_title = kt("사상의 원뿔 (Mapping Cone)", font_size=40, color=YELLOW)
        self.play(Write(p6_title))
        self.wait(1)
        self.play(p6_title.animate.to_edge(UP).scale(0.7))

        f_def = mt("f : A• → B•", font_size=32).shift(UP * 2)
        self.play(Write(f_def))

        cone_def = mt("Cone(f)ₙ = Aₙ₋₁ ⊕ Bₙ", font_size=32, color=BLUE).shift(UP * 1)
        self.play(Write(cone_def), run_time=1.5)

        diff_def = mt("d(a, b) = (−dₐ(a), f(a) + d_B(b))", font_size=28).shift(UP * 0)
        self.play(Write(diff_def), run_time=1.5)
        self.wait(1)

        key_result = mt("f 유사동형 ⟺ Cone(f) 비순환적(acyclic)", font_size=26, color=RED).shift(DOWN * 1.2)
        key_box = SurroundingRectangle(key_result, color=RED, buff=0.15)
        self.play(Write(key_result), Create(key_box), run_time=1.5)
        self.wait(1)

        # Distinguished triangle
        tri_title = kt("완전 삼각형 (Distinguished Triangle)", font_size=24, color=GREEN).shift(DOWN * 2.5)
        tri = mt("A• →(f) B• → Cone(f) → A•[1]", font_size=26, color=YELLOW).shift(DOWN * 3.2)
        self.play(Write(tri_title), Write(tri), run_time=1.5)
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # ============================================================
        # PART 7: Standard Complexes
        # ============================================================
        p7_title = kt("표준 복체들", font_size=40, color=YELLOW)
        self.play(Write(p7_title))
        self.wait(1)
        self.play(p7_title.animate.to_edge(UP).scale(0.7))

        # de Rham complex
        dr_title = kt("드람 복체 (de Rham Complex)", font_size=28, color=BLUE).shift(UP * 2)
        self.play(Write(dr_title))

        dr_complex = mt("Ω⁰(M) →(d) Ω¹(M) →(d) Ω²(M) →(d) ···", font_size=28).shift(UP * 1)
        self.play(Write(dr_complex), run_time=2)

        vc_title = kt("벡터 해석학과의 연결", font_size=22, color=GREEN).shift(UP * 0)
        self.play(Write(vc_title))

        grad_l = mt("Ω⁰ →(grad) Ω¹", font_size=24).shift(DOWN * 0.8 + LEFT * 3.5)
        curl_l = mt("Ω¹ →(curl) Ω²", font_size=24).shift(DOWN * 0.8)
        div_l = mt("Ω² →(div) Ω³", font_size=24).shift(DOWN * 0.8 + RIGHT * 3.5)
        self.play(Write(grad_l), Write(curl_l), Write(div_l), run_time=1.5)

        curl_grad = mt("curl(grad f) = 0", font_size=26, color=RED).shift(DOWN * 2 + LEFT * 2.5)
        div_curl = mt("div(curl F) = 0", font_size=26, color=RED).shift(DOWN * 2 + RIGHT * 2.5)
        self.play(Write(curl_grad), Write(div_curl), run_time=1.5)

        d2_note = mt("← d² = 0 의 귀결!", font_size=24, color=YELLOW).shift(DOWN * 3)
        self.play(Write(d2_note))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # Koszul
        kosz_title = kt("코주르 복체 (Koszul Complex)", font_size=28, color=BLUE).to_edge(UP)
        self.play(Write(kosz_title))

        kosz_def = mt("K(x) :  0 → R →(×x) R → 0", font_size=30).shift(UP * 1)
        self.play(Write(kosz_def), run_time=1.5)

        kosz_h1 = mt("H₁ = Ann_R(x)  (x의 영인자)", font_size=26).shift(DOWN * 0)
        kosz_h0 = mt("H₀ = R/xR", font_size=26, color=YELLOW).shift(DOWN * 0.8)
        self.play(Write(kosz_h1), Write(kosz_h0), run_time=1.5)

        kosz_thm = kt("정칙열이면 → 고차 호몰로지 모두 0", font_size=22, color=GREEN).shift(DOWN * 2)
        self.play(FadeIn(kosz_thm))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # ============================================================
        # PART 8: Summary & Connections
        # ============================================================
        p8_title = kt("핵심 요약", font_size=40, color=YELLOW)
        self.play(Write(p8_title))
        self.wait(1)
        self.play(p8_title.animate.to_edge(UP).scale(0.7))

        summary_items = [
            ("1.", "d² = 0", "경계 개념의 형식화"),
            ("2.", "Hⁿ = Ker/Im", "구조의 측도"),
            ("3.", "완전열", "짧은 → 긴 완전열"),
            ("4.", "f ~ g ⟹ f* = g*", "사슬 호모토피"),
            ("5.", "Cone(f)", "삼각 범주의 기초"),
        ]

        for i, (num, formula, desc) in enumerate(summary_items):
            y = 1.5 - i * 0.8
            num_t = mt(num, font_size=26, color=YELLOW).move_to(LEFT * 5 + UP * y)
            form_t = mt(formula, font_size=26, color=WHITE).next_to(num_t, RIGHT, buff=0.3)
            desc_t = kt(desc, font_size=20, color=GREY).next_to(form_t, RIGHT, buff=0.5)
            row = VGroup(num_t, form_t, desc_t)
            self.play(FadeIn(row), run_time=0.5)

        self.wait(2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)

        # Chapter connections
        conn_title = kt("다음 장으로의 연결", font_size=36, color=YELLOW).to_edge(UP)
        self.play(Write(conn_title))

        ch_data = [
            ("Ch.I", "복체", BLUE),
            ("Ch.II", "범주론", WHITE),
            ("Ch.III", "도래 범주", WHITE),
            ("Ch.IV", "삼각 범주", WHITE),
            ("Ch.V", "호모토피", WHITE),
        ]

        ch_groups = []
        for i, (ch, desc, col) in enumerate(ch_data):
            x = -4.5 + i * 2.3
            ch_t = mt(ch, font_size=24, color=col).move_to(RIGHT * x + UP * 0.5)
            desc_t = kt(desc, font_size=16, color=GREY).next_to(ch_t, DOWN, buff=0.2)
            ch_groups.append(VGroup(ch_t, desc_t))

        for grp in ch_groups:
            self.play(FadeIn(grp), run_time=0.4)

        for i in range(len(ch_groups) - 1):
            arr = Arrow(
                ch_groups[i][0].get_right(),
                ch_groups[i + 1][0].get_left(),
                buff=0.1, color=YELLOW, stroke_width=2
            )
            self.play(Create(arr), run_time=0.3)

        self.wait(2)
        self.play(FadeOut(*self.mobjects))

        # Final
        closing = kt("다음 장: 범주론의 언어", font_size=36, color=YELLOW)
        self.play(Write(closing))
        self.wait(2)
        self.play(FadeOut(closing))
        self.wait(0.5)
