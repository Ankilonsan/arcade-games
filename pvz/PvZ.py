"""
Plants vs Zombies clone built with the Python Arcade library.
Plants and zombies share a common base-class hierarchy; collision detection
and game-state updates run each frame in the Arcade event loop.
"""
import arcade
import time
import random


SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Plants VS Zombies"


# Map a pixel x-coordinate to the nearest grid column and its centre x
def lawnX(x):
    if 250 < x <= 326:
        column = 1
        center_x = 288
    elif 326 < x <= 400:
        column = 2
        center_x = 363
    elif 400 < x <= 485:
        column = 3
        center_x = 442.5
    elif 485 < x <= 560:
        column = 4
        center_x = 525
    elif 560 < x <= 640:
        column = 5
        center_x = 600
    elif 640 < x <= 715:
        column = 6
        center_x = 677.5
    elif 715 < x <= 785:
        column = 7
        center_x = 750
    elif 785 < x < 870:
        column = 8
        center_x = 827.5
    elif 870 < x < 960:
        column = 9
        center_x = 915
    return center_x, column


# Map a pixel y-coordinate to the nearest grid row and its centre y
def lawnY(y):
    if 29 < y <= 130:
        row = 1
        center_y = 80
    elif 130 < y <= 220:
        row = 2
        center_y = 170
    elif 220 < y <= 323:
        row = 3
        center_y = 270
    elif 323 < y <= 424:
        row = 4
        center_y = 370
    elif 424 < y <= 527:
        row = 5
        center_y = 470
    return center_y, row


# Base class for all zombie types — subclasses differ in health and sprite sheets
class Zombie(arcade.AnimatedTimeSprite):
    def __init__(self, health, line):
        super().__init__(0.09)
        self.health = health
        self.line = line
        self.center_x = SCREEN_WIDTH
        self.change_x = 0.5

    def update(self):
        self.center_x -= self.change_x
        if self.health <= 0:
            self.kill()
            window.killedZombies += 1
        eating = False
        food = arcade.check_for_collision_with_list(self, window.plants)
        for plant in food:
            if self.line == plant.line:
                plant.health -= 0.5
                eating = True
        if eating:
            self.change_x = 0
            self.angle = 15
        else:
            self.change_x = 0.5
            self.angle = 0
        if self.center_x < 200:
            window.game = False


class OrdinaryZombie(Zombie):
    def __init__(self, line):
        super().__init__(health=8, line=line)
        self.texture = arcade.load_texture("zom1.png")
        for i in range(3):
            self.textures.append(arcade.load_texture("zom1.png"))
        for i in range(3):
            self.textures.append(arcade.load_texture("zom2.png"))


class ConeHeadZombie(Zombie):
    def __init__(self, line):
        super().__init__(health=12, line=line)
        self.texture = arcade.load_texture("cone1.png")
        for i in range(8):
            self.textures.append(arcade.load_texture("cone1.png"))
        self.textures.append(arcade.load_texture("cone2.png"))


class BucketHeadZombie(Zombie):
    def __init__(self, line):
        super().__init__(health=22, line=line)
        self.texture = arcade.load_texture("buck1.png")
        for i in range(5):
            self.textures.append(arcade.load_texture("buck1.png"))
        self.textures.append(arcade.load_texture("buck2.png"))


# Base class for all plant types
class Plant(arcade.AnimatedTimeSprite):
    def __init__(self, health, cost):
        super().__init__(0.12)
        self.health = health
        self.cost = cost
        self.line = 0
        self.column = 0

    def update(self):
        if self.health <= 0:
            self.kill()
            window.lawns.remove((self.line, self.column))

    def planting(self, center_x, center_y, line, column):
        self.center_x = center_x
        self.center_y = center_y
        self.line = line
        self.column = column


class Peashooter(Plant):
    def __init__(self):
        super().__init__(health=120, cost=100)
        self.texture = arcade.load_texture("pea1.png")
        for i in range(2):
            self.textures.append(arcade.load_texture("pea1.png"))
        for i in range(2):
            self.textures.append(arcade.load_texture("pea2.png"))
        for i in range(2):
            self.textures.append(arcade.load_texture("pea3.png"))
        self.peaSpawn = time.time()

    def update(self):
        super().update()
        zombieOnLine = False
        for zombie in window.zombies:
            if zombie.line == self.line:
                zombieOnLine = True
        if time.time() - self.peaSpawn >= 2 and zombieOnLine:
            pea = Pea(self.right + 5, self.center_y + 10)
            arcade.play_sound(window.peaspawn)
            window.peas.append(pea)
            self.peaSpawn = time.time()


class Sunflower(Plant):
    def __init__(self):
        super().__init__(health=80, cost=50)
        self.texture = arcade.load_texture("sun1.png")
        for x in range(3):
            self.textures.append(arcade.load_texture("sun1.png"))
        for x in range(3):
            self.textures.append(arcade.load_texture("sun2.png"))
        self.sunSpawn = time.time()

    def update(self):
        super().update()
        if time.time() - self.sunSpawn >= 15:
            sun = Sun(self.center_x + random.randint(-30, 30), self.center_y + random.randint(-50, 50))
            arcade.play_sound(window.sunspawn)
            window.spawnedSuns.append(sun)
            self.sunSpawn = time.time()


