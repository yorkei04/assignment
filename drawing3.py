from turtle import *
from random import randint, random
import math

# --------------- Existing drawings (with small fixes) ---------------

def draw_spiderMan():
    speed(13)
    bgcolor("Dark red")
    pensize(10)
    penup()
    goto(0, 50)
    pendown()
    circle(-120)
    penup()
    circle(-120, -60)
    pendown()
    pensize(5)
    right(50)
    circle(70, 55)
    right(85)
    circle(75, 58)
    right(90)
    circle(70, 55)
    right(90)
    circle(70, 58)
    # body
    penup()
    pensize(10)
    goto(80, 15)
    pendown()
    seth(92)
    fd(135)
    seth(125)
    circle(30, 135)
    seth(190)
    fd(50)
    seth(125)
    circle(30, 135)
    seth(275)
    fd(90)
    # Arm 1
    penup()
    pensize(10)
    goto(92, -150)
    seth(240)
    pendown()
    fd(80)
    left(10)
    circle(-28, 185)
    # Arm 2
    penup()
    goto(0, 50)
    seth(0)
    pensize(10)
    circle(-120, -60)
    seth(200)
    pendown()
    fd(72)
    left(20)
    circle(30, 150)
    left(20)
    fd(20)
    right(15)
    fd(10)
    pensize(5)
    fillcolor("#3366cc")
    begin_fill()
    seth(92)
    circle(-120, 31)
    seth(200)
    fd(45)
    left(90)
    fd(52)
    end_fill()
    fd(-12)
    right(90)
    fd(40)
    penup()
    right(90)
    fd(18)
    pendown()
    right(86)
    fd(40)
    penup()
    goto(-152, -86)
    pendown()
    left(40)
    circle(35, 90)
    # Body coloring
    penup()
    goto(-80, 116)
    seth(10)
    pensize(5)
    pendown()
    begin_fill()
    fillcolor("#3366cc")
    fd(155)
    seth(-88)
    fd(37)
    seth(195)
    fd(156)
    end_fill()
    penup()
    goto(-75, 38)
    seth(15)
    pendown()
    begin_fill()
    fd(158)
    seth(-88)
    fd(55)
    seth(140)
    circle(120, 78)
    end_fill()
    # Arm 1 To color
    penup()
    fillcolor("#3366cc")
    pensize(5)
    goto(75, -170)
    pendown()
    begin_fill()
    seth(240)
    fd(30)
    right(90)
    fd(17)
    end_fill()
    fd(10)
    left(80)
    fd(55)
    penup()
    left(90)
    fd(15)
    pendown()
    left(85)
    fd(55)
    penup()
    goto(43, -225)
    left(84)
    pendown()
    circle(60, 51)
    speed(0)
    # Body vertical lines
    for i in range(3):
        penup()
        goto(-70 + i * 15, 135)
        seth(-90)
        pendown()
        pensize(5)
        fd(15 - 2 * i)
    for i in range(3):
        penup()
        goto(36 + i * 15, 156)
        seth(-90)
        pendown()
        pensize(5)
        fd(15 - 2 * i)
    a = -60
    b = 70
    for i in range(4):
        penup()
        goto(a, b)
        a = a + 40
        b = b + 10
        seth(-90)
        pendown()
        pensize(5)
        fd(26)

    # Webbing helper
    def oo(li, jing):
        penup()
        goto(0, 50)
        seth(0)
        circle(-120, li)
        pendown()
        right(jing)
        pensize(5)

    oo(-60, 110); fd(130)
    oo(-28, 96); fd(140)
    oo(9, 89); fd(144)
    oo(42, 70); fd(160)
    oo(80, 60); fd(130)

    penup()
    goto(-80, -40)
    right(160)
    pendown()
    right(50); circle(70, 45)
    right(75); circle(70, 38)
    right(50); circle(70, 45)
    right(90); circle(70, 48)

    penup(); goto(-53, -70); pendown()
    left(40); circle(70, 30)
    right(50); circle(70, 20)
    right(50); circle(70, 38)
    right(70); circle(70, 24)

    penup(); goto(-19, -105); left(72); pendown()
    fd(22); right(60); fd(22)

    oo(-140, 80); circle(-90, 120)
    penup(); oo(140, 100); circle(90, 13); pendown()

    right(-50); circle(70, 45)
    right(75); circle(70, 38)
    right(50); circle(70, 36)

    penup(); goto(22, -185); right(70); pendown()
    fd(72)
    penup(); goto(-40, -182); right(38); pendown()
    fd(70)

    speed(10)
    # The left eye
    penup(); pensize(7); goto(-15, -110); seth(0); pendown()
    pensize(10); begin_fill()
    left(130); fd(110)
    right(250); circle(90, 60)
    circle(40, 120)
    fillcolor("#F5FFFA")
    end_fill()
    # Right eye
    penup(); goto(5, -110); pendown()
    begin_fill()
    right(30); fd(110)
    right(-250); circle(-90, 60)
    circle(-40, 120)
    end_fill()
    done()

