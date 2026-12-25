import math
import random
import tkinter as tk

W, H = 600, 720
BG = "#24071f"
GOLD = "#f7d488"
COLORS = ["#ff0a54", "#ff5c8a", "#ff99ac", "#ffc2d1", "#c77dff", "#ff9e6d"]
TITLE = "لو فاكرة تاريخ أول يوم اتكلمنا فيه\nافتحيها ❤"
MESSAGE = ("متزعليش مني يا نور عيني\n\n"
           "بحبك أوي وبغير وأخاف عليكي\n"
           "ومش عايز يوم نخسر بعض\n"
           "بسبب مشاكل تافهة\n\n"
           "مش مهم نتخانق، المهم نفضل مع بعض\n"
           "ومنخسرش بعض\n\n"
           "بحبك يا نور عيني ❤")
PASSWORDS = {"306", "30/6", "30-6"}

root = tk.Tk()
root.title("هدية لنور عيني")
root.resizable(False, False)
canvas = tk.Canvas(root, width=W, height=H, bg=BG, highlightthickness=0)
canvas.pack()

opened = False
tick = 0
open_tick = 0
particles = []
stars = [(random.uniform(0, W), random.uniform(0, H), random.uniform(0, 6)) for _ in range(60)]


def heart(x, y, s, color):
    pts = []
    for i in range(30):
        t = 2 * math.pi * i / 30
        pts.append(x + s * math.sin(t) ** 3)
        pts.append(y - s * (13 * math.cos(t) - 5 * math.cos(2 * t)
                            - 2 * math.cos(3 * t) - math.cos(4 * t)) / 16)
    canvas.create_polygon(pts, fill=color, outline="", tags="a")


def flower(x, y, s, color, angle):
    for i in range(6):
        a = angle + i * math.pi / 3
        px, py = x + math.cos(a) * s * 0.6, y + math.sin(a) * s * 0.6
        r = s * 0.42
        canvas.create_oval(px - r, py - r, px + r, py + r, fill=color, outline="#ffe5ec", tags="a")
    r = s * 0.35
    canvas.create_oval(x - r, y - r, x + r, y + r, fill="#ffd60a", outline="", tags="a")


def sparkle(x, y, s, color="#fff6d6"):
    """نجمة لمعان بأربع أطراف"""
    k = s * 0.2
    canvas.create_polygon(x, y - s, x + k, y - k, x + s, y, x + k, y + k,
                          x, y + s, x - k, y + k, x - s, y, x - k, y - k,
                          fill=color, outline="", tags="a")


def box():
    lift = min((tick - open_tick) / 20, 1) if opened else 0
    shake = 5 * math.sin(tick) if not opened and tick % 60 < 14 else 0
    x, dx, dy = W / 2 + shake, 200 * lift, -90 * lift
    top = 560 if opened else 320
    canvas.create_rectangle(x - 100, top + 35, x + 100, top + 150, fill="#d6336c", outline="", tags="a")
    canvas.create_rectangle(x - 17, top + 35, x + 17, top + 150, fill=GOLD, outline="", tags="a")
    canvas.create_rectangle(x - 115 + dx, top + dy, x + 115 + dx, top + 40 + dy,
                            fill="#e0457b", outline="", tags="a")
    canvas.create_rectangle(x - 17 + dx, top + dy, x + 17 + dx, top + 40 + dy,
                            fill=GOLD, outline="", tags="a")
    for side in (-1, 1):
        cx = x + dx + side * 30
        canvas.create_oval(cx - 28, top - 34 + dy, cx + 28, top + 2 + dy,
                           outline=GOLD, width=9, tags="a")


def burst(n):
    for _ in range(n):
        particles.append({"x": W / 2, "y": 600,
                          "vx": random.uniform(-7, 7), "vy": random.uniform(-19, -8),
                          "s": random.uniform(9, 19), "c": random.choice(COLORS),
                          "kind": random.choice((heart, flower)), "a": random.uniform(0, 6)})


def check(event=None):
    global opened, open_tick
    # تحويل الأرقام العربي لإنجليزي
    typed = entry.get().strip().translate(str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789"))
    if typed.replace(" ", "") in PASSWORDS:
        opened, open_tick = True, tick
        canvas.delete("lock")
        entry.destroy()
        button.destroy()
        burst(100)
    else:
        canvas.itemconfig(hint, text="مش هو ده، فكري تاني يا قلبي 🙈")
        entry.delete(0, tk.END)


def animate():
    global tick, particles
    tick += 1
    canvas.delete("a")

    for x, y, phase in stars:
        sparkle(x, y, 1 + 4 * max(0, math.sin(tick / 8 + phase)))
    box()

    if opened:
        if tick % 10 == 0:
            burst(4)
        for p in particles:
            p["vy"] += 0.32
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            p["a"] += 0.08
            if p["kind"] is flower:
                flower(p["x"], p["y"], p["s"], p["c"], p["a"])
            else:
                heart(p["x"], p["y"], p["s"], p["c"])
            if random.random() < 0.08:
                sparkle(p["x"] + random.uniform(-15, 15), p["y"] + random.uniform(-15, 15), 9)
        particles = [p for p in particles if p["y"] < H + 30]

        if tick - open_tick > 30:
            canvas.create_rectangle(70, 60, W - 70, 470, fill="#3d0c33",
                                    outline=GOLD, width=3, tags="a")
            canvas.create_text(W / 2, 265, text=MESSAGE, fill="white", justify="center",
                               font=("Arial", 18, "bold"), tags="a")
            for i, (x, y) in enumerate(((70, 60), (W - 70, 60), (70, 470), (W - 70, 470))):
                sparkle(x, y, 10 + 7 * math.sin(tick / 5 + i * 1.6), GOLD)

    root.after(30, animate)


canvas.create_text(W / 2, 110, text=TITLE, fill=GOLD, justify="center",
                   font=("Arial", 22, "bold"), tags="lock")
entry = tk.Entry(root, show="♥", justify="center", font=("Arial", 20), width=12)
button = tk.Button(root, text="افتحي الهدية", command=check, font=("Arial", 16, "bold"),
                   bg="#d6336c", fg="white", activebackground="#ff5c8a", relief="flat")
canvas.create_window(W / 2, 555, window=entry, tags="lock")
canvas.create_window(W / 2, 615, window=button, tags="lock")
hint = canvas.create_text(W / 2, 670, text="", fill="#ffc2d1", font=("Arial", 16), tags="lock")
entry.bind("<Return>", check)
entry.focus()

animate()
root.mainloop()