#!/usr/bin/env python3
"""
NIBBLES - a terminal remake of the classic QBasic snake game.

Steer your snake to eat the numbers 1 through 9. Every number makes
you longer. Don't crash into a wall, the other snake, or yourself!

Player 1 steers with the ARROW keys. Player 2 (if turned on) uses W A S D.
Press P to pause and Q to quit.

Uses only Python's built-in modules, so there is nothing to install.
"""

import curses
import random
import time

# ======================================================================
#  TINKER ZONE!  Change these values, save, and run the game again.
# ======================================================================

SPEED = 8               # Moves per second. TRY: 15 for fast, 3 for slow motion
SPEED_UP = 2            # How much faster it gets after you eat all 9 numbers
START_LENGTH = 70        # How long the snake is at the start
GROWTH = 50              # Eating number N makes you N x GROWTH longer. TRY: 10

TWO_PLAYERS = False     # TRY: True, then Player 2 steers with W A S D
MIDDLE_WALL = False     # TRY: True to add a wall in the middle

PLAYER1_HEAD = "@"
PLAYER1_BODY = "o"      # TRY: "=" or "*"
PLAYER2_HEAD = "&"
PLAYER2_BODY = "+"
WALL_CHAR = "#"

# ======================================================================
#  The game itself. Read on to see how it works!
# ======================================================================

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)

PLAYER1_KEYS = {curses.KEY_UP: UP, curses.KEY_DOWN: DOWN,
                curses.KEY_LEFT: LEFT, curses.KEY_RIGHT: RIGHT}
PLAYER2_KEYS = {ord("w"): UP, ord("s"): DOWN, ord("a"): LEFT, ord("d"): RIGHT}


def setup_colors():
    if not curses.has_colors():
        return
    curses.start_color()
    try:
        curses.use_default_colors()
        background = -1
    except curses.error:
        background = curses.COLOR_BLACK
    curses.init_pair(1, curses.COLOR_YELLOW, background)   # player 1
    curses.init_pair(2, curses.COLOR_MAGENTA, background)  # player 2
    curses.init_pair(3, curses.COLOR_RED, background)      # walls
    curses.init_pair(4, curses.COLOR_GREEN, background)    # numbers


def color(pair_number):
    if curses.has_colors():
        return curses.color_pair(pair_number)
    return 0


def put(screen, row, col, text, style=0):
    """Draw text on the screen, ignoring errors at the screen's edges."""
    try:
        screen.addstr(row, col, text, style)
    except curses.error:
        pass