def draw_spiral():
    bgcolor('black')
    x = 1
    speed(0)
    while x < 400:
        r = randint(0, 255)
        g = randint(0, 255)
        b = randint(0, 255)
        colormode(255)
        pencolor(r, g, b)
        fd(50 + x)
        rt(90.991)
        x = x + 1
    exitonclick()

def draw_python():
    import turtle as t
    t.setup(800, 300, 200, 200)
    t.penup()
    t.fd(-150)
    t.pendown()
    t.seth(-40)
    t.pensize(25)
    t.pencolor("purple")
    for i in range(4):
        t.circle(40, 80)
        t.circle(-40, 80)
    t.circle(40, 80 / 2)
    t.fd(40)
    t.circle(16, 180)
    t.fd(40 * 2 / 3)
    t.done()

def draw_flower():
    setup(600, 800, 0, 0)
    speed(0)
    penup()
    seth(90)
    fd(340)
    seth(0)
    pendown()
    speed(5)
    begin_fill()
    fillcolor('red')
    circle(50, 30)
    for i in range(10):
        fd(1); left(10)
    circle(40, 40)
    for i in range(6):
        fd(1); left(3)
    circle(80, 40)
    for i in range(20):
        fd(0.5); left(5)
    circle(80, 45)
    for i in range(10):
        fd(2); left(1)
    circle(80, 25)
    for i in range(20):
        fd(1); left(4)
    circle(50, 50)
    circle(120, 55)
    speed(3)
    seth(-90); fd(70)
    right(150); fd(20)
    left(140); circle(140, 90)
    left(30); circle(160, 100)
    left(130); fd(25)
    penup(); right(150); circle(40, 80); pendown()
    left(115); fd(60)
    penup(); left(180); fd(60); pendown()
    end_fill()
    right(120); circle(-50, 50); circle(-20, 90)
    speed(1); fd(75)
    speed(1); circle(90, 110)
    penup(); left(162); fd(185); left(170); pendown()
    circle(200, 10)
    circle(100, 40)
    circle(-52, 115)
    left(20)
    circle(100, 20)
    circle(300, 20)
    speed(1); fd(250)
    penup(); speed(2); left(180); fd(250); circle(-300, 7); right(80); circle(200, 5); pendown()
    left(60)
    begin_fill(); fillcolor('green')
    circle(-80, 100); fd(10); left(20); circle(-63, 127)
    end_fill()
    penup(); left(50); fd(20); left(180); pendown()
    circle(200, 25)
    penup(); right(150); fd(180); right(40); pendown()
    begin_fill(); fillcolor('green')
    circle(-100, 80); right(150); fd(10); left(60); circle(-80, 98)
    end_fill()
    penup(); left(60); fd(13); left(180); pendown()
    speed(1); circle(-200, 23)
    exitonclick()

# --------------- New beautiful drawing: Butterfly Nebula ---------------

