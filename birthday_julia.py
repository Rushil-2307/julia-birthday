import os
import sys
import math
import random
import pygame


pygame.init()
try:
    pygame.mixer.init()
except Exception:
    pass

WIDTH, HEIGHT = 1400, 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Happy Birthday Julia!")
clock = pygame.time.Clock()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ==========================================================
# COLORS
# ==========================================================
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
PINK = (255, 105, 180)
PURPLE = (200, 150, 255)
GREEN = (0, 160, 85)
DARK_GREEN = (0, 120, 70)
BLUE = (100, 200, 255)
CYAN = (100, 255, 255)
YELLOW = (255, 255, 120)
GOLD = (255, 220, 120)
ORANGE = (255, 165, 0)

# ==========================================================
# FONTS
# ==========================================================
# Cake and block titles
font_cake = pygame.font.SysFont("consolas", 13, bold=True)
font_title_block = pygame.font.SysFont("consolas", 13, bold=True)
font_hash = pygame.font.SysFont("consolas", 12, bold=True)

# Main letter / personal message
font_letter = pygame.font.SysFont("georgia", 32, bold=False, italic=True)
font_letter_small = pygame.font.SysFont("georgia", 24, bold=False, italic=True)

# Hydrogen and final note
font_h_inside = pygame.font.SysFont("arial", 86, bold=True)
font_side_msg = pygame.font.SysFont("georgia", 25, bold=False, italic=False)
font_final = pygame.font.SysFont("arial", 48, bold=True)
font_small = pygame.font.Font(None, 24)

# ==========================================================
# FILE HELPERS
# ==========================================================
def find_file(names):
    for name in names:
        path = os.path.join(BASE_DIR, name)
        if os.path.exists(path):
            return path
    return None


def load_music():
    path = find_file(["birthday_song.mp3", "birthday_song.wav", "birthday_song.ogg"])
    if not path:
        return False
    try:
        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(0.72)
        pygame.mixer.music.play(-1)
        return True
    except Exception:
        return False


def load_image():
    path = find_file(["julia_picture.jpg", "julia_picture.jpeg", "julia_picture.png"])
    if not path:
        return None

    try:
        # Best effort orientation fix for phone pictures
        try:
            from PIL import Image, ImageOps
            pil_img = Image.open(path)
            pil_img = ImageOps.exif_transpose(pil_img).convert("RGBA")
            w, h = pil_img.size
            scale = min((WIDTH * 0.64) / w, (HEIGHT * 0.56) / h)
            new_size = (max(1, int(w * scale)), max(1, int(h * scale)))
            pil_img = pil_img.resize(new_size, Image.Resampling.LANCZOS)
            return pygame.image.fromstring(pil_img.tobytes(), pil_img.size, pil_img.mode).convert_alpha()
        except Exception:
            img = pygame.image.load(path).convert_alpha()
            w, h = img.get_size()
            scale = min((WIDTH * 0.64) / w, (HEIGHT * 0.56) / h)
            new_size = (max(1, int(w * scale)), max(1, int(h * scale)))
            return pygame.transform.smoothscale(img, new_size)
    except Exception:
        return None