class Pea(arcade.Sprite):
    def __init__(self, position_x, position_y):
        super().__init__("bul.png", 0.16)
        self.center_x = position_x
        self.center_y = position_y
        self.damage = 1
        self.change_x = 6

    def update(self):
        self.center_x += self.change_x
        if self.center_x > SCREEN_WIDTH:
            self.kill()
        hits = arcade.check_for_collision_with_list(self, window.zombies)
        if hits:
            for zombie in hits:
                zombie.health -= self.damage
                self.kill()


class Walnut(Plant):
    def __init__(self):
        super().__init__(health=200, cost=50)
        self.texture = arcade.load_texture("nut1.png")
        for i in range(10):
            self.textures.append(arcade.load_texture("nut1.png"))
        self.textures.append(arcade.load_texture("nut2.png"))
        for i in range(3):
            self.textures.append(arcade.load_texture("nut3.png"))
        self.textures.append(arcade.load_texture("nut2.png"))


class TorchWood(Plant):
    def __init__(self):
        super().__init__(health=120, cost=175)
        self.texture = arcade.load_texture("tree1.png")
        for i in range(3):
            self.textures.append(arcade.load_texture("tree1.png"))
        for i in range(3):
            self.textures.append(arcade.load_texture("tree2.png"))
        for i in range(3):
            self.textures.append(arcade.load_texture("tree3.png"))

    def update(self):
        super().update()
        flamingPeas = arcade.check_for_collision_with_list(self, window.peas)
        for pea in flamingPeas:
            pea.texture = arcade.load_texture("firebul.png")
            pea.damage = 3


class Sun(arcade.Sprite):
    def __init__(self, position_x, position_y):
        super().__init__("sun.png", 0.2)
        self.center_x = position_x
        self.center_y = position_y

    def update(self):
        self.angle += 1


class MyGame(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.game = True
        self.back = arcade.load_texture("background.jpg")
        self.menu = arcade.load_texture("menu_vertical.png")
        self.plants = arcade.SpriteList()
        self.spawnedSuns = arcade.SpriteList()
        self.seed = None
        self.lawns = []
        self.sun = 350
        self.peas = arcade.SpriteList()
        self.plantingSound = arcade.load_sound("Seed.mp3")
        self.sunspawn = arcade.load_sound("sunspawn.mp3")
        self.peaspawn = arcade.load_sound("peaspawn.mp3")
        self.grasswalk = arcade.load_sound("grasswalk.mp3")
        self.hit = arcade.load_sound("hit.mp3")
        self.zombies = arcade.SpriteList()
        self.zombieSpawn = time.time()
        self.endGame = arcade.load_texture("end.png")
        self.killedZombies = 0

    def setup(self):
        pass

    def on_draw(self):
        arcade.start_render()
        arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, SCREEN_WIDTH, SCREEN_HEIGHT, self.back)
        arcade.draw_texture_rectangle(60, 300, 130, 600, self.menu)
        self.plants.draw()
        if self.seed is not None:
            self.seed.draw()
        arcade.draw_text(f"{self.sun}", 32, 490, arcade.color.BLACK, 26)
        self.spawnedSuns.draw()
        self.peas.draw()
        self.zombies.draw()
        if not self.game:
            arcade.draw_texture_rectangle(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 500, 400, self.endGame)
        if self.killedZombies >= 2:
            self.endGame = arcade.load_texture("logo.png")
            self.game = False



    def update(self, delta_time):
        if self.game:
            self.plants.update_animation()
            self.plants.update()
            self.zombies.update()
            self.spawnedSuns.update()
            self.peas.update()
            self.zombies.update_animation()
            if time.time() - self.zombieSpawn > 5:
                center_y, line = lawnY(random.randint(30, 520))
                zombieTypeList = [OrdinaryZombie(line), OrdinaryZombie(line), ConeHeadZombie(line), ConeHeadZombie(line), BucketHeadZombie(line)]
                zombie = random.choice(zombieTypeList)
                zombie.center_y = center_y
                self.zombies.append(zombie)
                self.zombieSpawn = time.time()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.game:
            if 10 < x < 110 and 370 < y < 480:
                self.seed = Sunflower()
                self.seed.alpha = 128
                arcade.play_sound(self.plantingSound)
            if 10 < x < 110 and 255 < y < 365:
                self.seed = Peashooter()
                self.seed.alpha = 128
                arcade.play_sound(self.plantingSound)
            if 10 < x < 110 and 140 < y < 250:
                self.seed = Walnut()
                self.seed.alpha = 128
                arcade.play_sound(self.plantingSound)
            if 10 < x < 110 and 25 < y < 135:
                self.seed = TorchWood()
                self.seed.alpha = 128
                arcade.play_sound(self.plantingSound)
        for sun in self.spawnedSuns:
            if sun.left < x < sun.right and sun.bottom < y < sun.top:
                sun.kill()
                self.sun += 25

    def on_mouse_motion(self, x, y, dx, dy):
        if self.seed is not None:
            self.seed.center_x = x
            self.seed.center_y = y

    def on_mouse_release(self, x, y, button, modifiers):
        if self.seed is not None and 250 < x < 960 and 30 < y < 526:
            center_x, column = lawnX(x)
            center_y, row = lawnY(y)
            cost = self.seed.cost
            if (row, column) not in self.lawns and self.sun >= cost:
                self.sun -= cost
                self.seed.planting(center_x, center_y, row, column)
                self.seed.alpha = 225
                arcade.play_sound(self.plantingSound)
                self.plants.append(self.seed)
                self.seed = None
                self.lawns.append((row, column))
        elif self.seed is not None and 0 < x < 130:
            self.seed = None


window = MyGame(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
window.setup()
arcade.run()
# in bottom left if i don't move it