def draw_butterfly_nebula():
    setup(900, 700)
    tracer(False)
    hideturtle()
    speed(0)
    bgcolor("#0a0f1f")  # deep space blue

    # Star field
    colormode(255)
    penup()
    for _ in range(220):
        x = randint(-430, 430)
        y = randint(-330, 330)
        goto(x, y)
        dot(randint(1, 3), (randint(200, 255), randint(200, 255), randint(200, 255)))

    # Soft glow layers
    def glow(x, y, base_color, radius, layers=12):
        r, g, b = base_color
        for i in range(layers, 0, -1):
            t = i / layers
            goto(x, y)
            pencolor(int(r * t), int(g * t), int(b * t))
            fillcolor(int(r * t), int(g * t), int(b * t))
            penup()
            begin_fill()
            setheading(0)
            circle(radius * t)
            end_fill()

    # Parametric wing curve
    def wing(scale=200, flipsign=1, turns=2.6, steps=480, cx=0, cy=0, hue_shift=0):
        penup()
        setheading(0)
        goto(cx, cy)
        width(2)
        for i in range(steps):
            t = i / (steps - 1)
            a = t * math.tau * turns
            r1 = 0.6 + 0.4 * math.sin(3 * a)
            r2 = 0.6 + 0.4 * math.cos(2 * a)
            r = r1 * r2
            x = cx + flipsign * scale * r * math.cos(a) * (0.6 + 0.4 * math.sin(a))
            y = cy + scale * r * math.sin(a) * (0.8 + 0.2 * math.cos(2 * a))
            # Simple hue-to-RGB gradient
            def h2rgb(hh):
                hh = (hue_shift + 260 * t) % 360 if hh is None else hh
                hh = hh % 360
                if hh < 120:
                    q = hh / 120
                    return (int(80 + 175 * (1 - q)), int(80 + 175 * q), 255)
                elif hh < 240:
                    q = (hh - 120) / 120
                    return (int(255 - 175 * q), 255, int(80 + 175 * q))
                else:
                    q = (hh - 240) / 120
                    return (80, int(255 - 175 * q), int(255 - 175 * (1 - q)))
            # use computed hue
            pencolor(*h2rgb(None))
            goto(x, y)
            pendown()
        penup()

    glow(0, 0, (255, 120, 200), 120, layers=16)
    glow(0, 0, (120, 200, 255), 80, layers=12)
    glow(0, 0, (255, 200, 120), 40, layers=10)

    for k in range(6):
        s = 200 - k * 20
        wing(scale=s, flipsign=-1, turns=2.8 - 0.08 * k, steps=520, cx=-8 * k, cy=6 * k, hue_shift=20 * k)
        wing(scale=s, flipsign=+1, turns=2.8 - 0.08 * k, steps=520, cx=8 * k, cy=6 * k, hue_shift=200 + 20 * k)

    # Sparkling dust
    penup()
    for i in range(260):
        t = i / 260
        a = 8 * math.pi * t
        r = 15 + 240 * t
        x = r * math.cos(a) * 0.6
        y = r * math.sin(a) * 0.35
        goto(x, y)
        size = 1 + 2.5 * (1 - t) + 1.5 * random()
        c = (200 + int(55 * (1 - t)), 200 + int(55 * random()), 255)
        dot(size, c)

    pencolor(255, 255, 255)
    width(2)
    penup(); goto(-420, -310); pendown()
    for _ in range(2):
        fd(840); left(90); fd(620); left(90)
    penup(); goto(300, -330); pendown()
    write("Butterfly Nebula", align="center", font=("Arial", 14, "italic"))

    tracer(True)
    exitonclick()

# --------------- New: Hong Kong Bank of China Tower ---------------

