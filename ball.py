from pico2d import load_image

import game_world


class Ball:
    image = None

    def __init__(self, x, y, velocity):
        if Ball.image == None:
            Ball.image = load_image('ball21x21.png')

        self.x = x
        self.y = y
        self.velocity = velocity

    def draw(self):
        self.image.draw(self.x, self.y)

    def update(self):
        self.x += self.velocity

        # 화면을 벗어나면 공을 제거하는 로직
        if self.x < 0 or self.x > 800:
            game_world.remove_object(self)


