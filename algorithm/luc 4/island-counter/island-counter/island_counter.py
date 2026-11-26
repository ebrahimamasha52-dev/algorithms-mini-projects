from collections import deque

FOUR = [(1, 0), (-1, 0), (0, 1), (0, -1)]
EIGHT = FOUR + [(1, 1), (1, -1), (-1, 1), (-1, -1)]


def _directions(diagonal):
    return EIGHT if diagonal else FOUR


def count_islands_bfs(grid, diagonal=False):
    return label_islands(grid, diagonal)[1]


def count_islands_dfs(grid, diagonal=False):
    if not grid or not grid[0]:
        return 0
    rows, cols = len(grid), len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    dirs = _directions(diagonal)
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and not visited[r][c]:
                count += 1
                visited[r][c] = True
                stack = [(r, c)]
                while stack:
                    x, y = stack.pop()
                    for dx, dy in dirs:
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < rows and 0 <= ny < cols
                                and grid[nx][ny] == 1 and not visited[nx][ny]):
                            visited[nx][ny] = True
                            stack.append((nx, ny))
    return count


def label_islands(grid, diagonal=False):
    if not grid or not grid[0]:
        return [], 0
    rows, cols = len(grid), len(grid[0])
    labels = [[0] * cols for _ in range(rows)]
    dirs = _directions(diagonal)
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1 and labels[r][c] == 0:
                count += 1
                labels[r][c] = count
                queue = deque([(r, c)])
                while queue:
                    x, y = queue.popleft()
                    for dx, dy in dirs:
                        nx, ny = x + dx, y + dy
                        if (0 <= nx < rows and 0 <= ny < cols
                                and grid[nx][ny] == 1 and labels[nx][ny] == 0):
                            labels[nx][ny] = count
                            queue.append((nx, ny))
    return labels, count


def parse_grid(text):
    return [[1 if ch in "1#" else 0 for ch in line.strip()]
            for line in text.strip().splitlines()]


def main():
    import sys
    if len(sys.argv) != 2:
        print("usage: python island_counter.py <grid_file>")
        sys.exit(1)
    with open(sys.argv[1]) as f:
        grid = parse_grid(f.read())
    print("islands (BFS):", count_islands_bfs(grid))
    print("islands (DFS):", count_islands_dfs(grid))
    print("islands with diagonals:", count_islands_bfs(grid, diagonal=True))


if __name__ == "__main__":
    main()
