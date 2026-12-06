import pygame


class Swatch():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def draw_square(self, surface, user_color):
        square = pygame.Rect(800, 80, 300, 300)
        pygame.draw.rect(surface, user_color, square)   


class Conversion():

    def __init__(self, text, font, text_color=(36, 36, 36), x=200, y=200):
        self.text = text
        self.font = font
        self.tcolor = text_color
        self.xpos = x
        self.ypos = y

    def draw_text(self):
        print("Placeholder")


def main():
    pygame.init()
    pygame.display.set_caption("Color Conversion Tool")
    resolution = (1280, 720)
    screen = pygame.display.set_mode(resolution)
    clock = pygame.time.Clock()
    color = input("Give me a hex code (ex. #FFFFFF): ")

    swatch = Swatch(resolution)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((45, 45, 45))
        swatch.draw_square(screen, color)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()