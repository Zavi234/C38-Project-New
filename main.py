import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Photo Frame")

screen.fill((255,255,255))

pygame.draw.rect(screen, (0,0,0), (50,50,700,500),10)
pygame.draw.rect(screen, (128, 0, 128), (70,70,660,460))

pygame.draw.circle(screen, (255, 255, 0), (80, 80), 30)
pygame.draw.circle(screen, (255, 255, 0), (720, 80), 30)
pygame.draw.circle(screen, (255, 255, 0), (80, 520), 30)
pygame.draw.circle(screen, (255, 255, 0), (720, 520), 30)

pygame.display.update()
running = True

while running:
    for e in pygame.event.get():
        print(e)
        if e.type == pygame.QUIT:
            running = False

pygame.quit()