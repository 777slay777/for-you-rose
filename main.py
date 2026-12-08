
import tkinter as tk
import random
import math
import time

random.seed()

root = tk.Tk()
root.title("For You")
root.attributes("-fullscreen", True)
root.configure(bg="#05030a")
root.bind("<Escape>", lambda e: root.destroy())

W = root.winfo_screenwidth()
H = root.winfo_screenheight()
S = min(W, H) / 700

canvas = tk.Canvas(
    root, width=W, height=H,
    bg="#05030a", highlightthickness=0
)
canvas.pack()

N = 1100
cx = W / 2
cy = H * 0.39

# Цвета розы
red_colors = [
    "#790018", "#a90025", "#d00032",
    "#f01848", "#ff456b", "#ff7891",
    "#bd123c", "#e52b50"
]

green_colors = [
    "#14542b", "#217a39", "#329b48",
    "#48b85c"
]

# Конверт
envelope = []

lines = [
    (-170, -100, 170, -100),
    (170, -100, 170, 100),
    (170, 100, -170, 100),
    (-170, 100, -170, -100),
    (-170, -100, 0, 35),
    (170, -100, 0, 35),
    (-170, 100, 0, -10),
    (170, 100, 0, -10)
]

for i in range(N):
    x1, y1, x2, y2 = random.choice(lines)
    t = random.random()

    envelope.append((
        cx + (x1 + (x2-x1)*t)*S,
        cy + (y1 + (y2-y1)*t)*S
    ))

# Роза
rose = []
colors = []

for i in range(N):
    p = random.random()

    if p < 0.78:
        # Лепестки
        angle = random.uniform(0, math.pi*2)
        layer = random.randint(0, 3)

        radius = random.uniform(0, 1)

        edge = (65 + layer*9) * S
        edge *= (
            0.78
            + 0.16 * math.cos(5*angle + layer*0.7)
            + 0.06 * math.cos(9*angle)
        )

        r = math.sqrt(radius) * edge

        x = cx + math.cos(angle)*r
        y = cy + math.sin(angle)*r*0.82

        rose.append((x, y))
        colors.append(random.choice(red_colors))

    elif p < 0.90:
        # Изогнутый стебель
        t = random.random()

        x = cx + math.sin(t*2.5)*13*S
        y = cy + (65 + t*225)*S

        rose.append((x, y))
        colors.append(random.choice(green_colors))

    else:
        # Листья
        side = random.choice([-1, 1])
        t = random.random()

        leaf_y = cy + (135 + t*65)*S
        leaf_x = cx + side*38*S

        a = random.random()*2*math.pi
        r = math.sqrt(random.random())

        length = 48*S
        width = 19*S
        angle = -0.55 if side == -1 else 0.55

        u = math.cos(a)*r*length
        v = math.sin(a)*r*width

        x = leaf_x + u*math.cos(angle) - v*math.sin(angle)
        y = leaf_y + u*math.sin(angle) + v*math.cos(angle)

        rose.append((x, y))
        colors.append(random.choice(green_colors))

# Частицы
particles = []

for i in range(N):
    x, y = envelope[i]

    item = canvas.create_text(
        x, y,
        text=random.choice(["*", "+", ".", ":", "0"]),
        fill="#88818d",
        font=("Courier", max(7, int(10*S)), "bold")
    )

    particles.append(item)

# Звёзды на фоне
stars = []

for i in range(75):
    x = random.randint(0, W)
    y = random.randint(0, H)

    star = canvas.create_oval(
        x, y, x+2*S, y+2*S,
        fill="#55445e", outline=""
    )

    stars.append(star)

# Надпись
message = None
start = time.time()

def animate():
    global message

    elapsed = time.time() - start

    # Плавное превращение
    progress = max(0, min(1, (elapsed-2)/6))
    progress = progress**2*(3-2*progress)

    pulse = math.sin(elapsed*2)*1.5*S

    for i in range(N):
        x1, y1 = envelope[i]
        x2, y2 = rose[i]

        x = x1 + (x2-x1)*progress
        y = y1 + (y2-y1)*progress

        wave = math.sin(elapsed*2.5+i*0.13)*0.8*S

        canvas.coords(
            particles[i],
            x, y + wave + pulse*progress
        )

        color = "#88818d" if progress < 0.5 else colors[i]

        canvas.itemconfig(
            particles[i],
            fill=color
        )

    # Мерцание звёзд
    for star in stars:
        color = random.choice([
            "#55445e", "#a78ab8",
            "#ffffff", "#35283f"
        ])
        canvas.itemconfig(star, fill=color)

    # Появление текста
    if elapsed > 8:
        brightness = 170 + int(
            65*abs(math.sin(elapsed*2))
        )

        color = f"#{brightness:02x}4080"

        if message is None:
            message = canvas.create_text(
                cx, H*0.88,
                text="For You",
                fill=color,
                font=("Georgia", max(28, int(48*S)), "italic")
            )
        else:
            canvas.itemconfig(message, fill=color)

    root.after(35, animate)

animate()
root.mainloop()
