import pygame


class Swatch():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def draw_square(self, surface):
        square = pygame.Rect(960, 150, 200, 200)
        user_color = input("Give me a hex code (ex. #FFFFFF): ")
        pygame.draw.rect(surface, user_color, square)   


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