def draw_hk_bank_building():
    """
    Stylized Bank of China Tower (Hong Kong) with night sky, skyline base,
    glass facade, and iconic diagonal cross-bracing.
    """
    setup(900, 700)
    tracer(False)
    hideturtle()
    speed(0)
    colormode(255)
    bgcolor("#0b132b")  # night sky deep blue

    # Starry sky
    penup()
    for _ in range(180):
        goto(randint(-440, 440), randint(50, 330))
        dot(randint(1, 3), (randint(200, 255), randint(200, 255), randint(200, 255)))

    # Horizon glow
    penup()
    goto(0, -200)
    for r in range(220, 0, -1):
        c = int(20 + 80 * r / 220)
        pencolor(0, c, 120)
        goto(0, -200)
        pendown()
        width(2)
        setheading(0)
        circle(r)
        penup()

    # Ground silhouette buildings
    def block(x, w, h, shade):
        penup(); goto(x, -200); setheading(90); pendown()
        fillcolor(shade); pencolor(shade)
        begin_fill()
        for _ in range(2):
            fd(h); right(90); fd(w); right(90)
        end_fill()
        penup()
    skyline = [(-430, 60, 120), (-360, 80, 160), (-260, 60, 110),
               (-200, 120, 180), (-60, 80, 140), (40, 70, 110),
               (120, 90, 170), (230, 60, 120), (300, 120, 190), (420, 60, 120)]
    for x, w, h in skyline:
        shade = (25, 35 + randint(0, 10), 60 + randint(0, 10))
        block(x, w, h, shade)

    # BOC Tower base parameters
    base_x, base_y = -80, -200     # bottom-left of main prism footprint
    width_tower = 260              # footprint width
    height_tower = 520             # total height to top spire base
    glass = (30, 160, 210)         # facade fill
    edge = (220, 240, 255)         # edge lines

    # Draw main tower body (a tapered prism look with top triangular cut)
    # Outline polygon points (stylized)
    P0 = (base_x, base_y)                               # bottom-left
    P1 = (base_x + width_tower, base_y)                 # bottom-right
    P2 = (base_x + width_tower, base_y + height_tower - 120)   # right up
    P3 = (base_x + width_tower*0.55, base_y + height_tower)    # top peak left
    P4 = (base_x + width_tower*0.28, base_y + height_tower - 70)  # notch point
    P5 = (base_x, base_y + height_tower - 160)          # left up

    # Fill facade
    penup(); goto(*P0); pencolor(edge); fillcolor(glass); width(3); pendown()
    begin_fill()
    for pt in [P1, P2, P3, P4, P5, P0]:
        goto(*pt)
    end_fill()

    # Sub-division seam (suggest two main stacked sections)
    pencolor(edge); width(2)
    penup(); goto(base_x, base_y + height_tower - 260); pendown()
    goto(base_x + width_tower, base_y + height_tower - 260)
    penup()

    # Glass sheen diagonal strips
    pencolor(200, 230, 255); width(1)
    for k in range(8):
        t = k / 7
        x = base_x + width_tower * (0.1 + 0.8 * t)
        y0 = base_y + 15
        y1 = base_y + height_tower - 15
        penup(); goto(x - 40 * t, y0); pendown()
        goto(x + 20 * t, y1)
    penup()

    # Iconic diagonal cross-bracing (white bright lines)
    pencolor(245, 250, 255); width(4)

    # Lower big X
    A = (base_x, base_y)
    B = (base_x + width_tower, base_y + height_tower - 260)
    penup(); goto(*A); pendown(); goto(*B)
    C = (base_x + width_tower, base_y)
    D = (base_x, base_y + height_tower - 260)
    penup(); goto(*C); pendown(); goto(*D)

    # Upper big X (adjusted to polygon shape)
    E = (base_x, base_y + height_tower - 260)
    F = (base_x + width_tower*0.55, base_y + height_tower)
    penup(); goto(*E); pendown(); goto(*F)

    G = (base_x + width_tower, base_y + height_tower - 260)
    H = (base_x + width_tower*0.28, base_y + height_tower - 70)
    penup(); goto(*G); pendown(); goto(*H)

    # Additional bracing lines to corners
    pencolor(230, 240, 255); width(2)
    penup(); goto(base_x, base_y); pendown(); goto(*H)
    penup(); goto(base_x + width_tower, base_y); pendown(); goto(*F)

    # Window grid (light subtle)
    pencolor(180, 220, 240); width(1)
    rows = 16
    for i in range(1, rows):
        # interpolate across left and right edges to approximate row
        ly = base_y + i * (height_tower - 140) / rows
        penup(); goto(base_x + 8, ly); pendown()
        goto(base_x + width_tower - 8, ly)
    cols = 8
    for j in range(1, cols):
        lx = base_x + j * width_tower / cols
        penup(); goto(lx, base_y + 8); pendown()
        goto(lx - 30 * (j / cols), base_y + height_tower - 120)  # slight tilt

    # Spire
    pencolor(240, 250, 255); width(4)
    base_spire = P3
    penup(); goto(*base_spire); pendown()
    goto(base_spire[0] + 0, base_spire[1] + 90)

    # Building base podium
    podium_w = width_tower + 120
    podium_h = 60
    px = base_x - 60
    py = base_y - podium_h
    fillcolor(20, 40, 70); pencolor(160, 190, 220); width(2)
    penup(); goto(px, py); pendown()
    begin_fill()
    for _ in range(2):
        fd(podium_w); left(90); fd(podium_h); left(90)
    end_fill()

    # Small trees/lights along street
    penup()
    for t in range(12):
        x = px + 10 + t * (podium_w - 20) / 11
        y = py - 10
        goto(x, y)
        pencolor(90, 200, 120)
        dot(6)
        pencolor(255, 220, 120)
        dot(2)

    # Title
    penup(); pencolor(255, 255, 255); goto(0, 320); pendown()
    write("Bank of China Tower, Hong Kong", align="center", font=("Arial", 16, "bold"))

    tracer(True)
    exitonclick()

# --------------- Menu system (safer input) ---------------

def main():
    print("----- Welcome to the drawing system ----")
    while True:
        print("---- Please select what you want to draw:")
        print("  1: Python")
        print("  2: Flower")
        print("  3: Spiral")
        print("  4: Spider-Man")
        print("  5: Butterfly Nebula (new)")
        print("  6: Hong Kong Bank of China Tower (new)")
        print("  0: Exit")
        choice = input("Your selection is: ").strip()
        if not choice.isdigit():
            print("Please input the value in [0,1,2,3,4,5,6]")
            continue
        a = int(choice)
        if a == 0:
            print("Goodbye!")
            break
        elif a == 1:
            draw_python()
            break
        elif a == 2:
            draw_flower()
            break
        elif a == 3:
            draw_spiral()
            break
        elif a == 4:
            draw_spiderMan()
            break
        elif a == 5:
            draw_butterfly_nebula()
            break
        elif a == 6:
            draw_hk_bank_building()
            break
        else:
            print("Please input the value in [0,1,2,3,4,5,6]")

if __name__ == "__main__":
    main()
