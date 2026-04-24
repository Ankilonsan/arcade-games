# Arcade Games (Python)

A bunch of 2D games I made while learning the Python Arcade library. Made locally and uploaded here.

## Games

| Folder | Game | Controls |
|---|---|---|
| `pvz/` | Plants vs Zombies clone | Mouse to pick and place plants |
| `dino/` | Dino endless runner | Space to jump |
| `flappy-penguin/` | Flappy Bird but with a penguin | Space to flap |
| `minesweeper/` | Minesweeper | Left click reveal, right click flag |
| `ping-pong/` | Pong | Arrow keys |

## Requirements

```bash
pip install arcade
```

## Running

Run from inside the game's folder:

```bash
cd pvz && python PvZ.py
cd dino && python DinoGame.py
cd flappy-penguin && python FlappyBird.py
cd minesweeper && python minesweeper.py
cd ping-pong && python pingPong1.py
```

The PvZ one is probably the most interesting — it has a few different plant and zombie types with their own health/behaviour, a sun currency system, collision detection and sprite animations.
