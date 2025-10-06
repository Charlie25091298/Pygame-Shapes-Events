import pygame

HEIGHT = 600
WIDTH = 600
TITLE = "Pygame Shapes"

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

run = True
while run == True :
    screen.fill("black")
    rect1 = pygame.Rect((200,130), (50,70))
    pygame.draw.rect(screen,"red",rect1)
    pygame.draw.circle(screen,"blue",(300,300),30)
    pygame.draw.line(screen,"green",(450,450), (300,450))
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False
    pygame.display.update()


