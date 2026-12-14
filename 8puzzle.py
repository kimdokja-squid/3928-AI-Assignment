import heapq

GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def manhattan(state):
    dist = 0
    for idx, tile in enumerate(state):
        if tile != 0:
            goal_idx = tile - 1
            dist += abs(idx // 3 - goal_idx // 3) + abs(idx % 3 - goal_idx % 3)
    return dist


def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inversions = sum(
        1 for i in range(len(tiles)) for j in range(i + 1, len(tiles))
        if tiles[i] > tiles[j]
    )
    return inversions % 2 == 0


def neighbors(state):
    blank = state.index(0)
    r, c = divmod(blank, 3)
    moves = {"Up": (-1, 0), "Down": (1, 0), "Left": (0, -1), "Right": (0, 1)}
    for name, (dr, dc) in moves.items():
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new = list(state)
            swap = nr * 3 + nc
            new[blank], new[swap] = new[swap], new[blank]
            yield name, tuple(new)


def solve(start):
    counter = 0
    open_list = [(manhattan(start), 0, counter, start)]
    came_from = {start: (None, None)}
    g_cost = {start: 0}

    while open_list:
        _, g, _, current = heapq.heappop(open_list)
        if current == GOAL:
            path = []
            while came_from[current][0] is not None:
                prev, move = came_from[current]
                path.append((move, current))
                current = prev
            path.reverse()
            return path
        if g > g_cost[current]:
            continue
        for move, nxt in neighbors(current):
            ng = g + 1
            if nxt not in g_cost or ng < g_cost[nxt]:
                g_cost[nxt] = ng
                came_from[nxt] = (current, move)
                counter += 1
                heapq.heappush(open_list, (ng + manhattan(nxt), ng, counter, nxt))
    return None


def print_state(state):
    for r in range(3):
        print(" ".join(str(t) if t != 0 else "_" for t in state[r * 3:r * 3 + 3]))
    print()


def read_state():
    print("Enter the puzzle one number at a time (1 to 9, where 9 is the blank).")
    state = []
    while len(state) < 9:
        try:
            n = int(input(f"Tile {len(state) + 1} of 9: "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if n < 1 or n > 9:
            print("Number must be between 1 and 9.")
        elif n % 9 in state:
            print("That number is already used.")
        else:
            state.append(n % 9)
    return tuple(state)


def make_solvable(state):
    s = list(state)
    idx = [i for i, t in enumerate(s) if t != 0]
    s[idx[0]], s[idx[1]] = s[idx[1]], s[idx[0]]
    return tuple(s)


def main():
    start = read_state()
    print("\nEntered state:")
    print_state(start)
    if not is_solvable(start):
        start = make_solvable(start)
        print("This arrangement cannot be solved, so two tiles were swapped to make it solvable:")
        print_state(start)

    path = solve(start)
    if not path:
        print("Already at the goal state.")
        return
    print(f"Solved in {len(path)} moves.\n")
    for i, (move, state) in enumerate(path, 1):
        print(f"Step {i}: Move blank {move}")
        print_state(state)


if __name__ == "__main__":
    main()