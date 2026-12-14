"""
Mini turtle for COM1007 labs.

Keep this file in the SAME FOLDER as your program. Then "import turtle" in
your program uses this file. Write your turtle code as usual:

    import turtle
    t = turtle.Turtle()
    t.up()
    t.goto(0, 0)
    ...

This turtle does not open a window. When your program ends, the drawing is
saved as drawing.svg in the folder where you ran the program. Open drawing.svg
in a web browser (for example Firefox) to see your drawing. The grey grid
shows the coordinates (lines every 50, numbers every 100).

You do not need to read or change this file.
"""

import atexit
import math
import os
import sys

_items = []          # everything that was drawn, in order
_turtles = []        # all turtles that were created
_screen_bg = ["white"]
_saved = [False]

_SVG_PATH = os.environ.get("MINI_TURTLE_SVG", "drawing.svg")
_QUIET = os.environ.get("MINI_TURTLE_QUIET") == "1"


def _color(args, current):
    """Accept pencolor("red"), pencolor("light blue"), pencolor((1, 0, 0)), pencolor(1, 0, 0)."""
    if len(args) == 0:
        return current
    if len(args) == 1:
        c = args[0]
    else:
        c = tuple(args)
    if isinstance(c, (tuple, list)) and len(c) == 3:
        r, g, b = c
        if max(r, g, b) <= 1:
            r, g, b = r * 255, g * 255, b * 255
        return "rgb({},{},{})".format(int(r), int(g), int(b))
    return str(c)


def _svg_color(c):
    c = str(c).strip()
    if c.startswith("rgb(") or c.startswith("#"):
        return c
    return c.lower().replace(" ", "")


class Turtle:
    def __init__(self, *args, **kwargs):
        self._x = 0.0
        self._y = 0.0
        self._heading = 0.0
        self._down = True
        self._pencolor = "black"
        self._fillcolor = "black"
        self._width = 1
        self._visible = True
        self._fill = None          # the fill item while filling
        _turtles.append(self)

    # ---------- pen up / down ----------
    def up(self):
        self._down = False

    def down(self):
        self._down = True

    penup = pu = up
    pendown = pd = down

    def isdown(self):
        return self._down

    # ---------- show / hide ----------
    def hideturtle(self):
        self._visible = False

    def showturtle(self):
        self._visible = True

    ht = hideturtle
    st = showturtle

    def isvisible(self):
        return self._visible

    # ---------- moving ----------
    def _move_to(self, x, y):
        x = float(x)
        y = float(y)
        if self._down and (x, y) != (self._x, self._y):
            _items.append(("line", self._x, self._y, x, y, self._pencolor, self._width))
        if self._fill is not None:
            self._fill["points"].append((x, y))
        self._x = x
        self._y = y

    def goto(self, x, y=None):
        if y is None:
            x, y = x
        self._move_to(x, y)

    setpos = setposition = goto

    def setx(self, x):
        self._move_to(x, self._y)

    def sety(self, y):
        self._move_to(self._x, y)

    def forward(self, distance):
        a = math.radians(self._heading)
        x = round(self._x + distance * math.cos(a), 6)
        y = round(self._y + distance * math.sin(a), 6)
        self._move_to(x, y)

    def backward(self, distance):
        self.forward(-distance)

    fd = forward
    bk = back = backward

    def home(self):
        self._move_to(0, 0)
        self._heading = 0.0

    # ---------- turning ----------
    def left(self, angle):
        self._heading = (self._heading + angle) % 360

    def right(self, angle):
        self._heading = (self._heading - angle) % 360

    lt = left
    rt = right

    def setheading(self, angle):
        self._heading = angle % 360

    seth = setheading

    def heading(self):
        return self._heading

    def towards(self, x, y=None):
        if y is None:
            x, y = x
        return math.degrees(math.atan2(y - self._y, x - self._x)) % 360

    # ---------- where am I ----------
    def position(self):
        return (self._x, self._y)

    pos = position

    def xcor(self):
        return self._x

    def ycor(self):
        return self._y

    def distance(self, x, y=None):
        if y is None:
            x, y = x
        return math.hypot(x - self._x, y - self._y)

    # ---------- colors and pen ----------
    def pencolor(self, *args):
        if not args:
            return self._pencolor
        self._pencolor = _color(args, self._pencolor)

    def fillcolor(self, *args):
        if not args:
            return self._fillcolor
        self._fillcolor = _color(args, self._fillcolor)

    def color(self, *args):
        if not args:
            return (self._pencolor, self._fillcolor)
        if len(args) == 2:
            self._pencolor = _color(args[:1], self._pencolor)
            self._fillcolor = _color(args[1:], self._fillcolor)
        else:
            c = _color(args, self._pencolor)
            self._pencolor = c
            self._fillcolor = c

    def pensize(self, width=None):
        if width is None:
            return self._width
        self._width = width

    width = pensize

    # ---------- filling ----------
    def begin_fill(self):
        self._fill = {"points": [(self._x, self._y)], "color": self._fillcolor}
        _items.append(("fill", self._fill))

    def end_fill(self):
        if self._fill is not None:
            self._fill["color"] = self._fillcolor
        self._fill = None

    def filling(self):
        return self._fill is not None

    # ---------- dots, text, circles ----------
    def dot(self, size=None, *color):
        if size is None:
            size = max(self._width + 4, 2 * self._width)
        c = _color(color, self._pencolor) if color else self._pencolor
        _items.append(("dot", self._x, self._y, size, c))

    def write(self, arg, move=False, align="left", font=("Arial", 8, "normal")):
        size = 8
        if isinstance(font, (tuple, list)) and len(font) > 1:
            size = font[1]
        _items.append(("text", self._x, self._y, str(arg), align, size, self._pencolor))

    def circle(self, radius, extent=None, steps=None):
        if extent is None:
            extent = 360
        if steps is None:
            steps = max(12, int(abs(extent) / 6))
        step_angle = extent / steps
        step_len = 2 * abs(radius) * math.sin(math.radians(abs(step_angle) / 2))
        turn = step_angle if radius >= 0 else -step_angle
        self.left(turn / 2)
        for _ in range(steps):
            self.forward(step_len)
            self.left(turn)
        self.left(-turn / 2)

    # ---------- things that do nothing here ----------
    def _nothing(self, *args, **kwargs):
        return None

    speed = shape = shapesize = turtlesize = stamp = clear = reset = _nothing
    tracer = onclick = onrelease = ondrag = undo = _nothing

    def getscreen(self):
        return _Screen()


