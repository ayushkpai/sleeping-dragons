from random import randint

WIDTH = 800
HEIGHT = 600
TITLE = "Sleeping Dragons"

hero = Actor("hero")
hero.pos = 100, 500

dragon = Actor("dragon-asleep")
dragon.pos = 600, 300

egg1 = Actor("one-egg")
egg1.pos = 350, 400

egg2 = Actor("one-egg")
egg2.pos = 500, 150

eggs = 0
lives = 3
game_over = False

def draw():
    screen.blit("dungeon", (0, 0))

    dragon.draw()
    egg1.draw()
    egg2.draw()
    hero.draw()

    screen.draw.text(
        "Eggs: " + str(eggs),
        (20, 20),
        fontsize=30,
        color="white"
    )

    screen.draw.text(
        "Lives: " + str(lives),
        (650, 20),
        fontsize=30,
        color="white"
    )

    if game_over:
        screen.draw.text(
            "GAME OVER",
            center=(400, 280),
            fontsize=70,
            color="red"
        )

        screen.draw.text(
            "Press SPACE to restart",
            center=(400, 360),
            fontsize=30,
            color="white"
        )

def update():
    global lives, game_over

    if game_over:
        return

    if keyboard.left:
        hero.x -= 5

    if keyboard.right:
        hero.x += 5

    if keyboard.up:
        hero.y -= 5

    if keyboard.down:
        hero.y += 5

    hero.x = max(30, min(770, hero.x))
    hero.y = max(80, min(570, hero.y))

    if hero.colliderect(dragon):
        dragon.image = "dragon-awake"
        lives -= 1
        hero.pos = 100, 500

        if lives <= 0:
            game_over = True

def on_key_down(key):
    global eggs

    if game_over:
        if key == keys.SPACE:
            restart()
        return

    if hero.colliderect(egg1):
        eggs += 1
        egg1.pos = randint(100, 700), randint(100, 550)

    if hero.colliderect(egg2):
        eggs += 1
        egg2.pos = randint(100, 700), randint(100, 550)

def restart():
    global eggs, lives, game_over

    eggs = 0
    lives = 3
    game_over = False

    hero.pos = 100, 500
    dragon.pos = 600, 300
    dragon.image = "dragon-asleep"

    egg1.pos = 350, 400
    egg2.pos = 500, 150

