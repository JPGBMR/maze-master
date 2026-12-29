import random
import sys
from types import SimpleNamespace
from unittest.mock import patch

# main initializes Pygame on import. The grid logic needs no display or audio.
with patch.dict(sys.modules, {"pygame": SimpleNamespace(init=lambda: None)}):
    import main


def test_shortest_path_around_a_wall():
    # The bottom row is also open but takes two extra moves.
    maze = [
        [0, 1, 0],
        [0, 0, 0],
        [0, 0, 0],
    ]

    path = main.a_star(maze, (0, 0), (0, 2))

    assert path == [(1, 0), (1, 1), (1, 2), (0, 2)]


def test_diagonal_gap_is_not_a_path():
    maze = [[0, 1], [1, 0]]
    assert main.a_star(maze, (0, 0), (1, 1)) == []


def test_moves_respect_walls_and_limits_on_rectangular_grid():
    maze = [[0, 0, 0], [0, 1, 0]]
    start = (0, 1)
    assert main.is_valid_move(start, (0, 1), maze)
    assert not main.is_valid_move(start, (1, 0), maze)
    assert not main.is_valid_move(start, (-1, 0), maze)
    assert not main.is_valid_move((0, 2), (0, 1), maze)


def test_generated_maze_has_a_route_between_opposite_corners():
    with patch.object(main, "random", random.Random(42)):
        maze = main.generate_maze(7, 5)

    assert len(maze) == 5
    assert all(len(row) == 7 for row in maze)
    path = main.a_star(maze, (0, 0), (4, 6))
    assert path and path[-1] == (4, 6)
    previous = (0, 0)
    for row, col in path:
        assert maze[row][col] == 0
        assert abs(row - previous[0]) + abs(col - previous[1]) == 1
        previous = (row, col)
