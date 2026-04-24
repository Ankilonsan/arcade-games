import arcade
import random

SCREEN_WIDTH = 650
SCREEN_HEIGHT = 480
SCREEN_TITLE = "FlappyBird"
class TopColumn(arcade.Sprite):
    def update(self):
        self.center_x -= self.change_x
        if self.center_x < 0:
            self.center_x = SCREEN_WIDTH
            self.center_y = random.randint(420, 480)
            window.score += 1

class BottomColumn(arcade.Sprite):
    def update(self):
        self.center_x -= self.change_x
        if self.center_x < 0:
            self.center_x = SCREEN_WIDTH
            self.center_y = random.randint(40, 70)


class Penguin(arcade.AnimatedTimeSprite):
    def __init__(self):
        super().__init__(1)
        self.textures.append(arcade.load_texture("penguin1.png"))
        self.textures.append(arcade.load_texture("penguin2.png"))
        self.textures.append(arcade.load_texture("penguin3.png"))

    def update(self):
        self.center_y += self.change_y
        self.angle += self.change_angle
        self.change_y -= 0.5
        self.change_angle -= 0.8
        if self.angle >= 40:
            self.angle = 40
        if self.angle <= -30:
            self.angle = -30
        if self.center_y > SCREEN_HEIGHT:
            self.center_y = SCREEN_HEIGHT
        if self.center_y < 0:
            self.center_y = 0 

class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.background = arcade.load_texture("space.png")
        self.gameOver = arcade.load_texture("Game over fallppy bird.png")
        self.penguin = Penguin()
        self.columns = arcade.SpriteList()
        self.score = 0
        self.stop = False
    
    def setup(self):
        self.penguin.center_x = 180
        self.penguin.center_y = SCREEN_HEIGHT / 2
        self.penguin.change_y = 0
        self.penguin.change_angle = 0
        for i in range(5):
            columnTop = TopColumn("column_top.png", 1)
            columnTop.center_x = 130 * i + SCREEN_WIDTH
            columnTop.center_y = 450
            columnTop.change_x = 4
            self.columns.append(columnTop)
            
            columnBottom = BottomColumn("column_bottom.png", 1)
            columnBottom.center_x = 130 * i + SCREEN_WIDTH
            columnBottom.center_y = 80
            columnBottom.change_x = 4
            self.columns.append(columnBottom)

    def on_draw(self):
        arcade.start_render()
        arcade.set_background_color(arcade.color.AMAZON)
        if self.stop == False:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.background)
        else:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.gameOver)
        self.penguin.draw()
        self.columns.draw()
        textScore = f"Score: {self.score}"
        arcade.draw_text(textScore, 10, SCREEN_HEIGHT / 2, arcade.color.ALIZARIN_CRIMSON, 24)
    
    def update(self, delta_time):
        self.penguin.update_animation()
        self.penguin.update()
        self.columns.update()
        hitList = arcade.check_for_collision_with_list(self.penguin, self.columns)
        if len(hitList) > 0:
            self.penguin.stop()
            for i in self.columns:
                i.stop()
            self.stop = True
            
    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE and self.stop == False:
            self.penguin.change_y = 8
            self.penguin.change_angle = 10

window = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()