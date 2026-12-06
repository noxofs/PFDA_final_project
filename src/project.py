import pygame


class Swatch():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def draw_square(self, surface, user_color):
        square = pygame.Rect(550, 210, 300, 300)
        pygame.draw.rect(surface, user_color, square)   


class Text():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def draw_text(self, screen, text, font, text_color=(20, 20, 20), x=100, y=100):
        text_on_screen = font.render(text, True, text_color)
        screen.blit(text_on_screen, (x, y))


class Conversion():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def hex_to_rgb(self, hex):
        # strip # from hex
        stripped_hex = hex.replace("#", "")
        # split hex into 3 pairs of 2 (XX, XX, XX)
        red, green, blue = stripped_hex[0:2], stripped_hex[2:4], stripped_hex[4:7]
        # run through each pair and calculate r, g, and b
        # formula is ((1st_Digit * 16) + 2nd digit)
        self.letter_to_number(red)
        self.red_amount = ((int(self.pair_one))*16)+(int(self.pair_two))
        self.letter_to_number(green)
        self.green_amount = ((int(self.pair_one))*16)+(int(self.pair_two))
        self.letter_to_number(blue)
        self.blue_amount = ((int(self.pair_one))*16)+(int(self.pair_two))
        print(self.red_amount, self.green_amount, self.blue_amount)

    def letter_to_number(self, string):
        # split string further
        self.pair_one, self.pair_two = string[0:1], string[1:2]
        # convert letters to their number value
        for idx in range(len(self.pair_one)):
            if self.pair_one[idx] == "A" or "a":
                self.pair_one.replace(self.pair_one[idx], "10")
            if idx == "B" or "b":
                self.pair_one.replace(self.pair_one[idx], "11")
            if idx == "C" or "c":
                self.pair_one.replace(self.pair_one[idx], "12")
            if idx == "D" or "d":
                self.pair_one.replace(self.pair_one[idx], "13")
            if idx == "E" or "e":
                self.pair_one.replace(self.pair_one[idx], "14")
            if idx == "F" or "f":
                self.pair_one.replace(self.pair_one[idx], "15")

        for idx in range(len(self.pair_two)):
            if self.pair_two[idx] == "A" or "a":
                self.pair_two.replace(self.pair_two[idx], "10")
            if idx == "B" or "b":
                self.pair_two.replace(self.pair_two[idx], "11")
            if idx == "C" or "c":
                self.pair_two.replace(self.pair_two[idx], "12")
            if idx == "D" or "d":
                self.pair_two.replace(self.pair_two[idx], "13")
            if idx == "E" or "e":
                self.pair_two.replace(self.pair_two[idx], "14")
            if idx == "F" or "f":
                self.pair_two.replace(self.pair_two[idx], "15")

    # def percentage(self):
    #     red_percent = (float((self.red_amount)/255))*100
    #     print(red_percent)


def main():
    pygame.init()
    pygame.display.set_caption("Color Conversion Tool")
    resolution = (1280, 720)
    screen = pygame.display.set_mode(resolution)
    clock = pygame.time.Clock()
    color = input("Give me a hex code (ex. #FFFFFF): ")
    text_font = pygame.font.SysFont("Arial", 35)

    swatch = Swatch(resolution)
    text = Text(resolution)
    conversion = Conversion(resolution)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((45, 45, 45))
        swatch.draw_square(screen, color)
        text.draw_text(screen, "placeholder", text_font)
        conversion.hex_to_rgb(color)
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()