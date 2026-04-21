import pygame


pygame.init()


DISPLAY_WIDTH , DISPLAY_HEIGHT = 1280,720
display_surface = pygame.display.set_mode((DISPLAY_WIDTH,DISPLAY_HEIGHT))
display_surface.fill("red")
running = True


#Game loop
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    
    pygame.display.update()

pygame.quit()