Pen = RawTurtle = Turtle


class _Screen:
    def bgcolor(self, *args):
        if args:
            _screen_bg[0] = _color(args, _screen_bg[0])
        return _screen_bg[0]

    def _nothing(self, *args, **kwargs):
        return None

    setup = title = tracer = update = colormode = delay = mode = _nothing
    listen = onkey = onkeypress = onclick = ontimer = _nothing
    exitonclick = mainloop = done = bye = _nothing

    def window_width(self):
        return 800

    def window_height(self):
        return 600


def Screen():
    return _Screen()


# ---------- module functions: turtle.forward(100) etc. use one default turtle ----------
_default = []


def _get_default():
    if not _default:
        _default.append(Turtle())
    return _default[0]


def _make_function(name):
    def f(*args, **kwargs):
        return getattr(_get_default(), name)(*args, **kwargs)
    f.__name__ = name
    return f


for _name in ["up", "down", "penup", "pendown", "pu", "pd", "isdown", "hideturtle", "showturtle",
              "ht", "st", "isvisible", "goto", "setpos", "setposition", "setx", "sety", "forward",
              "backward", "fd", "bk", "back", "home", "left", "right", "lt", "rt", "setheading",
              "seth", "heading", "towards", "position", "pos", "xcor", "ycor", "distance",
              "pencolor", "fillcolor", "color", "pensize", "width", "begin_fill", "end_fill",
              "filling", "dot", "write", "circle", "speed", "shape", "shapesize", "stamp"]:
    globals()[_name] = _make_function(_name)


def _nothing(*args, **kwargs):
    return None


setup = title = tracer = update = colormode = delay = mode = _nothing
listen = onkey = onkeypress = onscreenclick = ontimer = clearscreen = resetscreen = _nothing
exitonclick = mainloop = bye = _nothing


def bgcolor(*args):
    return _Screen().bgcolor(*args)


def done():
    _save()


