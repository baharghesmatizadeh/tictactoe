
import pygame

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
def init_fonts():
    global title_font, font, small_font, mark_font

    title_font = pygame.font.Font(None, 65)
    font = pygame.font.Font(None, 40)
    small_font = pygame.font.Font(None, 28)
    mark_font = pygame.font.Font(None, 100)


def draw_text(screen, text, font, color, x, y):
    image = font.render(text, True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)


def draw_button(screen, text, x, y, width, height, color):
    pygame.draw.rect(
        screen, color,
        (x, y, width, height),
        border_radius=15
    )

    draw_text(
        screen, text, small_font, WHITE,
        x + width // 2, y + height // 2
    )


# Menu screen
def draw_menu(screen, name_x, name_o, active_input):

    screen.fill(BG)

    draw_text(
        screen, "TIC TAC TOE",
        title_font, PURPLE, 300, 100
    )

    draw_text(
        screen, "A game for two players",
        small_font, GRAY, 300, 145
    )

    # Player X
    draw_text(screen, "PLAYER X", font, PURPLE, 300, 235)

    color_x = PURPLE if active_input == "X" else CELL

    pygame.draw.rect(
        screen, color_x,
        (80, 260, 440, 60),
        border_radius=15,
        width=3
    )

    draw_text(
        screen,
        name_x if name_x else "Enter player 1 name",
        small_font,
        WHITE if name_x else GRAY,
        300, 290
    )

    # Player O
    draw_text(screen, "PLAYER O", font, PINK, 300, 380)

    color_o = PINK if active_input == "O" else CELL

    pygame.draw.rect(
        screen, color_o,
        (80, 405, 440, 60),
        border_radius=15,
        width=3
    )

    draw_text(
        screen,
        name_o if name_o else "Enter player 2 name",
        small_font,
        WHITE if name_o else GRAY,
        300, 435
    )

    draw_button(
        screen, "START GAME",
        175, 530, 250, 60, PURPLE
    )

    draw_text(
        screen, "Click a box and type your name",
        small_font, GRAY, 300, 640
    )


# Game screen
def draw_board(screen, board, current_player,
               game_over, winner, winning_line,
               player_names):

    screen.fill(BG)

    draw_text(
        screen, "TIC TAC TOE",
        title_font, PURPLE, 300, 45
    )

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

    draw_text(
        screen, status, font, color, 300, 102
    )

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
                screen, "X", mark_font,
                PURPLE, x + 76, y + 76
            )

        elif board[i] == "O":

            draw_text(
                screen, "O", mark_font,
                PINK, x + 76, y + 76
            )

    draw_button(
        screen, "PLAY AGAIN",
        175, 665, 250, 40, PURPLE
    )


# Check winner
def check_winner(board):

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
            return board[a], (a, b, c)

    return None, None


# Reset game
def reset_game():

    board = [""] * 9
    current_player = "X"
    game_over = False
    winner = None
    winning_line = None

    return board, current_player, game_over, winner, winning_line
