import random

elements = ["earth", "air", "fire", "water"]
print(random.choice(elements))       # e.g., fire
print(random.sample(elements, 2))    # e.g., ['air', 'earth']
random.shuffle(elements)             # Modifies elements in place
print(elements)                      # e.g., ['water', 'fire', 'earth', 'air']
print(random.randint(1, 5))          # e.g., 5
```[cite: 2]

---

## 6.3 Turtle Graphics
The `turtle` module allows you to draw graphics on a screen ("canvas") by controlling a cursor ("turtle") imagined as having a pen attached to its tail[cite: 1, 3].

### Setup & Coordinates
* **Initialization**: `import turtle` followed by `t = turtle.Turtle()` opens the graphics window[cite: 3].
* **Coordinate System**: The center of the canvas is `(0, 0)`[cite: 3]. Initially, the turtle starts at `(0, 0)`, facing East ($0^\circ$), with its pen down[cite: 3].
* **Headings**: Angles are measured counterclockwise from East: East = $0^\circ$, North = $90^\circ$, West = $180^\circ$, South = $270^\circ$[cite: 3].

### Core Turtle Methods
| Method | Description |
| :--- | :--- |
| `t.up()` / `t.down()` | Raises the pen (move without drawing) or lowers the pen (draw while moving)[cite: 1, 3]. |
| `t.goto(x, y)` | Moves the turtle directly to coordinates `(x, y)`[cite: 1, 3]. |
| `t.forward(dist)` / `t.backward(dist)` | Moves the turtle `dist` pixels forward or backward in its current direction[cite: 1, 3]. |
| `t.left(deg)` / `t.right(deg)` | Rotates the turtle `deg` degrees counterclockwise or clockwise[cite: 3]. |
| `t.setheading(deg)` | Sets the turtle's absolute facing angle to `deg`[cite: 3]. |
| `t.pencolor(color)` / `t.fillcolor(color)` | Sets the outline color or interior fill color (can be combined as `t.color(pen, fill)`)[cite: 1, 3]. |
| `t.begin_fill()` / `t.end_fill()` | Placed before and after drawing an enclosed shape to fill its interior with the fill color[cite: 1, 3]. |
| `t.dot(diameter, color)` | Draws a filled circle centered at the turtle's current position[cite: 1, 3]. |
| `t.write(s, align=...)` | Displays text `s` at the turtle's position (`align` can be `"left"`, `"center"`, or `"right"`), regardless of whether the pen is up or down[cite: 3]. |
| `t.hideturtle()` / `t.speed(n)` | Hides the turtle chevron icon; `speed(n)` sets animation speed from `1` (slow) to `10` (fast), with `0` being instant[cite: 3]. |

**Example (Drawing a Filled Rectangle):**
```python
import turtle

t = turtle.Turtle()
t.hideturtle()
t.color("red", "yellow")
t.begin_fill()
for i in range(2):
    t.forward(100)
    t.left(90)
    t.forward(150)
    t.left(90)
t.end_fill()
```[cite: 3]

*(In the textbook, these building blocks are combined into helper functions—such as `drawFilledRectangle`, `drawDot`, and `drawLine`—to construct flags, bar charts, and line charts[cite: 1, 3].)*

---

## 6.4 Recursion
A **recursive function** is a function that solves a problem by calling itself on smaller versions of the same problem[cite: 1]. 

### Two Essential Parts of Recursion
1. **Base Case (Terminating Case)**: A simple, trivial version of the problem that can be answered directly without further recursive calls[cite: 1]. Without a reachable base case, the program crashes with a `RecursionError` (`maximum recursion depth exceeded`)[cite: 1].
2. **Reducing Step (Inductive Step)**: Logic that breaks the current problem down into a smaller instance of the same problem, moving closer to the base case with each call[cite: 1].

### Key Textbook Examples

* **1. Recursive Power Function ($r^n$):**
  * **Base case**: When `n == 1`, return `r`[cite: 1].
  * **Reducing step**: Return `r * power(r, n - 1)`[cite: 1].
  ```python
  def power(r, n):
      if n == 1:
          return r
      else:
          return r * power(r, n - 1)
  ```[cite: 1]
  *(For `power(2, 3)`, Python expands `2 * power(2, 2)` $\rightarrow$ `2 * 2 * power(2, 1)`, hits the base case `2`, and multiplies backward to return `8`[cite: 1].)*

* **2. Recursive Palindrome Function:**
  * Checks if a word reads the same forward and backward[cite: 1].
  * **Base case**: A string of length `0` or `1` is automatically a palindrome (`return True`)[cite: 1].
  * **Reducing step**: If the first and last characters match (`word[0] == word[-1]`), strip both off (`word[1:-1]`) and call `isPalindrome` on the shorter substring[cite: 1].
  ```python
  def isPalindrome(word):
      word = word.lower()
      if len(word) <= 1:
          return True
      elif word[0] == word[-1]:
          return isPalindrome(word[1:-1])
      else:
          return False
  ```[cite: 1]

* **3. Recursive Fractals:**
  * Uses `turtle` graphics where a level-0 fractal is a straight line, and each higher level replaces every straight line with two sides of an isosceles right triangle by calling `fract(..., level - 1)` twice until `level == 0`[cite: 1].

* **Recursion vs. Iteration**: Anything written recursively can also be written using loops (`for`/`while`)[cite: 1]. Loops generally run faster and use less memory, while recursion often yields shorter, cleaner code for naturally self-similar problems[cite: 1].

---

Would you like to walk through some practice problems from these sections, or focus deeper on writing code for one of the topics (like Turtle charts or tracing recursive calls)?