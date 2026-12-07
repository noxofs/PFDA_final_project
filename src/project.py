import pygame
# import colorsys


class Swatch():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def draw_square(self, surface, user_color, x, y, w, h):
        square = pygame.Rect(x, y, w, h)
        pygame.draw.rect(surface, user_color, square)   


class Text():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def draw_text(self, screen, text, font, text_color, x=150, y=100):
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
        self.red_amount = self.formula
        self.letter_to_number(green)
        self.green_amount = self.formula
        self.letter_to_number(blue)
        self.blue_amount = self.formula
        # print(self.red_amount, self.green_amount, self.blue_amount)

    def letter_to_number(self, string):
        # split string further
        pair_one, pair_two = string[0:1], string[1:2]
        # convert letters to their number value
        if pair_one == "A":
            pair_one = "10"
        if pair_one == "B":
            pair_one = "11"
        if pair_one == "C":
            pair_one = "12"
        if pair_one == "D":
            pair_one = "13"
        if pair_one == "E":
            pair_one = "14"
        if pair_one == "F":
            pair_one = "15"

        if pair_two == "A":
            pair_two = "10"
        if pair_two == "B":
            pair_two = "11"
        if pair_two == "C":
            pair_two = "12"
        if pair_two == "D":
            pair_two = "13"
        if pair_two == "E":
            pair_two = "14"
        if pair_two == "F":
            pair_two = "15"

        self.formula = ((int(pair_one))*16)+(int(pair_two))


class HSV():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def rgb_to_hsv(self, r, g, b):
        r = r/255
        g = g/255
        b = b/255

        mx = max(r, g, b)
        mn = min(r, g, b)
        diff = mx - mn

        # hue
        if mx == mn:
            h = 0
        elif mx == r:
            h = (60 * ((g - b)/diff) + 360) % 360
        elif mx == g:
            h = (60 * ((b - r)/diff) + 120) % 360
        elif mx == b:
            h = (60 * ((r - g)/diff) + 240) % 360

        # saturation
        if mx == 0:
            s = 0
        else:
            s = (diff/mx) * 100

        # value
        v = mx * 100

        self.h_new = round(h)
        self.s_new = round(s)
        self.v_new = round(v)


class Harmonies():

    def __init__(self, screen_res):
        self.screen_res = screen_res

    def complimentary(self, h, s, v):
        self.hue_compl = (((h + 180) % 360) + 360) % 360

        self.hsv_compl = str(self.hue_compl) + ", " + str(s) + ", " + str(v)

        # print(self.hsv_compl)

    def split_complimentary(self, h, s, v):
        self.hue1_spl = (((h + 150) % 360) + 360) % 360
        self.hue2_spl = (((h + 210) % 360) + 360) % 360
        
        self.s_compl_1 = str(self.hue1_spl) + ", " + str(s) + ", " + str(v)
        self.s_compl_2 = str(self.hue2_spl) + ", " + str(s) + ", " + str(v)

    def analogous(self, h, s, v):
        self.hue1_anal = (((h + 30) % 360) + 360) % 360
        self.hue2_anal = (((h - 30) % 360) + 360) % 360
        
        self.anal_1 = str(self.hue1_anal) + ", " + str(s) + ", " + str(v)
        self.anal_2 = str(self.hue2_anal) + ", " + str(s) + ", " + str(v)

    def triadic(self, h, s, v):
        self.hue1_tri = (((h + 120) % 360) + 360) % 360
        self.hue2_tri = (((h + 240) % 360) + 360) % 360
        
        self.tri_1 = str(self.hue1_tri) + ", " + str(s) + ", " + str(v)
        self.tri_2 = str(self.hue2_tri) + ", " + str(s) + ", " + str(v)


