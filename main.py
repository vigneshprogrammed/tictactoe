import pygame

import logistics

pygame.init()
pygame.display.set_caption("Tic Tac Toe (alias XO)")

win_x, win_y = 600, 600
window = pygame.display.set_mode((win_x, win_y))

col_edges = [90, win_x // 2 - 80, win_x // 2 + 80, win_x - 90]
row_edges = [90, win_y // 2 - 70, win_y // 2 + 70, win_y - 90]

line_points = [((90, row_edges[1]), (win_x - 90, row_edges[1])),
               ((90, row_edges[2]), (win_x - 90, row_edges[2])),
               ((col_edges[1], 90), (col_edges[1], win_y - 90)),
               ((col_edges[2], 90), (col_edges[2], win_y - 90))]

line_colRGB = (245, 187, 27)
x_colRGB = (200, 70, 50)
o_colRGB = (50, 110, 160)
text_colRGB = (80, 60, 20)
line_thickness = 8

font = pygame.font.Font(None, 60)
clock = pygame.time.Clock()


def cellCenter(row, col):
    return ((col_edges[col] + col_edges[col + 1]) // 2,
            (row_edges[row] + row_edges[row + 1]) // 2)


def cellAt(pos):
    x, y = pos
    for row in range(3):
        for col in range(3):
            if (col_edges[col] <= x < col_edges[col + 1]
                    and row_edges[row] <= y < row_edges[row + 1]):
                return row, col
    return None


def showStatus(text):
    window.fill(logistics.BG_COLOR, (0, 0, win_x, 85))
    label = font.render(text, True, text_colRGB)
    window.blit(label, label.get_rect(center=(win_x // 2, 45)))
    pygame.display.update()


def drawMark(mark, row, col):
    cx, cy = cellCenter(row, col)
    if mark == "X":
        logistics.smoothDraw(window, x_colRGB, 12, (cx - 40, cy - 40), (cx + 40, cy + 40), 700)
        logistics.smoothDraw(window, x_colRGB, 12, (cx + 40, cy - 40), (cx - 40, cy + 40), 700)
    else:
        pygame.draw.circle(window, o_colRGB, (cx, cy), 46, 10)
        pygame.display.update()


def newGame():
    logistics.fillColor(window)
    for start, end in line_points:
        logistics.smoothDraw(window, line_colRGB, line_thickness, start, end)
    showStatus("X's turn")
    pygame.event.clear(pygame.MOUSEBUTTONDOWN)
    board = [[None] * 3 for _ in range(3)]
    return board, "X", False


board, player, game_over = newGame()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            board, player, game_over = newGame()

        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if game_over:
                board, player, game_over = newGame()
                continue

            cell = cellAt(event.pos)
            if cell is None:
                continue
            row, col = cell
            if board[row][col] is not None:
                continue

            board[row][col] = player
            drawMark(player, row, col)
            winner, ends = logistics.checkBoard(board)

            if winner:
                logistics.smoothDraw(window, text_colRGB, 10, cellCenter(*ends[0]), cellCenter(*ends[1]))
                showStatus(f"{winner} wins! Click to replay")
                game_over = True
            elif logistics.boardFull(board):
                showStatus("Draw! Click to replay")
                game_over = True
            else:
                player = "O" if player == "X" else "X"
                showStatus(f"{player}'s turn")

    clock.tick(60)

pygame.quit()
