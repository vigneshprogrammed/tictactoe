import math

import pygame

BG_COLOR = (252, 232, 177)


def validBoard(board):
    return len(board) == 3 and all(len(row) == 3 for row in board)


def checkBoard(board):
    """Return (winner, (first_cell, last_cell)), or (None, None) if nobody has won."""
    if not validBoard(board):
        raise ValueError("Invalid Tic Tac Toe Board.")

    lines = []
    for i in range(3):
        lines.append([(i, 0), (i, 1), (i, 2)])  # row
        lines.append([(0, i), (1, i), (2, i)])  # column
    lines.append([(0, 0), (1, 1), (2, 2)])      # main diagonal
    lines.append([(0, 2), (1, 1), (2, 0)])      # anti-diagonal

    for line in lines:
        a, b, c = (board[row][col] for row, col in line)
        if a is not None and a == b == c:
            return a, (line[0], line[2])
    return None, None


def boardFull(board):
    return all(cell is not None for row in board for cell in row)


def smoothDraw(window, color, thickness, start, end, speed=1500):
    """Animate a line from start to end. speed is in pixels per second."""
    clock = pygame.time.Clock()
    length = math.dist(start, end)
    travelled = 0

    while travelled < length:
        travelled = min(length, travelled + speed * clock.tick(60) / 1000)
        t = travelled / length
        tip = (start[0] + (end[0] - start[0]) * t,
               start[1] + (end[1] - start[1]) * t)
        pygame.draw.line(window, color, start, tip, thickness)
        pygame.display.update()
        pygame.event.pump()  # keeps the window responsive while animating


def fillColor(window):
    window.fill(BG_COLOR)
