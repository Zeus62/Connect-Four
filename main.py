import sys
import random
import pygame
from board import create_board, ROW_COUNT, COLUMN_COUNT, PLAYER, AI, PLAYER_PIECE, AI_PIECE, SQUARE_SIZE, get_next_open_row, is_valid_location, drop_piece, winning_move
from ai import minimax, MAX_DEPTH
from ui import draw_board, draw_start_screen

pygame.init()
width = COLUMN_COUNT * SQUARE_SIZE
height = (ROW_COUNT + 1) * SQUARE_SIZE
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Connect Four")
myfont = pygame.font.SysFont("monospace", 75)

grid = create_board()
game_over = False
game_started = False
turn = random.randint(PLAYER, AI)

# Draw the start screen and wait for the user to start the game
start_btn = draw_start_screen(screen, width, height)
while not game_started:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN and start_btn.collidepoint(e.pos):
            game_started = True
            draw_board(grid, screen)

# Main game loop
while not game_over:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            sys.exit()
        if turn == PLAYER:
            if e.type == pygame.MOUSEMOTION:
                pygame.draw.rect(screen, (0,0,0), (0,0,width,SQUARE_SIZE))
                posx = e.pos[0]
                pygame.draw.circle(screen, (255,0,0), (posx, SQUARE_SIZE//2), 40)
                pygame.display.update()
            if e.type == pygame.MOUSEBUTTONDOWN:
                pygame.draw.rect(screen, (0,0,0), (0,0,width,SQUARE_SIZE))
                col = e.pos[0] // SQUARE_SIZE
                if is_valid_location(grid, col):
                    row = get_next_open_row(grid, col)
                    drop_piece(grid, row, col, PLAYER_PIECE)
                    if winning_move(grid, PLAYER_PIECE):
                        label = myfont.render("Player wins!", True, (255,0,0))
                        screen.blit(label, (40,10))
                        game_over = True
                    turn = AI
                    draw_board(grid, screen)
        else:
            col, _ = minimax(grid, MAX_DEPTH, -float('inf'), float('inf'), True)
            if col is not None and is_valid_location(grid, col):
                pygame.time.wait(500)
                row = get_next_open_row(grid, col)
                drop_piece(grid, row, col, AI_PIECE)
                if winning_move(grid, AI_PIECE):
                    label = myfont.render("Computer wins!", True, (255,255,0))
                    screen.blit(label, (40,10))
                    game_over = True
                draw_board(grid, screen)
                turn = PLAYER
    if game_over:
        pygame.display.update()
        pygame.time.wait(3000)
