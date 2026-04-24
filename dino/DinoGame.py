import arcade

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "DinoGame"

class Cactus(arcade.AnimatedTimeSprite):
    def update(self):
        self.center_x -= self.change_x
        if self.center_x <= 0:
            self.center_x = SCREEN_WIDTH

class Dino(arcade.AnimatedTimeSprite):
    def update(self):
        self.center_y += self.change_y
        self.change_y -= 0.5
        if self.center_y <= 200:
            self.center_y = 200
            self.jump = False

class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.background = arcade.load_texture("desert.png")
        self.gameOver = arcade.load_texture("desertGO.png")
        self.dino = Dino(0.5)
        self.dino.textures = []
        self.dino.textures.append(arcade.load_texture("dino1.png"))
        self.dino.textures.append(arcade.load_texture("dino2.png"))
        self.dino.textures.append(arcade.load_texture("dino3.png"))
        self.cactus = Cactus(0.5)
        self.cactus.textures = []
        self.cactus.textures.append(arcade.load_texture("cactus2.png"))
        self.cactus.textures.append(arcade.load_texture("cactus3.png"))
        self.loss = False
        self.score = 0

    def setup(self):
        self.dino.center_x = 100
        self.dino.center_y = 200
        self.cactus.center_x = SCREEN_WIDTH
        self.cactus.center_y = 200
        self.cactus.change_x = (6 + ((self.score // 10) * 4))

    def on_draw(self):
        arcade.start_render()
        arcade.set_background_color(arcade.color.AMAZON)
        if self.loss == False:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.background)
        else:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.gameOver)
        self.dino.draw()
        self.cactus.draw()
        textScore = f"Score: {self.score}"
        arcade.draw_text(textScore, 10, 550, arcade.color.BLACK, 25)


    def update(self, delta_time):
        self.dino.update_animation()
        self.cactus.update_animation()
        self.dino.update()
        self.cactus.update()
        if arcade.check_for_collision(self.dino, self.cactus):
            self.dino.stop()
            self.cactus.stop()
            self.loss = True
        if self.cactus.center_x <= self.cactus.change_x:
            self.score += 1
            
    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE and self.dino.jump == False:
            self.dino.change_y = 12
            self.dino.jump = True
    
    def on_key_release(self, key, modifiers):
        pass

window = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()
