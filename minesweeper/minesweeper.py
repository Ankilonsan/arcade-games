import arcade, random, time

SCREEN_TITLE = "Minesweeper"
ROW_COUNT = 7
COLUMN_COUNT = 7
CELL_WIDTH = 100
CELL_HEIGHT = 100
MARGIN = 2

SCREEN_WIDTH = (CELL_WIDTH + MARGIN) * COLUMN_COUNT + MARGIN
SCREEN_HEIGHT = (CELL_HEIGHT + MARGIN) * ROW_COUNT + MARGIN
MINES_COUNT = 2
ATTEMPTS = 10
MINE_IMAGE = "attack.png"
TROPHY_IMAGE = "trophy image.png"


class Minesweeper(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)
        self.grid = []
        self.trophy = []
        self.minesCoordinates = []
        self.minesHit = 0
        self.minesExploded = arcade.SpriteList()
        self.trophies = arcade.SpriteList()
        self.lives = 3
        self.defeat = False
        self.victory = False

    def setup(self):
        trophyRow = random.randint(0, ROW_COUNT - 1)
        trophyColumn = random.randint(0, COLUMN_COUNT - 1)
        self.trophy = [trophyRow, trophyColumn]
        mines = MINES_COUNT
        while mines > 0:
            row = random.randint(0, ROW_COUNT - 1)
            column = random.randint(0, COLUMN_COUNT - 1)
            if [row, column] not in self.minesCoordinates and [row, column] != self.trophy:
                self.minesCoordinates.append([row, column])
                mines -= 1

    def getCellColour(self, row, column):
        if self.grid[row][column] == 0:
            color = arcade.color.LIGHT_BLUE
        elif self.grid[row][column] == 1:
            color = arcade.color.RED
        elif self.grid[row][column] == 2:
            color = arcade.color.BLUE
        elif self.grid[row][column] == 3:
            color = arcade.color.GRAY_BLUE
        elif self.grid[row][column] == 4:
            color = arcade.color.GOLD
        return color

    def setupGrid(self):
        for row in range(ROW_COUNT):
            self.grid.append([])
            for column in range(COLUMN_COUNT):
                self.grid[row].append(0)

    def on_draw(self):
        arcade.start_render()
        arcade.set_background_color(arcade.color.BLACK)
        for row in range(ROW_COUNT):
            for column in range(COLUMN_COUNT):
                cr = self.getCellColour(row, column)
                x = (MARGIN + CELL_WIDTH) * column
                x += MARGIN + (CELL_WIDTH // 2)
                y = (MARGIN + CELL_HEIGHT) * row
                y += MARGIN + CELL_HEIGHT / 2
                arcade.draw_rectangle_filled(x, y, CELL_WIDTH, CELL_HEIGHT, cr)
        self.minesExploded.draw()
        self.trophies.draw()
        if self.lives == 0:
            arcade.draw_text("You have lost", SCREEN_WIDTH / 4, SCREEN_HEIGHT / 2, arcade.color.BLACK, 50)
            self.defeat = True
        if self.victory:
            arcade.draw_text("You won", SCREEN_WIDTH / 4, SCREEN_HEIGHT / 2, arcade.color.BLACK, 50)
        hitText = f"Mines Hit: {self.minesHit}"
        arcade.draw_text(hitText, 30, SCREEN_HEIGHT - 40, arcade.color.BLACK, 20)
        lifeText = f"Lives: {self.lives}"
        arcade.draw_text(lifeText, SCREEN_WIDTH - 100, SCREEN_HEIGHT - 40, arcade.color.BLACK, 20)

    def on_update(self, delta_time):
        if self.defeat or self.victory:
            time.sleep(5)
            exit()

    def on_mouse_press(self, x, y, button, modifiers):
        column = x // (CELL_WIDTH + MARGIN)
        row = y // (CELL_HEIGHT + MARGIN)
        if [row, column] in self.minesCoordinates:
            self.grid[row][column] = 1
            self.minesCoordinates.remove([row, column])
            self.minesHit += 1
            self.lives -= 1
            self.mineExploded = arcade.Sprite(MINE_IMAGE, 0.2)
            self.mineExploded.center_x = (MARGIN + CELL_WIDTH) * column + MARGIN + CELL_WIDTH // 2
            self.mineExploded.center_y = (MARGIN + CELL_HEIGHT) * row + MARGIN + CELL_WIDTH // 2
            self.minesExploded.append(self.mineExploded)
        elif [row, column] == self.trophy:
            self.grid[row][column] = 4
            self.trophySprite = arcade.Sprite(TROPHY_IMAGE, 0.119)
            self.trophySprite.center_x = (MARGIN + CELL_WIDTH) * column + MARGIN + CELL_WIDTH // 2
            self.trophySprite.center_y = (MARGIN + CELL_HEIGHT) * row + MARGIN + CELL_WIDTH // 2
            self.trophies.append(self.trophySprite)

    def check_mouse_position(self, mouseRow, mouseColumn, row, column):
        if row != mouseRow or column != mouseColumn:
            if self.grid[row][column] == 3:
                return True

    def on_mouse_motion(self, x, y, dx, dy):
        mouseColumn = x // (CELL_WIDTH + MARGIN)
        mouseRow = y // (CELL_HEIGHT + MARGIN)
        if mouseColumn < COLUMN_COUNT and mouseRow < ROW_COUNT:
            if self.grid[mouseRow][mouseColumn] == 0:
                self.grid[mouseRow][mouseColumn] = 3
        for row in range(ROW_COUNT):
            for column in range(COLUMN_COUNT):
                if self.check_mouse_position(mouseRow, mouseColumn, row, column):
                    self.grid[row][column] = 0


game = Minesweeper(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
game.setup()
game.setupGrid()
arcade.run()
# trophy picture