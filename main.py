import pygame

pygame.init()

window = pygame.display.set_mode((800, 640))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()