
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.uix.button import Button
from random import randint

class RamayanGame(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.player_x = 0.5
        self.score = 0
        self.level = 1
        self.items = []
        self.game_over = False
        self.move = 0
        self.size_hint = (1, 1)

        self.score_label = Label(
            text="Score: 0",
            font_size="22sp",
            pos_hint={"x": 0.02, "top": 0.98},
            size_hint=(0.4, 0.08)
        )
        self.add_widget(self.score_label)

        left = Button(
            text="LEFT",
            size_hint=(0.25, 0.12),
            pos_hint={"x": 0.05, "y": 0.03}
        )
        right = Button(
            text="RIGHT",
            size_hint=(0.25, 0.12),
            pos_hint={"right": 0.95, "y": 0.03}
        )
        left.bind(on_press=lambda x: self.set_move(-1))
        left.bind(on_release=lambda x: self.set_move(0))
        right.bind(on_press=lambda x: self.set_move(1))
        right.bind(on_release=lambda x: self.set_move(0))
        self.add_widget(left)
        self.add_widget(right)

        self.bind(size=self.draw)
        Clock.schedule_interval(self.update, 1 / 30)

    def set_move(self, direction):
        self.move = direction

    def draw(self, *args):
        self.canvas.clear()
        with self.canvas:
            Color(0.08, 0.28, 0.12)
            Rectangle(pos=self.pos, size=self.size)

            Color(0.16, 0.42, 0.20)
            Rectangle(pos=(0, 0), size=(self.width, self.height * 0.2))

            Color(0.35, 0.20, 0.08)
            Rectangle(pos=(self.width * 0.45, 0),
                      size=(self.width * 0.1, self.height))

            # Trees
            for x in [0.08, 0.88]:
                Color(0.30, 0.16, 0.06)
                Rectangle(pos=(self.width*x, self.height*0.25),
                          size=(self.width*0.04, self.height*0.35))
                Color(0.02, 0.48, 0.12)
                Ellipse(pos=(self.width*(x-0.09), self.height*0.5),
                        size=(self.width*0.22, self.height*0.22))

            # Golden player
            px = self.width * self.player_x
            py = self.height * 0.22
            Color(1, 0.75, 0.15)
            Ellipse(pos=(px-self.width*0.045, py),
                    size=(self.width*0.09, self.width*0.09))
            Color(0.1, 0.3, 0.9)
            Rectangle(pos=(px-self.width*0.04, py-self.height*0.09),
                      size=(self.width*0.08, self.height*0.1))

            # Falling diyas and obstacles
            for item in self.items:
                x, y, kind = item
                if kind == "diya":
                    Color(1, 0.85, 0.05)
                    Ellipse(pos=(x*self.width, y*self.height),
                            size=(self.width*0.07, self.width*0.07))
                else:
                    Color(0.5, 0.5, 0.5)
                    Ellipse(pos=(x*self.width, y*self.height),
                            size=(self.width*0.09, self.width*0.07))

    def update(self, dt):
        if self.game_over or self.width <= 0:
            return

        self.player_x += self.move * dt * 0.8
        self.player_x = max(0.08, min(0.92, self.player_x))

        if randint(1, 18) == 1:
            self.items.append([
                randint(10, 90) / 100,
                1.0,
                "diya" if randint(0, 1) == 0 else "rock"
            ])

        player_y = 0.22
        for item in self.items[:]:
            item[1] -= dt * (0.28 + self.level * 0.025)

            if item[1] < 0.27 and item[1] > 0.12:
                if abs(item[0] - self.player_x) < 0.09:
                    if item[2] == "diya":
                        self.score += 1
                        self.level = 1 + self.score // 10
                        self.items.remove(item)
                        continue
                    else:
                        self.game_over = True
                        self.score_label.text = (
                            "Game Over! Score: " + str(self.score)
                            + "\nPress RESTART"
                        )
                        self.add_restart()
                        return

            if item[1] < 0:
                self.items.remove(item)

        self.score_label.text = (
            "Score: " + str(self.score) +
            "    Level: " + str(self.level)
        )
        self.draw()

    def add_restart(self):
        btn = Button(
            text="RESTART",
            size_hint=(0.4, 0.12),
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )
        btn.bind(on_press=self.restart)
        self.add_widget(btn)

    def restart(self, instance):
        self.score = 0
        self.level = 1
        self.player_x = 0.5
        self.items = []
        self.game_over = False
        self.remove_widget(instance)
        self.score_label.text = "Score: 0"

class RamayanApp(App):
    def build(self):
        return RamayanGame()

if __name__ == "__main__":
    RamayanApp().run()
    
