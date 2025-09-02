import pygame
import sys

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Add Sprites Project")

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

# Clock for FPS
clock = pygame.time.Clock()

# Sprite class
class RectangleSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, x, y):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

    def move(self, dx=0, dy=0):
        self.rect.x += dx
        self.rect.y += dy
        # Keep within screen
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > WIDTH:
            self.rect.right = WIDTH
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > HEIGHT:
            self.rect.bottom = HEIGHT

# Create sprites
player = RectangleSprite(BLUE, 60, 60, 100, 100)
enemy = RectangleSprite(RED, 80, 80, 400, 300)

# Group sprites
all_sprites = pygame.sprite.Group()
all_sprites.add(player)
all_sprites.add(enemy)

# Main game loop
def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Keys pressed
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP]:
            player.move(dy=-5)
        if keys[pygame.K_DOWN]:
            player.move(dy=5)
        if keys[pygame.K_LEFT]:
            player.move(dx=-5)
        if keys[pygame.K_RIGHT]:
            player.move(dx=5)

        # Drawing
        screen.fill(WHITE)
        all_sprites.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
