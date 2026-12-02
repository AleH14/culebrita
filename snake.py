import curses
import random


def main(scr):
    curses.curs_set(0)
    scr.timeout(100)
    h, w = scr.getmaxyx()
    snake = [(h // 2, w // 2 - i) for i in range(3)]
    direction = curses.KEY_RIGHT
    moves = {
        curses.KEY_UP: (-1, 0),
        curses.KEY_DOWN: (1, 0),
        curses.KEY_LEFT: (0, -1),
        curses.KEY_RIGHT: (0, 1),
    }
    opposite = {
        curses.KEY_UP: curses.KEY_DOWN,
        curses.KEY_DOWN: curses.KEY_UP,
        curses.KEY_LEFT: curses.KEY_RIGHT,
        curses.KEY_RIGHT: curses.KEY_LEFT,
    }

    def new_food():
        while True:
            f = (random.randint(1, h - 2), random.randint(1, w - 2))
            if f not in snake:
                return f

    food = new_food()
    score = 0

    while True:
        key = scr.getch()
        if key == ord("q"):
            break
        if key in moves and key != opposite[direction]:
            direction = key

        dy, dx = moves[direction]
        head = (snake[0][0] + dy, snake[0][1] + dx)
        if head[0] in (0, h - 1) or head[1] in (0, w - 1) or head in snake:
            break
        snake.insert(0, head)
        if head == food:
            score += 1
            food = new_food()
        else:
            snake.pop()

        scr.clear()
        scr.border()
        scr.addstr(0, 2, f" Puntos: {score} ")
        scr.addch(food[0], food[1], "*")
        for y, x in snake:
            scr.addch(y, x, "#")
        scr.refresh()

    scr.timeout(-1)
    msg = f"Fin del juego. Puntos: {score}. Pulsa una tecla."
    scr.addstr(h // 2, max(0, (w - len(msg)) // 2), msg[: w - 1])
    scr.getch()


if __name__ == "__main__":
    curses.wrapper(main)
