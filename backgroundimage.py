import pygame

# Initialize pygame
pygame.init()

# Set up display window
SCREEN_WIDTH, SCREEN_HEIGHT = 400, 400
display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Adding Background and Images")

# Load and scale images
bg = pygame.transform.scale(
    pygame.image.load("bg_flower.jpeg").convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT)
)

penguin_image = pygame.transform.scale(
    pygame.image.load("penguin.jpeg").convert_alpha(),
    (100, 100)
)

# Get rectangles for positioning
penguin_rect = penguin_image.get_rect(
    center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30)
)

# Initialize font and text
font = pygame.font.Font(None, 32)
text = font.render("Hello, Penguin!", True, pygame.Color("blue"))
text_rect = text.get_rect(
    center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30)
)

def game_loop():
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Draw everything
        display_surface.blit(bg, (0, 0))
        display_surface.blit(penguin_image, penguin_rect)
        display_surface.blit(text, text_rect)

        pygame.display.update()
        clock.tick(30)

    pygame.quit()

if __name__ == "__main__":
    game_loop()
