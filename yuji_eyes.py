"""Yuji Itadori | Run this file in VS Code. Move to aim, click to blink."""
import math
import time
import tkinter as tk

W, H = 154, 49
RAMP = ".,:;i!+x*oO#%@"
COLORS = [
    "#000000", "#200f20", "#351628", "#562039", "#7c304b",
    "#ac4964", "#e0748b", "#ffacb5", "#ffe0d8", "#fff5e9",
    "#502323", "#a04c33", "#f79454", "#ffcd80",
]


def smooth(x):
    x = max(0, min(1, x))
    return x * x * (3 - 2 * x)


def noise(x, y):
    return ((x * 191 + y * 673 + x * y * 19) % 101) / 101


def polygon(grid, points, color):
    """Fill a shape with characters, one horizontal row at a time."""
    for y in range(max(0, int(min(p[1] for p in points))), H):
        edges = []
        for (x1, y1), (x2, y2) in zip(points, points[1:] + points[:1]):
            if min(y1, y2) <= y + .5 < max(y1, y2):
                edges.append(x1 + (y + .5 - y1) * (x2 - x1) / (y2 - y1))
        edges.sort()
        for left, right in zip(edges[::2], edges[1::2]):
            for x in range(max(0, math.ceil(left-.5)), min(W, math.ceil(right-.5))):
                grid[y][x] = color


def portrait():
    grid = [[0] * W for _ in range(H)]
    # Side light skims the temples, bridge, and lower orbital ridges.
    for y in range(H):
        for x in range(W):
            u = abs(x - 76.5) / 69
            v = (y - 23) / 23
            light = 1 - u**3 - v*v
            if light > 0 and noise(x, y) < min(.98, light*2):
                grid[y][x] = 2 if u > .64 or y < 20 else 1

    for flip in (False, True):
        def ink(points, color):
            polygon(grid, [(153-x if flip else x, y) for x, y in points], color)
        ink([(10,17),(24,12),(40,13),(58,18),(68,22),(63,23),(43,18),(26,16)], 4)
        ink([(12,18),(25,14),(39,15),(64,21),(68,24),(57,22),(34,17),(22,17)], 6)
        ink([(18,19),(30,17),(46,18),(61,23),(48,21),(34,19)], 3)
        ink([(14,27),(27,31),(45,33),(58,31),(49,34),(36,35),(24,33)], 3)
        ink([(30,32),(40,33),(51,33),(45,35),(37,35)], 5)
        ink([(65,22),(70,25),(72,29),(69,26)], 5)
        ink([(72,29),(72,36),(68,40),(69,36)], 3)
        ink([(16,30),(24,36),(20,34)], 4)

    # Layer overlapping pink locks. Each has a shadow edge and a lit ridge.
    locks = [(15,8,5,19),(24,4,10,15),(32,3,18,15),(40,2,27,13),
             (49,1,34,16),(59,2,46,13),(68,0,55,18),(76,1,69,15),
             (85,0,81,18),(92,2,98,15),(103,1,110,14),(114,2,125,16),
             (125,5,138,15),(133,8,148,19)]
    for i,(x,y,tip,base) in enumerate(locks):
        polygon(grid, [(x-8,y+4),(x+2,y),(x+10,y+4),(tip,base),
                       (tip+1,base-4),(x-9,y+8)], 3+i%2)
        polygon(grid, [(x-7,y+5),(x+2,y+1),(x+6,y+3),(tip,base-2),
                       (x+1,y+5)], 5+i%2)
        polygon(grid, [(x-6,y+5),(x+2,y+1),(x+3,y+2)], 7)
    # The broken scar interrupts the brow on the viewer's left.
    polygon(grid, [(41,12),(43,12),(42,15),(46,19),(44,20),(40,16)], 2)
    polygon(grid, [(40,12),(42,13),(41,15),(45,19),(43,18),(39,15)], 7)
    return grid


def eye_pixel(x, y, gaze_x, gaze_y, opening):
    """Return a palette index for either eye, or None outside the eyelid."""
    local = x if x < W/2 else W-1-x
    u = (local - 14) / 49
    if not 0 < u < 1:
        return None
    arch = math.sin(math.pi*u)**.78
    seam = 22 + 6*u
    top = seam - 4.35*arch*opening
    bottom = seam + 3.3*arch*opening
    if top - (1.05+.45*arch) <= y <= top:
        return 7 if u < .84 else 6
    if bottom < y <= bottom+.72:
        return 5
    if not top < y <= bottom:
        return None
    center = (40 if x < W/2 else W-41) + gaze_x*8
    dx, dy = x-center, (y-(24.7+gaze_y*1.95))*1.9
    radius = math.hypot(dx,dy)
    if (dx+2.1)**2 + (dy+2.8)**2 < 2.8:
        return 9
    if radius < 3.25:
        return 1
    if radius < 6.25:
        return 13 if dy > 1.6 else 12
    if radius < 7.8:
        return 10
    return 6 if y < top+1.25 else 8


