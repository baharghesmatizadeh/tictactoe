
import pygame

pygame.init()

# Window
WIDTH = 600
HEIGHT = 720

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

clock = pygame.time.Clock()

# Colors
BG = (24, 22, 38)
CARD = (39, 36, 57)
CELL = (49, 45, 69)
WHITE = (245, 242, 255)
PURPLE = (180, 140, 255)
PINK = (255, 130, 190)
GRAY = (160, 155, 180)
GREEN = (130, 220, 180)

# Fonts
title_font = pygame.font.Font(None, 65)
font = pygame.font.Font(None, 40)
small_font = pygame.font.Font(None, 28)
mark_font = pygame.font.Font(None, 100)

# Game settings
board = [""] * 9
current_player = "X"
game_over = False
winner = None
winning_line = None

player_names = {"X": "", "O": ""}

state = "menu"

name_x = ""
name_o = ""
active_input = "X"


def draw_text(text, font, color, x, y):
    image = font.render(text, True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)


def draw_button(text, x, y, width, height, color):
    pygame.draw.rect(
        screen, color,
        (x, y, width, height),
        border_radius=15
    )

    draw_text(
        text, small_font, WHITE,
        x + width // 2, y + height // 2
    )


def draw_menu():
    screen.fill(BG)

    draw_text("TIC TAC TOE", title_font, PURPLE, 300, 100)

    draw_text(
        "A game for two players",
        small_font, GRAY, 300, 145
    )

    # Player X
    draw_text("PLAYER X", font, PURPLE, 300, 235)

    color_x = PURPLE if active_input == "X" else CELL

    pygame.draw.rect(
        screen, color_x,
        (80, 260, 440, 60),
        border_radius=15,
        width=3
    )

    draw_text(
        name_x if name_x else "Enter player 1 name",
        small_font,
        WHITE if name_x else GRAY,
        300, 290
    )

    # Player O
    draw_text("PLAYER O", font, PINK, 300, 380)

    color_o = PINK if active_input == "O" else CELL

    pygame.draw.rect(
        screen, color_o,
        (80, 405, 440, 60),
        border_radius=15,
        width=3
    )

    draw_text(
        name_o if name_o else "Enter player 2 name",
        small_font,
        WHITE if name_o else GRAY,
        300, 435
    )

    draw_button("START GAME", 175, 530, 250, 60, PURPLE)

    draw_text(
        "Click a box and type your name",
        small_font, GRAY, 300, 640
    )


def draw_board():
    screen.fill(BG)

    draw_text("TIC TAC TOE", title_font, PURPLE, 300, 45)

    # Game status
    if game_over:
        if winner:
            status = player_names[winner] + " WINS!"
            color = GREEN if winner == "X" else PINK
        else:
            status = "IT'S A DRAW!"
            color = PURPLE
    else:
        status = player_names[current_player] + "'s turn"
        color = PURPLE if current_player == "X" else PINK

    pygame.draw.rect(
        screen, CARD,
        (60, 75, 480, 55),
        border_radius=15
    )

    draw_text(status, font, color, 300, 102)

    # Draw cells
    for i in range(9):

        row = i // 3
        col = i % 3

        x = 60 + col * 164
        y = 155 + row * 164

        cell_color = CELL

        if winning_line and i in winning_line:
            cell_color = (75, 85, 90)

        pygame.draw.rect(
            screen, cell_color,
            (x, y, 152, 152),
            border_radius=20
        )

        if board[i] == "X":
            draw_text(
                "X", mark_font, PURPLE,
                x + 76, y + 76
            )

        elif board[i] == "O":
            draw_text(
                "O", mark_font, PINK,
                x + 76, y + 76
            )

    # Restart button
    draw_button(
        "PLAY AGAIN", 175, 665, 250, 40, PURPLE
    )


def check_winner():

    global winning_line

    wins = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),

        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),

        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in wins:

        if board[a] == board[b] == board[c] and board[a] != "":
            winning_line = (a, b, c)
            return board[a]

    return None


def reset_game():

    global board, current_player
    global game_over, winner, winning_line

    board = [""] * 9
    current_player = "X"
    game_over = False
    winner = None
    winning_line = None


running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # MENU
        if state == "menu":

            if event.type == pygame.MOUSEBUTTONDOWN:

                x, y = event.pos

                if 80 <= x <= 520 and 260 <= y <= 320:
                    active_input = "X"

                elif 80 <= x <= 520 and 405 <= y <= 465:
                    active_input = "O"

                elif 175 <= x <= 425 and 530 <= y <= 590:

                    if name_x.strip() and name_o.strip():

                        player_names["X"] = name_x.strip()
                        player_names["O"] = name_o.strip()

                        reset_game()
                        state = "game"

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_BACKSPACE:

                    if active_input == "X":
                        name_x = name_x[:-1]
                    else:
                        name_o = name_o[:-1]

                elif event.key == pygame.K_TAB:

                    if active_input == "X":
                        active_input = "O"
                    else:
                        active_input = "X"

                elif event.key == pygame.K_RETURN:

                    if name_x.strip() and name_o.strip():

                        player_names["X"] = name_x.strip()
                        player_names["O"] = name_o.strip()

                        reset_game()
                        state = "game"

                elif event.unicode.isprintable():

                    if active_input == "X" and len(name_x) < 16:
                        name_x += event.unicode

                    elif active_input == "O" and len(name_o) < 16:
                        name_o += event.unicode

        # GAME
        elif state == "game":

            if event.type == pygame.MOUSEBUTTONDOWN:

                x, y = event.pos

                if not game_over:

                    if 60 <= x < 552 and 155 <= y < 647:

                        col = (x - 60) // 164
                        row = (y - 155) // 164

                        index = row * 3 + col

                        if board[index] == "":

                            board[index] = current_player

                            winner = check_winner()

                            if winner:
                                game_over = True

                            elif "" not in board:
                                game_over = True

                            else:
                                if current_player == "X":
                                    current_player = "O"
                                else:
                                    current_player = "X"

                # Play again
                if 175 <= x <= 425 and 665 <= y <= 705:
                    reset_game()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    reset_game()

    # Draw
    if state == "menu":
        draw_menu()

    elif state == "game":
        draw_board()

    pygame.display.update()

    clock.tick(60)

pygame.quit()
