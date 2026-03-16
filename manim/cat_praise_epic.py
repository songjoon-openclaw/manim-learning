from manim import *


class CatPraiseEpic(Scene):
    def construct(self):
        # Configure background color (dark navy)
        self.camera.background_color = "#1C2E4A"

        # Title Scene
        title = Text(
            "고양이 찬양 서사시",
            font="NanumGothic",
            color=GOLD,
            font_size=50
        )
        self.play(FadeIn(title, shift=UP))
        self.wait(2)
        self.play(FadeOut(title, shift=DOWN))

        # Praise Verse 1
        verse1 = Text(
            "우리 곁에 온 작은 신",
            font="NanumGothic",
            color=GOLD,
            font_size=40
        )
        self.play(FadeIn(verse1, scale=0.8))
        self.wait(2)
        self.play(FadeOut(verse1, scale=1.2))

        # Praise Verse 2
        verse2 = Text(
            "부드러운 발걸음, 위엄 있는 눈빛",
            font="NanumGothic",
            color=GOLD,
            font_size=40
        )
        self.play(FadeIn(verse2, shift=LEFT))
        self.wait(2)
        self.play(FadeOut(verse2, shift=RIGHT))

        # Praise Verse 3
        verse3 = Text(
            "세상 모든 고양이에게 영광을!",
            font="NanumGothic",
            color=GOLD,
            font_size=40
        )
        self.play(FadeIn(verse3, shift=UP, run_time=1.5))
        self.wait(2)
        self.play(FadeOut(verse3, shift=DOWN, run_time=1.5))

        # Ending Scene
        ending = Text(
            "고양이 만세!",
            font="NanumGothic",
            color=GOLD,
            font_size=60
        )
        self.play(FadeIn(ending, scale=2))
        self.wait(2)
        self.play(FadeOut(ending, scale=0.5))
