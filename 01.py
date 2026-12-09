import pygame

pygame.init()
screen=pygame.display.set_mode(size=(600, 600) )
pygame.display.set_caption("Tic Tac Toe")


board = [""] * 9
current_player = "X"
game_over = False

import pygame

pygame.init()

screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Tic Tac Toe")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 100, 220)
RED = (220, 50, 50)

font = pygame.font.Font(None, 100)
message_font = pygame.font.Font(None, 45)

board = [""] * 9
current_player = "X"
game_over = False
message = ""

def draw_board():
    screen.fill(WHITE)

    for i in range(1, 3):
        pygame.draw.line(screen, BLACK, (i * 200, 0), (i * 200, 600), 5)
        pygame.draw.line(screen, BLACK, (0, i * 200), (600, i * 200), 5)

    for i in range(9):
        if board[i] != "":
            row = i // 3
            col = i % 3

            color = BLUE if board[i] == "X" else RED

            text = font.render(board[i], True, color)
            rect = text.get_rect(center=(col * 200 + 100, row * 200 + 100))

            screen.blit(text, rect)

def check_winner():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != "":
            return board[a]

    return None

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:

            x, y = pygame.mouse.get_pos()

            col = x // 200
            row = y // 200

            index = row * 3 + col

            if board[index] == "":
                board[index] = current_player

                winner = check_winner()

                if winner:
                    message = winner + " wins!"
                    game_over = True

                elif "" not in board:
                    message = "Draw!"
                    game_over = True

                else:
                    if current_player == "X":
                        current_player = "O"
                    else:
                        current_player = "X"

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                board = [""] * 9
                current_player = "X"
                game_over = False
                message = ""

    draw_board()

    if game_over:
        text = message_font.render(message + " Press R", True, BLACK)
        screen.blit(text, (180, 20))

    pygame.display.update()

pygame.quit()
