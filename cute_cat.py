from manim import *

class CuteCat(Scene):
    def construct(self):
        # Cat Body (Head)
        head = Circle(radius=1.5, color=GREY_B, fill_opacity=1)

        # Ears
        left_ear_outer = Triangle(color=GREY_B, fill_opacity=1).scale(0.5)
        right_ear_outer = Triangle(color=GREY_B, fill_opacity=1).scale(0.5)
        left_ear_inner = Triangle(color=PINK, fill_opacity=1).scale(0.3)
        right_ear_inner = Triangle(color=PINK, fill_opacity=1).scale(0.3)

        # Position ears relative to head
        left_ear_outer.move_to(head.get_top() + LEFT*1.2 + UP*0.5).rotate(DEGREES*(-30))
        right_ear_outer.move_to(head.get_top() + RIGHT*1.2 + UP*0.5).rotate(DEGREES*(30))
        left_ear_inner.move_to(left_ear_outer.get_center() + DOWN*0.1 + RIGHT*0.05).rotate(DEGREES*(-30))
        right_ear_inner.move_to(right_ear_outer.get_center() + DOWN*0.1 + LEFT*0.05).rotate(DEGREES*(30))

        ears = VGroup(left_ear_outer, left_ear_inner, right_ear_outer, right_ear_inner)

        # Eyes
        left_eye_white = Circle(radius=0.2, color=WHITE, fill_opacity=1)
        right_eye_white = Circle(radius=0.2, color=WHITE, fill_opacity=1)
        left_pupil = Dot(radius=0.08, color=BLACK)
        right_pupil = Dot(radius=0.08, color=BLACK)

        # Position eyes relative to head
        left_eye_white.move_to(head.get_center() + UP*0.5 + LEFT*0.5)
        right_eye_white.move_to(head.get_center() + UP*0.5 + RIGHT*0.5)
        left_pupil.move_to(left_eye_white.get_center())
        right_pupil.move_to(right_eye_white.get_center())

        left_eye_group = VGroup(left_eye_white, left_pupil)
        right_eye_group = VGroup(right_eye_white, right_pupil)
        eyes = VGroup(left_eye_group, right_eye_group)

        # Nose
        nose = Triangle(color=BLACK, fill_opacity=1).scale(0.15).flip(UP)
        nose.move_to(head.get_center() + DOWN*0.2)

        # Mouth
        mouth_line_from_nose = Line(start=nose.get_bottom(), end=nose.get_bottom() + DOWN*0.1, color=BLACK, stroke_width=4)
        mouth_smile_arc = Arc(start_angle=PI + PI/4, angle=PI/2, radius=0.3, color=BLACK, stroke_width=4)
        mouth_smile_arc.next_to(mouth_line_from_nose, DOWN, buff=0)
        mouth_smile_arc.shift(DOWN*0.05)
        mouth = VGroup(mouth_line_from_nose, mouth_smile_arc)

        # Whiskers
        whisker_color = BLACK
        whisker_length = 0.8
        whisker_thickness = 3

        left_whisker_origin = nose.get_center() + LEFT*0.25 + DOWN*0.05
        whisker1_l = Line(start=ORIGIN, end=LEFT*whisker_length, color=whisker_color, stroke_width=whisker_thickness).rotate(DEGREES*(-10))
        whisker2_l = Line(start=ORIGIN, end=LEFT*whisker_length, color=whisker_color, stroke_width=whisker_thickness)
        whisker3_l = Line(start=ORIGIN, end=LEFT*whisker_length, color=whisker_color, stroke_width=whisker_thickness).rotate(DEGREES*(10))
        whiskers_left = VGroup(whisker1_l, whisker2_l, whisker3_l).arrange(UP, buff=0.1).move_to(left_whisker_origin, aligned_edge=RIGHT)

        right_whisker_origin = nose.get_center() + RIGHT*0.25 + DOWN*0.05
        whisker1_r = Line(start=ORIGIN, end=RIGHT*whisker_length, color=whisker_color, stroke_width=whisker_thickness).rotate(DEGREES*(10))
        whisker2_r = Line(start=ORIGIN, end=RIGHT*whisker_length, color=whisker_color, stroke_width=whisker_thickness)
        whisker3_r = Line(start=ORIGIN, end=RIGHT*whisker_length, color=whisker_color, stroke_width=whisker_thickness).rotate(DEGREES*(-10))
        whiskers_right = VGroup(whisker1_r, whisker2_r, whisker3_r).arrange(UP, buff=0.1).move_to(right_whisker_origin, aligned_edge=LEFT)

        whiskers = VGroup(whiskers_left, whiskers_right)

        cat_face = VGroup(head, ears, eyes, nose, mouth, whiskers)

        # Animation
        self.play(FadeIn(cat_face))
        self.wait(1)

        # Blinking animation
        blink_duration = 0.1
        pause_duration = 0.5
        num_blinks = 3
        original_eye_height = 0.4

        for _ in range(num_blinks):
            self.play(
                left_eye_group.animate.scale_to_fit_height(0.01, about_point=left_eye_group.get_center()),
                right_eye_group.animate.scale_to_fit_height(0.01, about_point=right_eye_group.get_center()),
                run_time=blink_duration
            )
            self.wait(blink_duration)
            self.play(
                left_eye_group.animate.scale_to_fit_height(original_eye_height, about_point=left_eye_group.get_center()),
                right_eye_group.animate.scale_to_fit_height(original_eye_height, about_point=right_eye_group.get_center()),
                run_time=blink_duration
            )
            self.wait(pause_duration)

        self.wait(2)
