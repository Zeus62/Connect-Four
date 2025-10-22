import pygame
from board import ROW_COUNT, COLUMN_COUNT, PLAYER_PIECE, AI_PIECE, SQUARE_SIZE


def draw_board(board, screen):
    """Draw the Connect Four board and pieces using pygame."""
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            pygame.draw.rect(screen, (0, 0, 255),
                (c*SQUARE_SIZE, (r+1)*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
            pygame.draw.circle(screen, (0, 0, 0),
                (c*SQUARE_SIZE + SQUARE_SIZE//2, (r+1)*SQUARE_SIZE + SQUARE_SIZE//2), 40)
    for c in range(COLUMN_COUNT):
        for r in range(ROW_COUNT):
            if board[r][c] == PLAYER_PIECE:
                color = (255, 0, 0)
            elif board[r][c] == AI_PIECE:
                color = (255, 255, 0)
            else:
                continue
            pygame.draw.circle(screen, color,
                (c*SQUARE_SIZE + SQUARE_SIZE//2, (r+1)*SQUARE_SIZE + SQUARE_SIZE//2), 40)
    pygame.display.update()

def draw_start_screen(screen, width, height):
    """Draw an enhanced start screen with only the user's name and a modern look."""
    # Gradient background
    for y in range(height):
        color = (
            int(0 + (30-0) * y/height),
            int(0 + (144-0) * y/height),
            int(64 + (255-64) * y/height)
        )
        pygame.draw.line(screen, color, (0, y), (width, y))

    # Title
    title_font = pygame.font.SysFont("bahnschrift", 90, bold=True)
    title = title_font.render("Connect Four", True, (255,255,255))
    screen.blit(title, (width//2 - title.get_width()//2, height//6))

    # User's name (replace with your actual name if desired)
    name_font = pygame.font.SysFont("bahnschrift", 40, bold=True)
    user_name = "Ahmed Esmat"
    name_surf = name_font.render(user_name, True, (255, 215, 0))
    screen.blit(name_surf, (width//2 - name_surf.get_width()//2, height//2.5))

    # Modern Start Button
    btn = pygame.Rect(width//2 - 120, int(height//1.5), 240, 70)
    pygame.draw.rect(screen, (50,205,50), btn, border_radius=20)
    pygame.draw.rect(screen, (34,139,34), btn, 4, border_radius=20)
    btn_font = pygame.font.SysFont("bahnschrift", 48, bold=True)
    label = btn_font.render("START", True, (255,255,255))
    screen.blit(label, (btn.x + btn.width//2 - label.get_width()//2,
                        btn.y + btn.height//2 - label.get_height()//2))

    # Footer
    footer_font = pygame.font.SysFont("bahnschrift", 24)
    footer = footer_font.render("Enjoy the game!", True, (220,220,220))
    screen.blit(footer, (width//2 - footer.get_width()//2, height - 40))

    pygame.display.update()
    return btn