def blink_open(t):
    if t < .40:
        return 1-smooth(t/.40)
    if t < .63:
        return 0
    return smooth((t-.63)/.79)


class Animation:
    def __init__(self, root):
        self.root = root
        root.title("Yuji Itadori  /  ASCII portrait")
        root.geometry(f"{min(1100, root.winfo_screenwidth()-48)}x"
                      f"{min(640, root.winfo_screenheight()-96)}")
        self.canvas = tk.Canvas(root, background="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        self.base = portrait()
        self.items = {}
        self.seen = {}
        self.size = None
        self.start = self.last = time.monotonic()
        self.began = -100
        self.queue = 0
        self.tx = self.ty = self.gx = self.gy = 0
        self.canvas.bind("<Motion>", self.aim)
        self.canvas.bind("<Leave>", self.center)
        self.canvas.bind("<Button-1>", self.blink)
        root.bind("<Escape>", lambda event: root.destroy())
        self.canvas.after_idle(self.tick)

    def aim(self, event):
        self.tx = 2*event.x/max(1,self.canvas.winfo_width())-1
        self.ty = 2*event.y/max(1,self.canvas.winfo_height())-1

    def center(self, event):
        self.tx = self.ty = 0

    def blink(self, event):
        self.queue += 1

    def layout(self, width, height):
        self.canvas.delete("all")
        self.items.clear()
        self.seen.clear()
        step = max(1,min(width/(W+4),height/((H+5)*1.72)))
        self.step = step
        self.left = (width-W*step)/2
        self.top = (height-H*step*1.72)/2
        self.font = ("Consolas", -max(2,round(step*1.63)), "bold")

    def paint(self, x, y, color, scrambling, drift):
        key = (x,y)
        n = noise(x,y)
        if color:
            strength = min(11, {10:3,11:6,12:8,13:10}.get(color,color))
            glyph = RAMP[min(len(RAMP)-1,int(strength*.86+n*4))]
            if scrambling:
                glyph = "/|+=:*"[int(n*23+scrambling)%6]
        else:
            glyph = ""
        state = (color,glyph,drift)
        if self.seen.get(key)==state:
            return
        self.seen[key]=state
        if key not in self.items:
            if not color:
                return
            self.items[key]=self.canvas.create_text(0,0,font=self.font)
        item=self.items[key]
        self.canvas.coords(item,self.left+(x+.5+drift)*self.step,
                           self.top+(y+.5)*self.step*1.72)
        self.canvas.itemconfigure(item,text=glyph,fill=COLORS[color])

    def tick(self):
        now=time.monotonic()
        age=now-self.start
        follow=1-math.exp(-9*(now-self.last))
        self.last=now
        self.gx+=(self.tx-self.gx)*follow
        self.gy+=(self.ty-self.gy)*follow
        if self.queue and age>=2.25 and now-self.began>=1.42:
            self.queue-=1
            self.began=now
        opening=smooth((age-1.10)/1.15)*blink_open(now-self.began)
        size=(self.canvas.winfo_width(),self.canvas.winfo_height())
        resized=size!=self.size
        if resized:
            self.layout(*size)
            self.size=size
        # Static hair and cheek glyphs stay on the canvas between frames.
        full = resized or age<2.4 or not getattr(self,"revealed",False)
        for y in (range(H) if full else range(16,34)):
            for x in range(W):
                color=self.base[y][x]
                if 16<=y<34:
                    dynamic=eye_pixel(x,y,self.gx,self.gy,opening)
                    if dynamic is not None:
                        color=dynamic
                scramble=drift=0
                if age<1.85 and color:
                    arrival=.08+abs(x-76.5)/76*.73+(48-y)*.009+noise(x,y)*.19
                    progress=(age-arrival)/.38
                    if progress<0:
                        color=0
                    elif progress<1:
                        scramble=1+int(age*15)
                        drift=round((1-smooth(progress))*(8 if y%3 else -12))
                        if .55<progress<.8:
                            color=min(8,color+2)
                self.paint(x,y,color,scramble,drift)
        self.revealed=age>=2.4
        self.canvas.after(26,self.tick)


if __name__ == "__main__":
    window = tk.Tk()
    Animation(window)
    window.mainloop()

