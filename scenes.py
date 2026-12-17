"""Extra locations for Stick Happens (owner 17 Dec: the place must change from video to video).
Registered into draw.SCENES; same world coordinates as the engine's scenes (W=1080, FLOOR = feet line)."""
from draw import SCENES, W, H, FLOOR, INK, mix


def wall(pen, c1, c2=None, floor='#c99a6b', fy=250):
    pen.rect(-600, -400, W + 600, FLOOR - fy, c1)
    if c2:
        pen.rect(-600, FLOOR - fy - 70, W + 600, FLOOR - fy, c2)
    pen.rect(-600, FLOOR - fy, W + 600, H + 800, floor)


def bg_classroom(pen, props):
    wall(pen, '#e9efe2', '#c7d3bd', '#c4a27a')
    pen.rect(90, 380, 990, 860, '#2f5d46', '#7a4a26', 14)               # chalkboard
    for i, (x, w) in enumerate(((160, 300), (160, 420), (160, 220))):
        pen.line([(x, 470 + i * 90), (x + w, 470 + i * 90)], 6, '#e8efe8')
    pen.rect(120, 860, 960, 885, '#7a4a26')
    pen.ell(540, 300, 60, 60, '#ffffff', INK, 6)                        # clock
    pen.line([(540, 300), (540, 262)], 6)
    pen.line([(540, 300), (568, 312)], 6)
    for x in (120, 820):                                                # desks
        pen.rect(x, 1180, x + 220, 1215, '#e0a85c', INK, 5)
        pen.line([(x + 25, 1215), (x + 25, 1330)], 10)
        pen.line([(x + 195, 1215), (x + 195, 1330)], 10)


def bg_gym(pen, props):
    wall(pen, '#dfe6ef', '#b9c6d6', '#3a3f4a')
    pen.rect(-600, FLOOR - 250, W + 600, FLOOR - 230, '#ff6b3d')
    pen.rect(120, 420, 960, 820, '#bfe3ff', '#9aa6b4', 12)              # mirror
    pen.line([(220, 440), (330, 800)], 10, '#e8f6ff')
    pen.rect(60, 1010, 420, 1040, '#5b6270', INK, 5)                     # dumbbell rack
    for i, x in enumerate(range(90, 400, 75)):
        pen.ell(x, 990, 26, 26, ('#e8413c', '#3a86ff', '#ffd23f', '#20c997', '#9c36b5')[i % 5], INK, 4)
    pen.rect(700, 1060, 1000, 1090, '#2b2d36', INK, 5)                   # bench
    pen.line([(730, 1090), (730, 1200)], 12)
    pen.line([(970, 1090), (970, 1200)], 12)
    pen.line([(660, 980), (1040, 980)], 12, '#9aa1ad')                   # barbell
    for x in (680, 1020):
        pen.rect(x - 16, 920, x + 16, 1040, '#2b2d36', INK, 4)


def bg_kitchen(pen, props):
    wall(pen, '#fff3d6', None, '#e7d9c4')
    for x in range(-600, W + 600, 90):                                   # tiles
        pen.line([(x, 700), (x, FLOOR - 250)], 3, '#ead9b5', caps=False)
    pen.line([(-600, 820), (W + 600, 820)], 3, '#ead9b5', caps=False)
    pen.rect(60, 360, 520, 620, '#7cc6ec', INK, 8)                       # window
    pen.line([(290, 360), (290, 620)], 7)
    pen.rect(-600, 930, W + 600, 980, '#7a4a26', INK, 6)                 # counter
    pen.rect(-600, 980, W + 600, FLOOR - 250, '#c98a4b', INK, 6)
    pen.rect(700, 300, 1000, 980, '#f4f7fb', INK, 8)                     # fridge
    pen.line([(700, 560), (1000, 560)], 6)
    pen.line([(730, 420), (730, 500)], 8)
    pen.line([(730, 620), (730, 720)], 8)
    pen.ell(380, 900, 70, 28, '#5a5f6b', INK, 5)                         # pan


