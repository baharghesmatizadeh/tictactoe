
import pygame
import game_functions as gf

pygame.init()

# Window
WIDTH = 600
HEIGHT = 720

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")

clock = pygame.time.Clock()

gf.init_fonts()

# Game settings
board, current_player, game_over, winner, winning_line = gf.reset_game()

player_names = {"X": "", "O": ""}

name_x = ""
name_o = ""

active_input = "X"
state = "menu"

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

                        board, current_player, game_over, winner, winning_line = gf.reset_game()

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

                        board, current_player, game_over, winner, winning_line = gf.reset_game()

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

                        # Ignore spaces between cells
                        if (x - 60) % 164 < 152 and (y - 155) % 164 < 152:

                            index = row * 3 + col

                            if board[index] == "":

                                board[index] = current_player

                                winner, winning_line = gf.check_winner(board)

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

                    board, current_player, game_over, winner, winning_line = gf.reset_game()

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:

                    board, current_player, game_over, winner, winning_line = gf.reset_game()

    # Draw screens
    if state == "menu":

        gf.draw_menu(screen, name_x, name_o, active_input)

    elif state == "game":

        gf.draw_board(
            screen,
            board,
            current_player,
            game_over,
            winner,
            winning_line,
            player_names
        )

    pygame.display.update()

    clock.tick(60)

pygame.quit()
