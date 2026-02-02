import pygame

# initialize pygame
pygame.init()

# set up display window
screen = pygame.display.set_mode((450, 550))

# creating a loop
done = False
while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True

    pygame.display.flip()

pygame.quit()
