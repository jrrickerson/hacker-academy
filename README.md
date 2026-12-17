# Hacker Academy

Code written by students in Hacker Academy at the class laptops.

## Where's my code?

Find the computer you used, then your username:

| Computer | Username folder |
|---|---|
| The laptop with the graphical desktop (Manjaro) | [`manjaro/anakins`](manjaro/anakins) |
| The older command-line laptop (Debian 32-bit) | [`debian-32bit/ivysable`](debian-32bit/ivysable) |
| The command-line desktop computer (Debian) | [`debian/henry`](debian/henry) |

Inside you'll find what was saved in that login: Python programs, Pico code,
the arcade games you changed, and save files from Bash Crawl and Colossal Cave Adventure.

## How to get it

- **Read it:** click into a folder, then click any file.
- **Download everything:** click the green **Code** button, then **Download ZIP**.

You don't need a GitHub account for either one.

## Keep running it at home

### Python programs

Get Python from [python.org](https://www.python.org). Linux and Mac usually have it already:
type `python3`. Then run a program from a terminal in its folder:

```
python3 my_program.py
```

No computer? Paste your code into [python-playground.com](https://python-playground.com/) in any web browser.
(The arcade games need a real terminal, so they won't work there.)

### The arcade games

The arcade from class is here: **[github.com/jrrickerson/retro-arcade](https://github.com/jrrickerson/retro-arcade)**.
On a Linux computer, download it and run `sudo python3 setup_arcade.py` once, then type `arcade` to play.

Your own changed versions of **Gorillas** and **Nibbles** run by themselves, with no setup:
`python3 gorillas.py`. On Windows, run `pip install windows-curses` first.
The other animations need one extra module: `pip install bext`.

### Pico code

The Pico programs (like `blink.py`) run on a Raspberry Pi Pico with MicroPython.
Downloads and guides: [micropython.org](https://micropython.org).

### Bash Crawl

- **Play online:** [Bash Crawl on mybinder](https://mybinder.org/v2/gl/slackermedia%2Fbashcrawl/HEAD).
  Wait up to a minute, click **Terminal**, then type `cd entrance` and `cat scroll`.
- **Download it:** [gitlab.com/slackermedia/bashcrawl](https://gitlab.com/slackermedia/bashcrawl)
  to play on any Linux or Mac computer.

## Keep learning

See the **[Hacker Academy Learning Resources handout](learning-resources.pdf)** (PDF, 2 pages) for more links:
Python, Linux, microcontrollers, parts, soldering, and text adventure games.