def main():
    pygame.init()
    pygame.display.set_caption("Color Conversion Tool")
    resolution = (1280, 720)
    screen = pygame.display.set_mode(resolution)
    clock = pygame.time.Clock()
    color = input("Give me a hex code in all caps (ex. #FFFFFF): ")
    text_font = pygame.font.SysFont("Arial", 35)
    font_small = pygame.font.SysFont("Arial", 25)
    text_col = (10, 10, 10)

    swatch = Swatch(resolution)
    text = Text(resolution)
    conversion = Conversion(resolution)
    hsv = HSV(resolution)
    harmonies = Harmonies(resolution)


    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        screen.fill((50, 50, 50))

        swatch.draw_square(screen, color, 50, 50, 400, 400)

        text.draw_text(screen, color, text_font, text_col, 170, 475)

        conversion.hex_to_rgb(color)
        rgb_amount = str(conversion.red_amount) + ", " + str(conversion.green_amount) + ", " + str(conversion.blue_amount)
        text.draw_text(screen, rgb_amount, text_font, text_col, 155, 525)
        
        hsv.rgb_to_hsv(conversion.red_amount, conversion.green_amount, conversion.blue_amount)
        hsv_values = str(hsv.h_new) + ", " + str(hsv.s_new) + ", " + str(hsv.v_new)
        text.draw_text(screen, hsv_values, text_font, text_col, 155, 575)

        text.draw_text(screen, "1st num * 16 + 2nd num", text_font, text_col, 100, 625)

        harmonies.complimentary(hsv.h_new, hsv.s_new, hsv.v_new)
        text.draw_text(screen, "Complimentary", font_small, text_col, 575, 75)
        text.draw_text(screen, harmonies.hsv_compl, font_small, text_col, 600, 305)
        compl_color = pygame.Color(0, 0, 0)
        compl_color.hsva = (harmonies.hue_compl, hsv.s_new, hsv.v_new, 100)
        swatch.draw_square(screen, compl_color, 550, 105, 200, 200)

        harmonies.split_complimentary(hsv.h_new, hsv.s_new, hsv.v_new)
        text.draw_text(screen, "Split Complimentary", font_small, text_col, 915, 75)
        text.draw_text(screen, harmonies.s_compl_1, font_small, text_col, 865, 305)
        text.draw_text(screen, harmonies.s_compl_2, font_small, text_col, 1050, 305)
        s_compl_color1 = pygame.Color(0, 0, 0)
        s_compl_color1.hsva = (harmonies.hue1_spl, hsv.s_new, hsv.v_new, 100)
        s_compl_color2 = pygame.Color(0, 0, 0)
        s_compl_color2.hsva = (harmonies.hue2_spl, hsv.s_new, hsv.v_new, 100)
        swatch.draw_square(screen, s_compl_color1, 840, 120, 150, 150)
        swatch.draw_square(screen, s_compl_color2, 1020, 120, 150, 150)

        harmonies.analogous(hsv.h_new, hsv.s_new, hsv.v_new)
        text.draw_text(screen, "Analogous", font_small, text_col, 595, 380)
        text.draw_text(screen, harmonies.anal_1, font_small, text_col, 505, 600)
        text.draw_text(screen, harmonies.anal_2, font_small, text_col, 680, 600)
        anal_color1 = pygame.Color(0, 0, 0)
        anal_color1.hsva = (harmonies.hue1_anal, hsv.s_new, hsv.v_new, 100)
        anal_color2 = pygame.Color(0, 0, 0)
        anal_color2.hsva = (harmonies.hue2_anal, hsv.s_new, hsv.v_new, 100)
        swatch.draw_square(screen, anal_color1, 480, 430, 150, 150)
        swatch.draw_square(screen, anal_color2, 660, 430, 150, 150)

        harmonies.triadic(hsv.h_new, hsv.s_new, hsv.v_new)
        text.draw_text(screen, "Triadic", font_small, text_col, 970, 380)
        text.draw_text(screen, harmonies.tri_1, font_small, text_col, 865, 600)
        text.draw_text(screen, harmonies.tri_2, font_small, text_col, 1050, 600)
        tri_color1 = pygame.Color(0, 0, 0)
        tri_color1.hsva = (harmonies.hue1_tri, hsv.s_new, hsv.v_new, 100)
        tri_color2 = pygame.Color(0, 0, 0)
        tri_color2.hsva = (harmonies.hue2_tri, hsv.s_new, hsv.v_new, 100)
        swatch.draw_square(screen, tri_color1, 840, 430, 150, 150)
        swatch.draw_square(screen, tri_color2, 1020, 430, 150, 150)

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()