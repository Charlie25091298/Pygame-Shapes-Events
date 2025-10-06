import pygame

HEIGHT = 600
WIDTH = 600 
TITLE = "Shapes and Events"

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

class Circle() :
    def __init__(self,r,c,x,y) :
        self.radius = r 
        self.color = c
        self.x = x
        self.y = y
    def draw(self) :
        pygame.draw.circle(screen,self.radius,(self.x,self.y),self.radius)


circle = Circle(30,"purple",200,200)

run = True
while run == True :
    screen.fill("black")
    circle.draw()
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN :
            circle.radius += 10
        if event.type == pygame.MOUSEBUTTONUP :
            circle.radius -= 10   
    pygame.display.update()        