def draw_center_text(text, y, font, color, x=WIDTH // 2):
    surf = font.render(text, True, color)
    rect = surf.get_rect(center=(x, y))
    screen.blit(surf, rect)


def draw_center_lines(lines, center_y, font, color, x=WIDTH // 2, gap=0):
    total_h = len(lines) * font.get_height() + (len(lines) - 1) * gap
    top = int(center_y - total_h / 2)
    for i, line in enumerate(lines):
        surf = font.render(line, True, color)
        rect = surf.get_rect(center=(x, top + i * (font.get_height() + gap)))
        screen.blit(surf, rect)


# ==========================================================
# BACKGROUND PARTICLES
# ==========================================================
class Particle:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.size = random.randint(2, 4)
        self.speed = random.uniform(0.25, 1.25)
        self.color = random.choice([WHITE, PINK, PURPLE, BLUE, CYAN, YELLOW])

    def update(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = 0
            self.x = random.randint(0, WIDTH)

    def draw(self):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)


particles = [Particle() for _ in range(90)]

# ==========================================================
# ORIGINAL CAKE ART (kept)
# ==========================================================
CAKE_ART = [
    "                                   %           %           @                                    ",
    "                                  %.:         + #         * *                                   ",
    "                                 =  -        *   =       -   #                                  ",
    "                                 =   #       :   =       %   #                                  ",
    "                                 +  .=       *.  =        #:=                                   ",
    "                                   =           %          .*.                                   ",
    "                                 #:.+:%      =.:+=       #*#=+                                  ",
    "                                 ##:..%      **. #       *==+@                                  ",
    "                                 *..=*%      -.=+=.     :=#*=@                                  ",
    "                                 ==:..#      #-  #.     -===+#                                  ",
    "                                  :.+*%*####*+=#:=#*###*%=*#*                                   ",
    "                               =#%*:.:%+=+===#. :@*===++%===#*##=                               ",
    "                            :#++++@@@@*+#.:%=%*..=+=====+%@@#++=++#-                            ",
    "                           %++++++-===========+**=============*   %*%                           ",
    "                           #%+*+:#%===================+#-*+=====+++%#.                          ",
    "                          -+++#%%**+++=================++++++**%%%*++=                          ",
    "                          #=*%*++++++++******##**###******+++++++%:@+#                          ",
    "                          %*==#+=++++++#*#+++++++++++*%#+++++++++%=@+#                          ",
    "                          +-++*%*+**++%-#*+++++++++++*%-#*++#*+*%*+++*                          ",
    "                           %#%-::::+#+*#*+#*--#++#*=*#+#*++#+::::-%#%                           ",
    "                           #:::.::::-%%%%=:::::--:::::=%%%%-::::.:::#                           ",
    "                           +#*...................................=#%%                           ",
    "                           %#  =%#*#%%%%#+:........:=***+=-=*%*    =%.                          ",
    "                        *%%=.:+@:     .       ..             :##-:::=%%*                        ",
    "                     @*+++#*:::.::::.......-*#%%#+-......:..::::.:::+#+++*@                     ",
    "                   #++%=+%+#+::::::..........................::::::+#++*#*++#.                  ",
    "                 :*+++++*+=++*%*=-::.:....................::.:-=*%*++=*+=*+=++:                 ",
    "                 @+=============+=+*###*+==-::::::::--=+*###**+=======-======+%                 ",
    "                :*#=======+*======-=============+============-=**+#*=========**-                ",
    "                ++*%#====%::%================*+==========--=====+*#+%======##*++                ",
    "                *+*%**#%%*+===============%+=##+======#*+%============*%%**+**+*                 ",
    "                =+@:%++++++**%%%#*++======++========-=+**===++*#%%%#*++++*#  @+=                 ",
    "                :*+*%+++++++++++++++********##%%%%##****++*++++++++++++++**+++*-                 ",
    "                 @*++@@*+++++++++#::::#+++++++++++++++++=+++++++++++++++*@@*+*%                  ",
    "                  #*:::%++++++++***++++++++++++*%%*=++++++++++**++++++**%:::**                   ",
    "                  -::::=%++++*#+::%*=+*#%#%*++** :#+*%#%%*++*%::+#+*+++%=::.::                   ",
    "                  -.:::::+%##+::::::=::::::=#++++++#=::::::=::::::=%#%*::..:::                   ",
    "                  =...::::.:................=#++++#=::......::......:...:..::=                   ",
    "                  **+-..:.....................+##+:....................:....-%                   ",
    "                  %       .:*+...................................+*=::..:::  #                   ",
    "                  %-=******-   =#-...:=*####+:.......:+##****+-.    =**++==**%                   ",
    "              -#:.%:.::::... -#:                :-:            *#-:....:..:::@.:#-               ",
    "            #.....#-:::::.......:-%%%#-::..::#%+  .*%*:................:.:.:-#. ...#            ",
    "          +. .....-+:::::..............................................:::::=-..... .:          ",
    "          +..... ..#-:::::............................................:::::-#..... ..#          ",
    "          %... .. .. =%+-::.:.:.................... .. ..........::::::-=%=........ -@          ",
    "          #++:...... .....*#*==-::::.:.............:......::.:::-==*#*:.. ........-#.=          ",
    "           *=-**-....... . ..... .:=+******##*******#******+=:........  ... ..:+#=:+.           ",
    "             :#+:-*#+=....... .... ...  .  .................. ...........-=#*=.-*=               ",
    "                 :#*=-:-++*#*+=:.. .     ...  ........... .....:=+*#*++-::-*#-                   ",
    "                       .*#*=-::::--==++++*****####***+++++==---:::-=*#*:                         ",
    "                                  .=*%%%%####*########%%%%#=.                                   ",
]

# ==========================================================
# SCENE BUILDERS
# ==========================================================
class CakeScene:
    def __init__(self):
        self.x = WIDTH // 2
        self.y = 180
        self.visible = 0
        self.frame = 0
        self.done = False

    def update(self):
        if not self.done:
            self.frame += 1
            if self.frame >= 6:
                self.frame = 0
                self.visible = min(self.visible + 2, len(CAKE_ART))
                if self.visible >= len(CAKE_ART):
                    self.done = True

    def draw(self):
        for i in range(self.visible):
            surf = font_cake.render(CAKE_ART[i], True, PINK)
            rect = surf.get_rect(center=(self.x, self.y + i * 16))
            screen.blit(surf, rect)


TITLE_TEXT = "HAPPY BIRTHDAY JULIA"
TITLE_BLOCK = {
    'H': ["###  ###", "###  ###", "########", "###  ###", "###  ###"],
    'A': ["  ####  ", " ##  ## ", "########", "##    ##", "##    ##"],
    'P': ["####### ", "##    ##", "####### ", "##      ", "##      "],
    'Y': ["##    ##", " ##  ## ", "  ####  ", "   ##   ", "   ##   "],
    'B': ["####### ", "##    ##", "####### ", "##    ##", "####### "],
    'I': ["########", "   ##   ", "   ##   ", "   ##   ", "########"],
    'R': ["####### ", "##    ##", "####### ", "##   ## ", "##    ##"],
    'T': ["########", "   ##   ", "   ##   ", "   ##   ", "   ##   "],
    'D': ["#######  ", "##    ## ", "##     ##", "##    ## ", "#######  "],
    'J': ["########", "    ##  ", "    ##  ", "##  ##  ", " ####   "],
    'U': ["##    ##", "##    ##", "##    ##", "##    ##", " ###### "],
    'L': ["##      ", "##      ", "##      ", "##      ", "########"],
    ' ': ["   ", "   ", "   ", "   ", "   "]
}


def build_title_art(text):
    rows = ["", "", "", "", ""]
    for ch in text:
        block = TITLE_BLOCK.get(ch.upper(), TITLE_BLOCK[' '])
        for i in range(5):
            rows[i] += block[i] + "  "
    return rows


class TitleScene:
    def __init__(self):
        self.visible = 0
        self.frame = 0
        self.y = HEIGHT // 2
        self.done = False

    def update(self):
        if not self.done:
            self.frame += 1
            if self.frame >= 6:
                self.frame = 0
                self.visible += 1
                if self.visible >= len(TITLE_TEXT):
                    self.visible = len(TITLE_TEXT)
                    self.done = True

    def draw(self):
        art = build_title_art(TITLE_TEXT[:self.visible])
        draw_center_lines(art, self.y, font_title_block, (245, 240, 230), gap=0)


class TypewriterScene:
    def __init__(self, lines, start_y, font, color, char_delay=2):
        self.lines = lines
        self.start_y = start_y
        self.base_y = start_y
        self.y = start_y
        self.font = font
        self.color = color
        self.char_delay = char_delay
        self.frame = 0
        self.current_line = 0
        self.current_char = 0
        self.done = False
        self.scroll = 0.0
        self.typed_chars = 0
        self.total_chars = sum(len(line) for line in lines)

    def update(self):
        if self.done:
            self.scroll += 0.30
            self.y = self.base_y - self.scroll
            return

        self.frame += 1
        if self.frame < self.char_delay:
            return
        self.frame = 0

        self.typed_chars += 1
        if self.current_line < len(self.lines):
            self.current_char += 1
            if self.current_char > len(self.lines[self.current_line]):
                self.current_line += 1
                self.current_char = 0
                if self.current_line >= len(self.lines):
                    self.current_line = len(self.lines)
                    self.done = True

        # Smooth upward drift as characters appear.
        self.scroll = min(self.scroll + 0.14, 220)
        self.y = self.base_y - self.scroll

    def draw(self):
        total_h = len(self.lines) * 38
        top = int(self.y - total_h / 2)
        for i in range(min(self.current_line + 1, len(self.lines))):
            if i == self.current_line and i < len(self.lines):
                txt = self.lines[i][:self.current_char]
            else:
                txt = self.lines[i]
            surf = self.font.render(txt, True, self.color)
            rect = surf.get_rect(center=(WIDTH // 2, top + i * 38))
            screen.blit(surf, rect)


class HydrogenScene:
    def __init__(self):
        self.cx = 260
        self.cy = 410
        self.radius = 110
        self.angle = 0.0
        self.circle_done = False
        self.h_alpha = 0
        self.h_done = False
        self.scroll = 0.0
        self.msg_visible = 0
        self.msg_frame = 0
        self.msg_done = False
        self.side_lines = [
            "The one and only Hydrogen,",
            "quiet in form, bright in soul,",
            "continue to spread your charm",
            "with energy that lights hearts.",
            "Keep being beautifully you."
        ]

    def update(self):
        if not self.circle_done:
            # SLOWER circle formation
            self.angle += 0.025
            if self.angle >= math.tau:
                self.angle = math.tau
                self.circle_done = True
        elif not self.h_done:
            self.h_alpha = min(255, self.h_alpha + 4)
            if self.h_alpha >= 255:
                self.h_done = True
        else:
            self.msg_frame += 1
            if self.msg_frame >= 10:
                self.msg_frame = 0
                self.msg_visible = min(self.msg_visible + 1, len(self.side_lines))
                if self.msg_visible >= len(self.side_lines):
                    self.msg_done = True

        # once the scene is fully built, drift upward faster
        if self.circle_done and self.h_done and self.msg_done:
            self.scroll += 0.12

    def draw(self):
        y = self.cy - self.scroll

        # circle in small dots to keep it clean
        steps = max(2, int((self.angle / math.tau) * 140))
        for i in range(steps + 1):
            a = (i / 140) * math.tau
            px = self.cx + int(self.radius * math.cos(a))
            py = y + int(self.radius * math.sin(a))
            pygame.draw.circle(screen, CYAN, (px, py), 2)

        # clean H inside circle
        if self.circle_done:
            hs = font_h_inside.render("H", True, GOLD)
            hs.set_alpha(self.h_alpha)
            screen.blit(hs, hs.get_rect(center=(self.cx, y)))

        # right side message, line by line
        start_x = 545
        start_y = y - 120
        for i in range(self.msg_visible):
            surf = font_side_msg.render(self.side_lines[i], True, YELLOW)
            screen.blit(surf, (start_x, start_y + i * 42))


class FinalScene:
    def __init__(self, image):
        self.image = image
        self.alpha = 0

    def update(self):
        self.alpha = min(255, self.alpha + 3)

    def draw(self):
        draw_center_text("HAPPY BIRTHDAY JULIA!", 60, font_final, PINK)
        if self.image:
            temp = self.image.copy()
            temp.set_alpha(self.alpha)
            rect = temp.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 10))
            screen.blit(temp, rect)
        note = font_small.render("Bhahahaha turn your phone", True, PINK)
        screen.blit(note, note.get_rect(center=(WIDTH // 2, HEIGHT - 80)))


# ==========================================================
# PERSONAL LETTER CONTENT
# ==========================================================
PERSONAL_MESSAGE = [
    "Yo Gorilla,",
    "",
    "This was my first time trying to make something like this, so you'll probably notice",
    "a few mistakes here and there. But well, you're always correcting my grammar and",
    "spelling anyway, so you're already used to it. Bhahahahah... Julia style laugh.",
    "",
    "Damn, you're 19 already. Time moves quietly and quickly, but it changes everything.",
    "",
    "With time, people become more of who they truly are, and the person you're",
    "becoming is beautiful to witness.",
    "",
    "First, and most importantly, what I love most about you is your aura. You really",
    "carry an energy that's hard to describe, and honestly, hydrogen is such a perfect",
    "word for you. If someone ever asked me to define hydrogen, I'd probably just talk",
    "about you and somehow still be correct.",
    "",
    "Your resilience is something special too. Even in low moments, you stay strong.",
    "Even when you feel down, you always find a way to rise again.",
    "",
    "And looks... do I really need to talk about that? Do you really think I need to",
    "say anything there?",
    "",
    "No matter how much time changes things, you'll still be my Gorilla forever.",
    "You're my Gorilla, and I'm your Tarzan - the one you teach.",
    "",
    "And another thing... someone once told me to read female philosophers (I wonder who),",
    "and there was one quote I wanted to give you:",
    "",
    "     'Nothing can dim the light which shines from within.' - Maya Angelou",
    "",
    "So never let your inner child fade, and keep smiling, my witch. And if you ever",
    "need a test subject, I'll always be here.",
    "",
    "Also, tell me if you can guess the song playing in the background.",
]


# ==========================================================
# MAIN
# ==========================================================
def main():
    load_music()
    img = load_image()

    cake_scene = CakeScene()
    title_scene = TitleScene()
    # SLOWER typing for personal letter - char_delay increased from 2 to 5
    letter_scene = TypewriterScene(PERSONAL_MESSAGE, start_y=HEIGHT // 2 + 40, font=font_letter, color=DARK_GREEN, char_delay=5)
    hydrogen_scene = HydrogenScene()
    final_scene = FinalScene(img)

    # 0 cake, 1 title, 2 letter, 3 hydrogen, 4 final
    state = 0
    hold = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        screen.fill(BLACK)

        for p in particles:
            p.update()
            p.draw()

        # ----------------------------------------------
        # Scene 0: cake build and rise
        # ----------------------------------------------
        if state == 0:
            cake_scene.update()
            cake_scene.draw()

            if cake_scene.done:
                hold += 1
                cake_scene.y -= 0.75
                # REDUCED wait - transition sooner (changed from hold > 8 to hold > 2)
                if hold > 2 and cake_scene.y < -150:
                    state = 1
                    hold = 0

        # ----------------------------------------------
        # Scene 1: title from center, then rise
        # ----------------------------------------------
        elif state == 1:
            # Keep drawing cake as it continues rising
            if cake_scene.y > -900:
                cake_scene.y -= 0.32
                cake_scene.draw()

            title_scene.update()
            title_scene.draw()

            if title_scene.done:
                hold += 1
                title_scene.y -= 0.32
                # Reduced wait before letter scene
                if hold > 15 and title_scene.y < 180:
                    state = 2
                    hold = 0

        # ----------------------------------------------
        # Scene 2: personal letter, big italic, centered
        # ----------------------------------------------
        elif state == 2:
            letter_scene.update()
            letter_scene.draw()

            if letter_scene.done:
                hold += 1
                # 5 SECOND HOLD (300 frames at 60fps)
                if hold > 300:
                    state = 3
                    hold = 0

        # ----------------------------------------------
        # Scene 3: hydrogen
        # ----------------------------------------------
        elif state == 3:
            hydrogen_scene.update()
            hydrogen_scene.draw()

            if hydrogen_scene.circle_done and hydrogen_scene.h_done and hydrogen_scene.msg_done:
                hold += 1
                # 10 SECOND HOLD (600 frames at 60fps)
                if hold > 600:
                    state = 4
                    hold = 0

        # ----------------------------------------------
        # Scene 4: final photo
        # ----------------------------------------------
        elif state == 4:
            final_scene.update()
            final_scene.draw()

        pygame.display.flip()
        clock.tick(60)

    try:
        pygame.mixer.music.stop()
    except Exception:
        pass
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()