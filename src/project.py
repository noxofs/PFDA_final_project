import pygame


class Swatch():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def draw_square(self, surface, user_color):
        square = pygame.Rect(800, 80, 300, 300)
        pygame.draw.rect(surface, user_color, square)   


class Conversion():

    def __init__(self, screen):
        self.screen = screen

    def draw_text(self, text, font, text_color=(36, 36, 36), x=200, y=200):
        text_on_screen = font.render(text, True, text_color)
        self.screen.blit(text_on_screen, (x, y))


def main():
    pygame.init()
    pygame.display.set_caption("Color Conversion Tool")
    resolution = (1280, 720)
    screen = pygame.display.set_mode(resolution)
    clock = pygame.time.Clock()
    color = input("Give me a hex code (ex. #FFFFFF): ")
    text_font = pygame.font.SysFont("Arial", 50)

    swatch = Swatch(resolution)
    conversion = Conversion(resolution)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((45, 45, 45))
        swatch.draw_square(screen, color)
        conversion.draw_text("placeholder", text_font)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()