from manim import *
from manim.utils.color import ManimColor
import colorsys

class WallOfLife(Scene):
    def construct(self):

        # ── 0. False comfort ───────────────────────────────────
        comfort = Text("You're doing okay.", font_size=52, color=WHITE)
        self.play(Write(comfort), run_time=1.5)
        self.wait(2)
        self.play(FadeOut(comfort))

        # ── 1. It starts simple ────────────────────────────────
        simple = MathTex(r"1 + 1 = 2", font_size=72, color=GREEN)
        self.play(Write(simple))
        self.wait(1)
        self.play(FadeOut(simple))

        # ── 2. Then a little harder ────────────────────────────
        harder = MathTex(r"x^2 + 2x + 1 = (x+1)^2", font_size=60, color=YELLOW)
        self.play(Write(harder))
        self.wait(1)
        self.play(FadeOut(harder))

        # ── 3. Getting uncomfortable ───────────────────────────
        label3 = Text("Calculus. Fine.", font_size=28, color=GRAY).to_edge(UP)
        calc = MathTex(
            r"\int_0^\infty e^{-x^2}\,dx = \frac{\sqrt{\pi}}{2}",
            font_size=60, color=ORANGE
        )
        self.play(Write(label3), Write(calc))
        self.wait(1.5)
        self.play(FadeOut(label3), FadeOut(calc))

        # ── 4. The wall begins ────────────────────────────────
        label4 = Text("Real Analysis.", font_size=28, color=GRAY).to_edge(UP)
        real = MathTex(
            r"\forall\,\varepsilon>0,\;\exists\,\delta>0 \text{ s.t. } |x-c|<\delta \Rightarrow |f(x)-L|<\varepsilon",
            font_size=38, color=RED
        )
        self.play(Write(label4), Write(real), run_time=2)
        self.wait(2)
        self.play(FadeOut(label4), FadeOut(real))

        # ── 5. It stacks ──────────────────────────────────────
        label5 = Text("Just a few more things to know.", font_size=26, color=GRAY).to_edge(UP)
        self.play(Write(label5))

        eqs = VGroup(
            MathTex(r"\nabla^2\phi = \frac{1}{c^2}\frac{\partial^2\phi}{\partial t^2}", font_size=32),
            MathTex(r"\hat{H}\Psi = E\Psi", font_size=32),
            MathTex(r"dS \geq 0", font_size=32),
            MathTex(r"G_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}", font_size=32),
            MathTex(r"\mathcal{L} = \bar\psi(i\gamma^\mu\partial_\mu - m)\psi - \frac{1}{4}F_{\mu\nu}F^{\mu\nu}", font_size=28),
        ).arrange(DOWN, buff=0.35).shift(DOWN*0.3)

        for eq in eqs:
            self.play(FadeIn(eq, shift=UP*0.2), run_time=0.5)
        self.wait(2)
        self.play(FadeOut(label5), FadeOut(eqs))

        # ── 6. Now the real wall ───────────────────────────────
        wall_text = Text("But you also need to know...", font_size=36, color=WHITE)
        self.play(Write(wall_text))
        self.wait(1)
        self.play(FadeOut(wall_text))

        topics = [
            "Topology", "Measure Theory", "Abstract Algebra",
            "Category Theory", "Number Theory", "Differential Geometry",
            "Functional Analysis", "Algebraic Topology", "Model Theory",
            "Representation Theory", "Homological Algebra", "K-Theory",
            "Ergodic Theory", "Spectral Theory", "Stochastic Calculus",
            "Quantum Field Theory", "String Theory", "M-Theory",
            "Renormalization Group", "TQFT", "Symplectic Geometry",
            "Galois Theory", "Modular Forms", "Riemann Hypothesis...",
        ]

        topic_mobs = VGroup()
        positions = []
        import random
        random.seed(42)
        for i, t in enumerate(topics):
            x = random.uniform(-5.5, 5.5)
            y = random.uniform(-3.2, 3.2)
            size = random.uniform(18, 30)
            color = random.choice([RED, ORANGE, YELLOW, GREEN, BLUE, PURPLE, TEAL, PINK])
            mob = Text(t, font_size=size, color=color).move_to([x, y, 0])
            topic_mobs.add(mob)

        self.play(
            AnimationGroup(*[FadeIn(m, scale=0.5) for m in topic_mobs], lag_ratio=0.07),
            run_time=3
        )
        self.wait(1.5)

        # ── 7. Spin and overwhelm ─────────────────────────────
        self.play(
            Rotate(topic_mobs, angle=TAU/6, run_time=3),
            topic_mobs.animate.scale(1.3),
        )
        self.wait(0.5)
        self.play(FadeOut(topic_mobs))

        # ── 8. But wait — life too ────────────────────────────
        life_label = Text("Oh. And then there's life.", font_size=40, color=WHITE)
        self.play(Write(life_label))
        self.wait(1.5)
        self.play(FadeOut(life_label))

        life_items = VGroup(
            Text("Pay rent.", font_size=34, color=BLUE_B),
            Text("Call your parents.", font_size=34, color=GREEN_B),
            Text("Exercise. Sleep 8 hours. Eat well.", font_size=34, color=YELLOW_B),
            Text("Find meaning.", font_size=34, color=ORANGE),
            Text("Make friends. Keep them.", font_size=34, color=TEAL_B),
            Text("Fall in love. Don't get hurt.", font_size=34, color=RED_B),
            Text("Have a career. Passion. Purpose.", font_size=34, color=PURPLE_B),
            Text("Save money. Invest wisely.", font_size=34, color=GOLD),
            Text("Be kind. Stay humble.", font_size=34, color=WHITE),
            Text("Don't waste time.", font_size=40, color=RED, weight=BOLD),
        ).arrange(DOWN, buff=0.28).scale(0.85)

        for item in life_items:
            self.play(FadeIn(item, shift=LEFT*0.3), run_time=0.35)
        self.wait(2)

        # All items start shaking
        self.play(
            life_items.animate.shift(RIGHT*0.1),
            run_time=0.05
        )
        self.play(FadeOut(life_items, shift=DOWN))

        # ── 9. The clock ──────────────────────────────────────
        clock_label = Text("You have:", font_size=42, color=GRAY)
        years = Text("~29,000 days.", font_size=64, color=WHITE)
        used = Text("You've already used some.", font_size=28, color=RED)
        used.next_to(years, DOWN, buff=0.4)

        self.play(Write(clock_label))
        self.wait(0.5)
        self.play(clock_label.animate.to_edge(UP))
        self.play(Write(years))
        self.play(FadeIn(used))
        self.wait(2)
        self.play(FadeOut(clock_label), FadeOut(years), FadeOut(used))

        # ── 10. The final wall ────────────────────────────────
        wall = Rectangle(
            width=14, height=8,
            fill_color=BLACK,
            fill_opacity=1,
            stroke_width=0
        )

        lines = VGroup()
        for i in range(22):
            y = -3.8 + i * 0.37
            line = Text(
                "everything you don't know yet  " * 4,
                font_size=14,
                color=ManimColor.from_rgb(colorsys.hls_to_rgb(i/22, 0.5, 0.6)),
                weight=BOLD
            ).move_to([0, y, 0])
            lines.add(line)

        self.play(FadeIn(lines, lag_ratio=0.04), run_time=2)
        self.wait(1)

        # Slowly zoom in — the wall gets closer
        self.play(
            lines.animate.scale(1.5),
            run_time=3,
            rate_func=rate_functions.ease_in_quad
        )
        self.wait(0.5)

        # ── 11. And yet... ────────────────────────────────────
        self.play(FadeOut(lines))

        yet = Text("And yet.", font_size=72, color=WHITE)
        self.play(Write(yet), run_time=1.5)
        self.wait(1)
        self.play(yet.animate.shift(UP*1.2).scale(0.6).set_color(GRAY))

        sub = Text("You're still here.", font_size=48, color=YELLOW)
        self.play(Write(sub))
        self.wait(1)

        sub2 = Text("That counts for something.", font_size=32, color=GRAY)
        sub2.next_to(sub, DOWN, buff=0.5)
        self.play(FadeIn(sub2))
        self.wait(3)

        self.play(FadeOut(yet), FadeOut(sub), FadeOut(sub2))