def bg_street(pen, props):
    for i in range(10):
        pen.rect(-600, -400 + i * 120, W + 600, -280 + i * 120, mix('#ffb36b', '#ffe2b8', i / 9))
    cols = ('#6c7ae0', '#e07a5f', '#81b29a', '#f2cc8f', '#9c89b8')
    for i, x in enumerate(range(-560, W + 600, 300)):                    # buildings
        top = 260 + (i * 137) % 260
        pen.rect(x, top, x + 280, FLOOR - 330, cols[i % 5], INK, 6)
        for wy in range(top + 50, FLOOR - 380, 110):
            for wx in (x + 40, x + 160):
                pen.rect(wx, wy, wx + 70, wy + 60, '#fff3b0' if (wx + wy) % 3 else '#3b3f52', INK, 3)
    pen.rect(-600, FLOOR - 330, W + 600, FLOOR - 250, '#b8bcc6')         # sidewalk
    pen.rect(-600, FLOOR - 250, W + 600, H + 800, '#4a4e5a')
    for x in range(-560, W + 600, 220):
        pen.rect(x, FLOOR + 40, x + 120, FLOOR + 62, '#f2f2f2')
    pen.line([(960, 1080), (960, FLOOR - 330)], 12)                      # street lamp
    pen.ell(960, 1060, 40, 26, '#fff3b0', INK, 5)


def bg_cafe(pen, props):
    wall(pen, '#3d2c28', None, '#a87a52')
    pen.rect(90, 360, 600, 760, '#1f1a17', '#7a4a26', 12)                # menu board
    for i in range(4):
        pen.line([(140, 440 + i * 80), (380 + (i % 2) * 120, 440 + i * 80)], 6, '#f1e3c6')
    for x in (720, 860, 1000):                                           # hanging lights
        pen.line([(x, -400), (x, 420)], 4, '#111')
        pen.ell(x, 440, 34, 34, '#ffd36b', INK, 4)
    pen.rect(-600, 1040, W + 600, 1090, '#6b3f22', INK, 6)               # counter
    pen.rect(-600, 1090, W + 600, FLOOR - 250, '#8d5a30', INK, 6)
    for x in (200, 300):
        pen.rect(x - 28, 990, x + 28, 1040, '#ffffff', INK, 4)           # cups
    pen.rect(780, 900, 960, 1040, '#9aa1ad', INK, 6)                     # coffee machine


def bg_bedroom(pen, props):
    wall(pen, '#cfc6f0', None, '#8f7a6b')
    pen.rect(600, 380, 980, 760, '#1b2347', INK, 8)                      # night window
    for (x, y) in ((660, 440), (900, 480), (780, 620), (930, 690)):
        pen.ell(x, y, 6, 6, '#ffffff')
    pen.ell(860, 540, 46, 46, '#fff3c4')
    pen.rect(40, 1040, 620, 1160, '#ffffff', INK, 7)                     # bed
    pen.rect(40, 1100, 620, 1260, '#ff8fab', INK, 7)
    pen.rect(40, 900, 90, 1300, '#7a4a26', INK, 6)
    pen.rect(80, 1010, 260, 1080, '#ffffff', INK, 5)                     # pillow
    pen.rect(700, 1080, 860, 1240, '#7a4a26', INK, 6)                    # nightstand
    pen.rect(740, 1040, 820, 1080, '#3b3f52', INK, 4)                    # phone/alarm


def bg_store(pen, props):
    wall(pen, '#f4f7fb', '#dbe4ee', '#d9dee6')
    for row, y in enumerate((420, 640, 860, 1080)):                      # shelves
        pen.rect(-600, y, W + 600, y + 24, '#9aa1ad', INK, 4)
        for i, x in enumerate(range(-560, W + 600, 70)):
            c = ('#e8413c', '#ffd23f', '#3a86ff', '#20c997', '#ff922b', '#9c36b5')[(i + row) % 6]
            h = 90 + ((i * 37 + row * 11) % 60)
            pen.rect(x, y - h, x + 52, y, c, INK, 3)
    pen.rect(760, 1150, 1040, 1300, '#c3cad4', INK, 6)                   # cart
    for x in (800, 1000):
        pen.ell(x, 1330, 24, 24, '#2b2d36')


for k, f in {'classroom': bg_classroom, 'gym': bg_gym, 'kitchen': bg_kitchen, 'street': bg_street,
             'cafe': bg_cafe, 'bedroom': bg_bedroom, 'store': bg_store}.items():
    SCENES[k] = f