def make_walls(height, width):
    """Return a set of (row, col) spots that are walls."""
    walls = set()
    for col in range(width):
        walls.add((1, col))              # row 0 is saved for the score
        walls.add((height - 1, col))
    for row in range(1, height):
        walls.add((row, 0))
        walls.add((row, width - 1))
    if MIDDLE_WALL:
        middle = height // 2
        for col in range(width // 4, width * 3 // 4):
            walls.add((middle, col))
    return walls


def new_snake(row, col, direction):
    """A snake is a list of (row, col) spots. The head is first."""
    body = []
    for i in range(START_LENGTH):
        body.append((row - direction[0] * i, col - direction[1] * i))
    return {"body": body, "direction": direction, "grow": 0, "alive": True}


def place_number(height, width, walls, snakes):
    """Find an empty spot for the next number."""
    while True:
        spot = (random.randint(2, height - 2), random.randint(1, width - 2))
        taken = spot in walls
        for snake in snakes:
            if spot in snake["body"]:
                taken = True
        if not taken:
            return spot


def draw(screen, walls, snakes, number, number_spot, scores):
    screen.erase()
    for row, col in walls:
        put(screen, row, col, WALL_CHAR, color(3))
    put(screen, number_spot[0], number_spot[1], str(number),
        color(4) | curses.A_BOLD)
    looks = [(PLAYER1_HEAD, PLAYER1_BODY), (PLAYER2_HEAD, PLAYER2_BODY)]
    for who, snake in enumerate(snakes):
        head, body = looks[who]
        for i, (row, col) in enumerate(snake["body"]):
            put(screen, row, col, head if i == 0 else body,
                color(who + 1) | curses.A_BOLD)
    status = "Player 1: %d" % scores[0]
    if TWO_PLAYERS:
        status += "     Player 2: %d" % scores[1]
    status += "     (P = pause, Q = quit)"
    put(screen, 0, 1, status, curses.A_BOLD)
    screen.refresh()


def message(screen, lines):
    """Show a message in the middle of the screen and wait for a key."""
    height, width = screen.getmaxyx()
    top = height // 2 - len(lines) // 2
    for i, line in enumerate(lines):
        put(screen, top + i, max(0, (width - len(line)) // 2),
            " " + line + " ", curses.A_REVERSE)
    screen.refresh()
    time.sleep(0.5)
    curses.flushinp()
    screen.nodelay(False)
    key = screen.getch()
    return key


def play_round(screen, scores):
    """Play until someone crashes. Returns False if the player quit."""
    height, width = screen.getmaxyx()
    walls = make_walls(height, width)
    snakes = [new_snake(height // 2 + 3, width // 4, RIGHT)]
    if TWO_PLAYERS:
        snakes.append(new_snake(height // 2 - 3, width * 3 // 4, LEFT))
    number = 1
    number_spot = place_number(height, width, walls, snakes)
    speed = SPEED

    while True:
        draw(screen, walls, snakes, number, number_spot, scores)

        # Read every key pressed since the last move
        screen.nodelay(True)
        time.sleep(1.0 / speed)
        while True:
            key = screen.getch()
            if key == -1:
                break
            if key in (ord("q"), ord("Q")):
                return False
            if key in (ord("p"), ord("P")):
                message(screen, ["PAUSED", "Press any key to keep going"])
                screen.nodelay(True)
            for who, keys in enumerate([PLAYER1_KEYS, PLAYER2_KEYS]):
                if who < len(snakes) and key in keys:
                    new = keys[key]
                    old = snakes[who]["direction"]
                    if (new[0] + old[0], new[1] + old[1]) != (0, 0):
                        snakes[who]["direction"] = new   # no U-turns!

        # Move every snake one step
        for snake in snakes:
            row, col = snake["body"][0]
            d_row, d_col = snake["direction"]
            snake["body"].insert(0, (row + d_row, col + d_col))
            if snake["grow"] > 0:
                snake["grow"] = snake["grow"] - 1
            else:
                snake["body"].pop()          # remove the tail

        # Did anyone eat the number or crash?
        for who, snake in enumerate(snakes):
            head = snake["body"][0]
            if head == number_spot:
                snake["grow"] = snake["grow"] + number * GROWTH
                scores[who] = scores[who] + number * 10
                try:
                    curses.beep()
                except curses.error:
                    pass
                number = number + 1
                if number > 9:               # ate them all: speed up!
                    number = 1
                    speed = speed + SPEED_UP
                number_spot = place_number(height, width, walls, snakes)
            others = []
            for other in snakes:
                others.extend(other["body"][1:] if other is snake else other["body"])
            if head in walls or head in others:
                snake["alive"] = False

        crashed = [who for who, snake in enumerate(snakes) if not snake["alive"]]
        if crashed:
            draw(screen, walls, snakes, number, number_spot, scores)
            names = " and ".join("Player %d" % (who + 1) for who in crashed)
            key = message(screen, [names + " crashed!",
                                   "Press SPACE to play again or Q to quit"])
            return key not in (ord("q"), ord("Q"))


def main(screen):
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    setup_colors()
    screen.keypad(True)
    height, width = screen.getmaxyx()
    if height < 15 or width < 40:
        message(screen, ["The screen is too small for Nibbles.", "Press any key."])
        return
    while True:
        scores = [0, 0]
        if not play_round(screen, scores):
            return


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    except KeyboardInterrupt:
        pass
