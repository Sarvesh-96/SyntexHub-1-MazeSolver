"""
================================================================
  MAZE SOLVER — A* SEARCH ALGORITHM  (pyamaze)
  Syntecxhub AI Internship — Week 1, Project 1
================================================================
  Reference : https://youtu.be/W9zSr9jnoqY
  Library   : pyamaze  (pip install pyamaze)
  Algorithm : A* Search  |  Heuristic: Manhattan Distance
  Author    : Sarvesh
================================================================

  VISUALIZATION
  ─────────────
  Cyan   squares  : every cell A* explored (search cloud)
  Yellow squares  : shortest path cells (overwrites cyan)
  Green  arrow    : START cell  — bottom-right (m.rows, m.cols)
  Red    arrow    : GOAL  cell  — top-left     (1, 1)
================================================================
"""

from pyamaze import maze, agent, textLabel, COLOR
from queue import PriorityQueue


# ════════════════════════════════════════════════════════════
#  HEURISTIC — Manhattan Distance
# ════════════════════════════════════════════════════════════

def h(cell1, cell2):
    """h(n) = |Δrow| + |Δcol|  — admissible for 4-dir grids."""
    return abs(cell1[0] - cell2[0]) + abs(cell1[1] - cell2[1])


# ════════════════════════════════════════════════════════════
#  A* ALGORITHM
# ════════════════════════════════════════════════════════════

def aStar(m):
    """
    A* Search on a pyamaze maze.

    Start : (m.rows, m.cols)  — bottom-right
    Goal  : (1, 1)            — top-left

    Returns
    ───────
    aSearched : list   cells expanded in order (Agent A / search)
    aPath     : dict   {child → parent}  backward parent map
    pathLen   : int    number of cells in shortest path
    """
    start = (m.rows, m.cols)
    goal  = (1, 1)

    g_score = {cell: float('inf') for cell in m.grid}
    g_score[start] = 0
    f_score = {cell: float('inf') for cell in m.grid}
    f_score[start] = h(start, goal)

    open_set = PriorityQueue()
    open_set.put((f_score[start], h(start, goal), start))

    aPath     = {}
    aSearched = []

    while not open_set.empty():
        current = open_set.get()[2]
        aSearched.append(current)
        if current == goal:
            break
        for d in 'ESNW':
            if m.maze_map[current][d] == True:
                if   d == 'E': child = (current[0],     current[1] + 1)
                elif d == 'W': child = (current[0],     current[1] - 1)
                elif d == 'N': child = (current[0] - 1, current[1])
                elif d == 'S': child = (current[0] + 1, current[1])
                tg = g_score[current] + 1
                tf = tg + h(child, goal)
                if tf < f_score[child]:
                    g_score[child] = tg
                    f_score[child] = tf
                    open_set.put((tf, h(child, goal), child))
                    aPath[child] = current

    # Count path length
    pathLen, cell = 0, goal
    while cell != start:
        pathLen += 1
        cell = aPath[cell]
    pathLen += 1

    return aSearched, aPath, pathLen


# ════════════════════════════════════════════════════════════
#  MAIN
# ════════════════════════════════════════════════════════════

if __name__ == '__main__':

    # ── 1. Create maze ────────────────────────────────────────
    m = maze(10, 10)
    m.CreateMaze(loopPercent=0, theme=COLOR.dark)

    # ── 2. Centre window on screen ────────────────────────────
    # m._win  is the real Tkinter Tk() root (maze does NOT
    # inherit Tk — confirmed from pyamaze source inspection).
    try:
        win = m._win
        win.update_idletasks()
        sw = win.winfo_screenwidth()
        sh = win.winfo_screenheight()
        ww = win.winfo_reqwidth()
        wh = win.winfo_reqheight()
        x  = max(0, (sw - ww) // 2)
        y  = max(0, (sh - wh) // 2)
        win.geometry(f'{ww}x{wh}+{x}+{y}')
    except Exception as e:
        print(f'[centering skipped: {e}]')

    # ── 3. Run A* ─────────────────────────────────────────────
    aSearched, aPath, pathLen = aStar(m)

    # ── 4. Agents ─────────────────────────────────────────────

    # Agent A — search cloud  (cyan hollow squares)
    # Visits every cell A* explored; starts at default = start.
    a = agent(m,
              footprints=True, shape='square',
              color=COLOR.cyan, filled=False)

    # Agent C — shortest path  (yellow solid squares)
    # ONLY agent at (1,1) → no two-agent conflict → full trace.
    # filled=True leaves solid yellow footprints matching the
    # style of the cyan search boxes — same size, solid colour.
    c = agent(m, 1, 1,
              footprints=True, shape='square',
              color=COLOR.yellow, filled=True)

    # ── 5. Animate ────────────────────────────────────────────
    m.tracePath({a: aSearched}, delay=20)    # search  (fast)
    m.tracePath({c: aPath},     delay=100)   # path    (slower)

    # ── 6. Start / End markers  (drawn after animation) ───────
    # m._win.after() schedules the callback in the Tkinter event
    # loop once all animation frames have fired.  Agents created
    # inside this callback appear on top of all footprints.
    anim_ms = 20 * len(aSearched) + 100 * pathLen + 800

    def mark_endpoints():
        """Draw green (start) and red (goal) arrow markers."""
        # Green arrow at START cell  (bottom-right)
        agent(m, m.rows, m.cols,
              shape='arrow', color='green', filled=True)
        # Red arrow at GOAL cell  (top-left)
        agent(m, 1, 1,
              shape='arrow', color='red', filled=True)

    m._win.after(anim_ms, mark_endpoints)   # ← m._win, not m

    # ── 7. Info labels ────────────────────────────────────────
    textLabel(m, 'A Star Path Length',   pathLen)
    textLabel(m, 'A Star Search Length', len(aSearched))
    textLabel(m, 'START', f'({m.rows},{m.cols}) — Bottom-Right')
    textLabel(m, 'GOAL',  '(1,1) — Top-Left')

    # ── 8. Run ────────────────────────────────────────────────
    m.run()
