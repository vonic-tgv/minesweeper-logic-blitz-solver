import os
import sys
sys.setrecursionlimit(100000)

def solve_component(cells, cons):
  n = len(cells)
  cell_cons = [[] for _ in range(n)]
  for ci in range(len(cons)):
    for cell in cons[ci][0]:
      cell_cons[cell].append(ci)
  assign = [-1] * n
  need = [c[1] for c in cons]
  rem = [len(c[0]) for c in cons]
  possible = [dict() for _ in range(n)]
  counts = set()
  def set_cell(cell, val, trail):
    assign[cell] = val
    trail.append(cell)
    for ci in cell_cons[cell]:
      rem[ci] -= 1
      need[ci] -= val
  def undo(trail):
    for cell in reversed(trail):
      val = assign[cell]
      for ci in cell_cons[cell]:
        rem[ci] += 1
        need[ci] += val
      assign[cell] = -1
  def dfs(done):
    trail = []
    while True:
      forced = None
      bad = False
      for ci in range(len(cons)):
        if need[ci] < 0 or need[ci] > rem[ci]:
          bad = True
          break
        if rem[ci] and (need[ci] == 0 or need[ci] == rem[ci]):
          forced = (cons[ci][0], 1 if need[ci] else 0)
          break
      if bad:
        undo(trail)
        return
      if forced is None:
        break
      for cell in forced[0]:
        if assign[cell] == -1:
          set_cell(cell, forced[1], trail)
          done += 1
    if done == n:
      total = sum(assign)
      counts.add(total)
      for cell in range(n):
        bit = 1 if assign[cell] else 2
        possible[cell][total] = possible[cell].get(total, 0) | bit
      undo(trail)
      return
    best_cell = -1
    best_rem = 999
    for ci in range(len(cons)):
      if rem[ci] and rem[ci] < best_rem:
        for cell in cons[ci][0]:
          if assign[cell] == -1:
            best_cell = cell
            best_rem = rem[ci]
            break
    if best_cell == -1:
      best_cell = assign.index(-1)
    for val in (0, 1):
      branch = []
      set_cell(best_cell, val, branch)
      dfs(done + 1)
      undo(branch)
    undo(trail)
  dfs(0)
  return counts, possible

def solve_board(R, C, M, grid):
  flags = sum(row.count('F') for row in grid)
  cons_all = []
  frontier = set()
  for r in range(R):
    for c in range(C):
      ch = grid[r][c]
      if ch.isdigit():
        unknown = []
        adj_flags = 0
        for dr in (-1, 0, 1):
          for dc in (-1, 0, 1):
            rr = r + dr
            cc = c + dc
            if 0 <= rr < R and 0 <= cc < C:
              if grid[rr][cc] == '?':
                unknown.append(rr * C + cc)
              elif grid[rr][cc] == 'F':
                adj_flags += 1
        if unknown:
          cons_all.append((tuple(unknown), int(ch) - adj_flags))
          frontier.update(unknown)
  unknown_cells = []
  for r in range(R):
    for c in range(C):
      if grid[r][c] == '?':
        unknown_cells.append(r * C + c)
  interior = [cell for cell in unknown_cells if cell not in frontier]
  cell_to_cons = {}
  for ci in range(len(cons_all)):
    for cell in cons_all[ci][0]:
      cell_to_cons.setdefault(cell, []).append(ci)
  seen = set()
  components = []
  for start in frontier:
    if start in seen:
      continue
    stack = [start]
    comp_cells = set()
    comp_cons = set()
    while stack:
      cell = stack.pop()
      if cell in comp_cells:
        continue
      comp_cells.add(cell)
      for ci in cell_to_cons[cell]:
        if ci not in comp_cons:
          comp_cons.add(ci)
          stack.extend(cons_all[ci][0])
    seen |= comp_cells
    cells = sorted(comp_cells)
    local = {}
    for i in range(len(cells)):
      local[cells[i]] = i
    cons = []
    for ci in comp_cons:
      members = tuple(local[x] for x in cons_all[ci][0])
      cons.append((members, cons_all[ci][1]))
    counts, possible = solve_component(cells, cons)
    components.append((cells, counts, possible))
  target = M - flags
  I = len(interior)
  k = len(components)
  pref = [{0}]
  for comp in components:
    pref.append({a + b for a in pref[-1] for b in comp[1]})
  suff = [None] * (k + 1)
  suff[k] = {0}
  for i in range(k - 1, -1, -1):
    suff[i] = {a + b for a in components[i][1] for b in suff[i + 1]}
  mines = 0
  safe = 0
  for i in range(k):
    cells, counts, possible = components[i]
    others = {a + b for a in pref[i] for b in suff[i + 1]}
    feasible = set()
    for cnt in counts:
      for o in others:
        if 0 <= target - cnt - o <= I:
          feasible.add(cnt)
          break
    for cell_possible in possible:
      mask = 0
      for cnt in feasible:
        mask |= cell_possible.get(cnt, 0)
      if mask == 1:
        mines += 1
      elif mask == 2:
        safe += 1
  if I:
    interior_counts = [target - total for total in pref[k] if 0 <= target - total <= I]
    if interior_counts and all(v == I for v in interior_counts):
      mines += I
    elif interior_counts and all(v == 0 for v in interior_counts):
      safe += I
  return mines, safe

def main():
  inp = '/input/input.txt'
  out = '/output/output.txt'
  if os.path.exists(inp):
    text = open(inp).read()
  elif len(sys.argv) > 1:
    text = open(sys.argv[1]).read()
    out = sys.argv[2] if len(sys.argv) > 2 else 'output.txt'
  elif os.path.exists('input.txt'):
    text = open('input.txt').read()
    out = 'output.txt'
  else:
    text = sys.stdin.read()
    out = None
  toks = text.split()
  if not toks:
    return
  it = iter(toks)
  t = int(next(it))
  answers = []
  for _ in range(t):
    R = int(next(it))
    C = int(next(it))
    M = int(next(it))
    grid = [next(it) for _ in range(R)]
    a, b = solve_board(R, C, M, grid)
    answers.append(str(a) + ' ' + str(b))
  result = '\n'.join(answers) + '\n'
  if out is None:
    sys.stdout.write(result)
  else:
    d = os.path.dirname(out)
    if d:
      os.makedirs(d, exist_ok=True)
    open(out, 'w').write(result)

if __name__ == '__main__':
  main()
