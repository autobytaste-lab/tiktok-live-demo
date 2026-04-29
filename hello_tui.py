#!/usr/bin/env python3
import curses
def main(stdscr):
    curses.start_color()
    curses.init_pair(1, 2, 0)  # Cyan on black
    h, w = stdscr.getmaxyx()
    title = "  ★ Hello World! ★  "
    x = max((w - len(title)) // 2, 0)
    y = h // 2
    stdscr.border('|', '|', '-', '-')
    stdscr.addstr(y, x, title,
        curses.color_pair(1) | curses.A_BOLD)
    hint = " Press 'q' to quit "
    hx = max((w - len(hint)) // 2, 0)
    stdscr.addstr(h - 2, hx, hint, curses.A_DIM)
    stdscr.refresh()
    while stdscr.getch() not in (113, 81, 27):
        pass
if __name__ == "__main__":
    curses.wrapper(main)