# ---------- saving the drawing ----------
def _esc(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _drawn_count():
    n = 0
    for item in _items:
        if item[0] == "fill":
            if len(item[1]["points"]) >= 3:
                n += 1
        else:
            n += 1
    return n


def _save():
    if _saved[0] or not _turtles:
        return
    _saved[0] = True

    xs = [0.0]
    ys = [0.0]
    for item in _items:
        if item[0] == "line":
            xs += [item[1], item[3]]
            ys += [item[2], item[4]]
        elif item[0] == "fill":
            xs += [p[0] for p in item[1]["points"]]
            ys += [p[1] for p in item[1]["points"]]
        else:
            xs.append(item[1])
            ys.append(item[2])
    step = 50
    min_x = min(-400, int(math.floor((min(xs) - 30) / step)) * step)
    max_x = max(400, int(math.ceil((max(xs) + 30) / step)) * step)
    min_y = min(-300, int(math.floor((min(ys) - 30) / step)) * step)
    max_y = max(300, int(math.ceil((max(ys) + 30) / step)) * step)
    width = max_x - min_x
    height = max_y - min_y

    out = []
    out.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="{} {} {} {}" width="{}" height="{}" '
               'data-drawn="{}">'.format(min_x, -max_y, width, height, width, height, _drawn_count()))
    out.append('<rect x="{}" y="{}" width="{}" height="{}" fill="{}"/>'.format(
        min_x, -max_y, width, height, _svg_color(_screen_bg[0])))

    # coordinate grid
    out.append('<g stroke="#e3e6ea" stroke-width="1">')
    for x in range(min_x, max_x + 1, step):
        out.append('<line x1="{0}" y1="{1}" x2="{0}" y2="{2}"/>'.format(x, -max_y, -min_y))
    for y in range(min_y, max_y + 1, step):
        out.append('<line x1="{1}" y1="{0}" x2="{2}" y2="{0}"/>'.format(-y, min_x, max_x))
    out.append('</g>')
    out.append('<g stroke="#b8bec6" stroke-width="1">')
    out.append('<line x1="{}" y1="0" x2="{}" y2="0"/>'.format(min_x, max_x))
    out.append('<line x1="0" y1="{}" x2="0" y2="{}"/>'.format(-max_y, -min_y))
    out.append('</g>')

    # the drawing
    for item in _items:
        kind = item[0]
        if kind == "line":
            _, x1, y1, x2, y2, c, w = item
            out.append('<line x1="{:g}" y1="{:g}" x2="{:g}" y2="{:g}" stroke="{}" stroke-width="{}" '
                       'stroke-linecap="round"/>'.format(x1, -y1, x2, -y2, _svg_color(c), w))
        elif kind == "fill":
            pts = item[1]["points"]
            if len(pts) >= 3:
                text = " ".join("{:g},{:g}".format(x, -y) for x, y in pts)
                out.append('<polygon points="{}" fill="{}" stroke="none"/>'.format(
                    text, _svg_color(item[1]["color"])))
        elif kind == "dot":
            _, x, y, size, c = item
            out.append('<circle cx="{:g}" cy="{:g}" r="{:g}" fill="{}"/>'.format(
                x, -y, size / 2, _svg_color(c)))
        elif kind == "text":
            _, x, y, text, align, size, c = item
            anchor = {"left": "start", "center": "middle", "right": "end"}.get(align, "start")
            out.append('<text x="{:g}" y="{:g}" text-anchor="{}" font-family="Arial, sans-serif" '
                       'font-size="{}" fill="{}">{}</text>'.format(
                           x, -y, anchor, size, _svg_color(c), _esc(text)))

    # coordinate numbers along the bottom and left edges (on top of the drawing)
    out.append('<g fill="#6e7781" font-family="Arial, sans-serif" font-size="11" '
               'stroke="white" stroke-width="3" paint-order="stroke">')
    for x in range((min_x // 100 + 1) * 100, max_x, 100):
        out.append('<text x="{}" y="{}" text-anchor="middle">{}</text>'.format(x, -min_y - 5, x))
    for y in range((min_y // 100 + 1) * 100, max_y, 100):
        out.append('<text x="{}" y="{}" text-anchor="start">{}</text>'.format(min_x + 4, -y + 4, y))
    out.append('</g>')

    # visible turtles: a small arrow
    for t in _turtles:
        if t._visible:
            a = math.radians(t._heading)
            pts = []
            for dx, dy in [(0, 0), (-9, 5), (-6, 0), (-9, -5)]:
                px = t._x + dx * math.cos(a) - dy * math.sin(a)
                py = t._y + dx * math.sin(a) + dy * math.cos(a)
                pts.append("{:.1f},{:.1f}".format(px, -py))
            out.append('<polygon points="{}" fill="{}"/>'.format(" ".join(pts), _svg_color(t._pencolor)))

    out.append('</svg>')
    try:
        with open(_SVG_PATH, "w", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
        if not _QUIET:
            sys.stderr.write("Drawing saved: {}  (open it in a web browser)\n".format(_SVG_PATH))
    except OSError as e:
        if not _QUIET:
            sys.stderr.write("Could not save the drawing: {}\n".format(e))


atexit.register(_save)
