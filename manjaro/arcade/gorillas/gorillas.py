#!/usr/bin/env python3
"""
GORILLAS - a terminal remake of the classic QBasic game.

Two gorillas stand on top of a city skyline and take turns throwing
exploding bananas at each other. Type an angle and a speed, then
watch the banana fly. Hit the other gorilla to score a point!

Run it with:    python3 gorillas.py
Quit any time:  type q at a prompt (or press Ctrl-C)

Uses only Python's built-in modules, so there is nothing to install.
"""

import curses
import math
import random
import time

# ======================================================================
#  TINKER ZONE!  Change these values, save, and run the game again.
# ======================================================================

PLAYER1_NAME = "person"
PLAYER2_NAME = "Player 2"
POINTS_TO_WIN = 3

GRAVITY = 9.8         # Earth is 9.8. TRY: the Moon is 1.6, Jupiter is 24.8
MAX_WIND = 10          # How strong the wind can get. TRY: 0 for calm, 10 for a hurricane
EXPLOSION_SIZE = 100
    # How big a hole a banana makes. TRY: 5
SPEED_SCALE = 0.4     # Turns the speed you type into screen speed. Bigger = flies farther

BANANA_FRAMES = "(^)v"  # The banana "spins" through these characters. TRY: "@" or "<^>v"
LEAVE_TRAIL = False     # TRY: True to leave dots showing the banana's path
TRAIL_CHAR = "."
BUILDING_CHAR = "#"     # TRY: "%" or "@"
WINDOW_CHAR = ":"

MIN_BUILDING_WIDTH = 6
MAX_BUILDING_WIDTH = 12
MIN_BUILDING_HEIGHT = 3
MAX_BUILDING_HEIGHT_PERCENT = 60  # Tallest building, as a percent of the screen height

FRAME_DELAY = 0.02    # Real seconds between animation frames. Bigger = slow motion
TIME_STEP = 0.02      # Game-time that passes each frame

# The gorilla is drawn from these 3 lines of text. TRY: design your own!
# (Keep each line 3 characters wide. A backslash is typed as "\\".)
GORILLA = [" O ",
           "/|\\",
           "/ \\"]
GORILLA_DANCE = ["\\O/",
                 " | ",
                 "/ \\"]

# ======================================================================
#  The game itself. Read on to see how it works!
# ======================================================================

SKY = 0            # In the city grid, 0 means empty sky. Any other number
                   # is the color of a building.
CHAR_ASPECT = 0.5  # Letters on screen are about twice as tall as they are
                   # wide, so up-and-down motion is squished by half.
GORILLA_COLOR = 4
EXPLOSION_COLOR = 5
WIND_COLOR = 6


def setup_colors():
    """Create the color pairs (text color + background) the game uses."""
    if not curses.has_colors():
        return
    curses.start_color()
    try:
        curses.use_default_colors()
        background = -1          # -1 means "whatever the terminal uses"
    except curses.error:
        background = curses.COLOR_BLACK
    curses.init_pair(1, curses.COLOR_RED, background)     # building
    curses.init_pair(2, curses.COLOR_CYAN, background)    # building
    curses.init_pair(3, curses.COLOR_WHITE, background)   # building
    curses.init_pair(GORILLA_COLOR, curses.COLOR_YELLOW, background)
    curses.init_pair(EXPLOSION_COLOR, curses.COLOR_RED, background)
    curses.init_pair(WIND_COLOR, curses.COLOR_GREEN, background)


def color(pair_number):
    """Return a color to draw with (or plain text if there are no colors)."""
    if curses.has_colors():
        return curses.color_pair(pair_number)
    return 0


def put(screen, row, col, text, style=0):
    """Draw text on the screen, ignoring errors at the screen's edges."""
    try:
        screen.addstr(row, col, text, style)
    except curses.error:
        pass


