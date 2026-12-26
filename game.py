import pygame

pygame.init()

screen = pygame.display.set_mode((256,240))



active = True 

scale = 1.0/16
pX = 30
pY = 30

player = pygame.image.load("graphics/test.png").convert()
player = pygame.transform.scale_by(player,scale)

while active:
    screen.blit(player, (pX,pY))
    for event in pygame.event.get():
        if(event.type == pygame.QUIT):
            active = False
        
        if(event.type == pygame.MOUSEBUTTONDOWN):
            print("clicked")

    pygame.display.flip()

    
        




#upon reaching the end of the loop pygame instantly closes
pygame.quit()