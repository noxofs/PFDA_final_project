import pygame


class Swatch():

    def __init__(self, screen_res):
        self.screen_res = screen_res
    
    def player_input(self):
        self.red = int(input("Give me a red value (0-255): "))
        self.green = int(input("Give me a green value (0-255): "))
        self.blue = int(input("Give me a blue value (0-255): "))

    def draw_square(self, surface):
        player = pygame.Rect(150, 150, 50, 50)
        pygame.draw.rect(surface, (self.red, self.green, self.blue), player)
        


def main():
    pygame.init()
    pygame.display.set_caption("Color Conversion Tool")
    resolution = (1280, 720)
    screen = pygame.display.set_mode(resolution)
    clock = pygame.time.Clock()

    swatch = Swatch(resolution)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((45, 45, 45))
        swatch.draw_square(screen)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()