def make_city(screen_width, screen_height):
    """Build a random skyline. Returns the grid and a list of buildings."""
    grid = [[SKY] * screen_width for _ in range(screen_height)]
    buildings = []
    ground = screen_height - 2   # The bottom row is saved for the scoreboard.
    tallest = max(MIN_BUILDING_HEIGHT + 1,
                  screen_height * MAX_BUILDING_HEIGHT_PERCENT // 100)

    x = 0
    while x < screen_width:
        width = random.randint(MIN_BUILDING_WIDTH, MAX_BUILDING_WIDTH)
        width = min(width, screen_width - x)
        height = random.randint(MIN_BUILDING_HEIGHT, tallest)
        top = ground - height + 1
        paint = random.randint(1, 3)
        for row in range(top, ground + 1):
            for col in range(x, x + width):
                grid[row][col] = paint
        buildings.append((x, width, top))
        x = x + width + 1        # +1 leaves a narrow alley between buildings
    return grid, buildings


def new_round(screen_width, screen_height, names, scores):
    """Set up a fresh city, place the gorillas, and pick a wind."""
    grid, buildings = make_city(screen_width, screen_height)
    gorillas = []
    for building in (buildings[1], buildings[-2]):
        left, width, top = building
        gorilla_x = left + width // 2 - 1    # stand in the middle of the roof
        gorilla_y = top - len(GORILLA)       # feet touch the roof
        gorillas.append((gorilla_x, gorilla_y))
    wind = random.uniform(-MAX_WIND, MAX_WIND)
    return {"grid": grid, "gorillas": gorillas, "wind": wind,
            "names": names, "scores": scores}


def wind_arrow(wind):
    """Turn the wind number into an arrow like ---> or <--."""
    length = int(round(abs(wind) * 2))
    if length == 0:
        return "calm"
    if wind > 0:
        return "-" * length + ">"
    return "<" + "-" * length


def draw_scene(screen, game, poses=None):
    """Draw the city, the gorillas, and the scoreboard."""
    if poses is None:
        poses = [GORILLA, GORILLA]
    screen.erase()
    height, width = screen.getmaxyx()

    # The buildings
    for row in range(height):
        for col in range(width):
            paint = game["grid"][row][col]
            if paint != SKY:
                if col % 3 == 1 and row % 2 == 0:
                    char = WINDOW_CHAR
                else:
                    char = BUILDING_CHAR
                put(screen, row, col, char, color(paint))

    # The gorillas
    for who in (0, 1):
        if poses[who] is None:
            continue
        gorilla_x, gorilla_y = game["gorillas"][who]
        for line_number, line in enumerate(poses[who]):
            put(screen, gorilla_y + line_number, gorilla_x, line,
                color(GORILLA_COLOR) | curses.A_BOLD)

    # The scoreboard along the bottom
    names, scores = game["names"], game["scores"]
    left_text = "%s: %d" % (names[0], scores[0])
    right_text = "%s: %d" % (names[1], scores[1])
    wind_text = "Wind: " + wind_arrow(game["wind"])
    put(screen, height - 1, 1, left_text, curses.A_BOLD)
    put(screen, height - 1, (width - len(wind_text)) // 2, wind_text,
        color(WIND_COLOR))
    put(screen, height - 1, width - len(right_text) - 2, right_text,
        curses.A_BOLD)
    screen.refresh()


def ask_number(screen, prompt, lowest, highest):
    """Ask the player to type a number. Returns None if they type q."""
    while True:
        screen.move(0, 0)
        screen.clrtoeol()
        put(screen, 0, 0, prompt)
        curses.echo()
        try:
            curses.curs_set(1)
        except curses.error:
            pass
        typed = screen.getstr(0, len(prompt), 5)
        curses.noecho()
        try:
            curses.curs_set(0)
        except curses.error:
            pass

        text = typed.decode("ascii", "ignore").strip()
        if text.lower() == "q":
            return None
        try:
            number = float(text)
        except ValueError:
            continue                 # not a number, so ask again
        if lowest <= number <= highest:
            return number


def hits_gorilla(game, who, col, row):
    """Is the spot (col, row) inside gorilla number `who`?"""
    gorilla_x, gorilla_y = game["gorillas"][who]
    return (gorilla_x <= col < gorilla_x + 3 and
            gorilla_y <= row < gorilla_y + len(GORILLA))


def explode(screen, game, row, col, radius):
    """Show a flash and blow a round hole in the city."""
    height, width = screen.getmaxyx()
    cells = []
    for dy in range(-radius, radius + 1):
        for dx in range(-radius * 2, radius * 2 + 1):
            # dx is halved because letters are twice as tall as they are wide
            if (dx / 2.0) ** 2 + dy ** 2 <= radius ** 2:
                y, x = row + dy, col + dx
                if 0 <= y < height - 1 and 0 <= x < width:
                    cells.append((y, x))

    for y, x in cells:
        put(screen, y, x, "*", color(EXPLOSION_COLOR) | curses.A_BOLD)
    screen.refresh()
    try:
        curses.beep()
    except curses.error:
        pass
    time.sleep(0.3)

    for y, x in cells:
        game["grid"][y][x] = SKY


def throw_banana(screen, game, player, angle, speed):
    """Animate one throw. Returns the number of the gorilla that got hit,
    or None if the banana missed."""
    height, width = screen.getmaxyx()
    gorilla_x, gorilla_y = game["gorillas"][player]

    # Player 1 throws to the right, Player 2 throws to the left.
    if player == 0:
        start_x, direction = gorilla_x + 3, 1
    else:
        start_x, direction = gorilla_x - 1, -1
    start_y = gorilla_y - 1

    # Split the throw into sideways speed and upward speed (trigonometry!)
    radians = math.radians(angle)
    speed_x = speed * SPEED_SCALE * math.cos(radians) * direction
    speed_y = -speed * SPEED_SCALE * math.sin(radians) * CHAR_ASPECT

    t = 0.0
    frame = 0
    last_spot = None
    while True:
        t = t + TIME_STEP
        # The physics: wind pushes sideways, gravity pulls down.
        x = start_x + speed_x * t + 0.5 * game["wind"] * t * t
        y = start_y + speed_y * t + 0.5 * GRAVITY * CHAR_ASPECT * t * t
        col, row = int(round(x)), int(round(y))

        # Erase the banana from where it was last frame
        if last_spot is not None:
            old_row, old_col = last_spot
            if LEAVE_TRAIL:
                put(screen, old_row, old_col, TRAIL_CHAR)
            else:
                put(screen, old_row, old_col, " ")
            last_spot = None

        # Flew off the side or into the street? That's a miss.
        if col < 0 or col >= width or row >= height - 1:
            return None

        # Above the top of the screen: still flying, just can't see it.
        if row >= 0:
            for who in (0, 1):
                if who == player and t < 0.3:
                    continue     # don't bonk yourself the moment you throw
                if hits_gorilla(game, who, col, row):
                    return who
            if game["grid"][row][col] != SKY:
                explode(screen, game, row, col, EXPLOSION_SIZE)
                return None
            banana = BANANA_FRAMES[frame % len(BANANA_FRAMES)]
            put(screen, row, col, banana, color(GORILLA_COLOR) | curses.A_BOLD)
            last_spot = (row, col)

        frame = frame + 1
        screen.refresh()
        time.sleep(FRAME_DELAY)


def celebrate(screen, game, winner, loser):
    """Blow up the gorilla that got hit and make the winner dance."""
    loser_x, loser_y = game["gorillas"][loser]
    explode(screen, game, loser_y + 1, loser_x + 1, EXPLOSION_SIZE + 2)
    for step in range(6):
        poses = [None, None]
        if step % 2 == 0:
            poses[winner] = GORILLA_DANCE
        else:
            poses[winner] = GORILLA
        draw_scene(screen, game, poses)
        put(screen, 0, 0, "%s scores!" % game["names"][winner], curses.A_BOLD)
        screen.refresh()
        time.sleep(0.4)


def show_message(screen, lines):
    """Show some lines of text in the middle of the screen, then wait for a key."""
    screen.erase()
    height, width = screen.getmaxyx()
    top = height // 2 - len(lines) // 2
    for number, line in enumerate(lines):
        put(screen, top + number, max(0, (width - len(line)) // 2), line,
            curses.A_BOLD)
    screen.refresh()
    curses.flushinp()
    screen.getch()


def play(screen):
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    setup_colors()

    height, width = screen.getmaxyx()
    if width < 60 or height < 20:
        show_message(screen, ["The screen is too small for Gorillas.",
                              "It needs at least 60 x 20. Press any key."])
        return

    show_message(screen, ["G O R I L L A S",
                          "",
                          "Take turns throwing exploding bananas.",
                          "Angle: 0 = straight across, 90 = straight up.",
                          "Speed: try something around 50.",
                          "First to %d points wins. Type q to quit." % POINTS_TO_WIN,
                          "",
                          "Press any key to start."])

    names = [PLAYER1_NAME, PLAYER2_NAME]
    scores = [0, 0]
    player = 0
    while max(scores) < POINTS_TO_WIN:
        game = new_round(width, height, names, scores)
        round_over = False
        while not round_over:
            draw_scene(screen, game)
            angle = ask_number(screen, names[player] + " - angle (0-90): ", 0, 90)
            if angle is None:
                return
            speed = ask_number(screen, names[player] + " - speed (0-200): ", 0, 200)
            if speed is None:
                return

            hit = throw_banana(screen, game, player, angle, speed)
            if hit is not None:
                winner = 1 - hit         # hitting yourself scores for the other player!
                scores[winner] = scores[winner] + 1
                celebrate(screen, game, winner, hit)
                round_over = True
            player = 1 - player          # switch turns: 0 becomes 1, 1 becomes 0

    champion = names[0] if scores[0] > scores[1] else names[1]
    show_message(screen, ["GAME OVER",
                          "",
                          "%s wins %d to %d!" % (champion, max(scores), min(scores)),
                          "",
                          "Press any key."])


if __name__ == "__main__":
    try:
        curses.wrapper(play)
    except KeyboardInterrupt:
        pass
