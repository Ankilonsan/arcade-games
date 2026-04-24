import arcade

SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
SCREEN_TITLE = "PingPong"

class Ball(arcade.Sprite):
    def update(self):
        self.center_x += self.change_x
        self.center_y += self.change_y
        if self.right >= SCREEN_WIDTH or self.left <= 0:
            self.change_x = -self.change_x
        if self.top >= SCREEN_HEIGHT or self.bottom <= 0:
            self.change_y = -self.change_y

        
class Bar(arcade.Sprite):
    def update(self):
        self.center_x += self.change_x
        if self.right >= SCREEN_WIDTH or self.left <= 0:
            self.change_x = -self.change_x
        if self.left == 0 or self.right == 600:
            self.change_x = -self.change_x 


class OurGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.ball = Ball("ball.png", 0.7)
        self.bar = Bar("bar.png", 0.5)
        self.gameOver = arcade.load_texture("gameOver.png")
        self.score = 0
        self.lives = 3
        self.loss = False

    def setup(self):
        self.ball.center_x = 300
        self.ball.center_y = 300
        self.ball.change_x = 5
        self.ball.change_y = 6
        self.bar.center_x = 300
        self.bar.center_y = 150
        self.bar.change_x = 0

    def on_key_press(self, key, modifiers):
        if key == arcade.key.RIGHT:
            self.bar.change_x = 4
        if key == arcade.key.LEFT:
            self.bar.change_x = -4

    def on_key_release(self, key, modifiers):
        if key == arcade.key.LEFT or key == arcade.key.RIGHT:
            self.bar.change_x = 0
    
    def on_draw(self):
        arcade.start_render()
        arcade.set_background_color(arcade.color.WHITE)
        self.bar.draw()
        self.ball.draw()
        textScore = f"Score: {self.score}"
        arcade.draw_text(textScore, 10, 550, arcade.color.BLACK, 25)
        textLives = f"Lives: {self.lives}"
        arcade.draw_text(textLives, 480, 550, arcade.color.BLACK, 25)
        if self.loss:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.gameOver)

    def update(self, delta_time):
        self.ball.update()
        self.bar.update()
        if arcade.check_for_collision(self.bar, self.ball):
            self.ball.bottom = self.bar.top
            self.ball.change_y = -self.ball.change_y
            self.score += 1
        if self.ball.bottom < 0:
            self.lives -= 1
            self.ball.center_y = 500
            self.ball.center_x = SCREEN_WIDTH / 2
            self.ball.change_y = -self.ball.change_y
        if self.lives == 0:
            self.ball.stop()
            self.bar.stop()
            self.loss = True
    

game = OurGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
game.setup()
arcade.run()

