#!/usr/bin/env python
from typing import Generator, NamedTuple

from adventofcoderunner import dayrunner

class D3OSquare(NamedTuple):
  """A square in the grid."""
  t: int
  """Top coordinate."""
  l: int
  """Left coordinate."""
  s: int
  """Size of the square (b - t)"""

  @property
  def b(self):
    """Bottom coordinate."""
    return self.t + self.s

  @property
  def r(self):
    """Right coordinate."""
    return self.l + self.s

class Day3(dayrunner.DayCode):
  def run(self) -> dayrunner.RunResult:
    grid: list[str] = list(self.input.all_lines())
    squares = list(get_squares(grid))

    return dayrunner.RunResult(
      part_1_answer=len(squares),
      part_2_answer=None,
    )

def get_squares(grid: list[str]) -> Generator[D3OSquare]:
  height = len(grid)

  for t in range(height - 1):
    line: str = grid[t]
    width = len(line)

    for l in range(width - 1):
      char = line[l]
      if char != '#':
        continue

      max_square_size = min(
        width - l,
        height - t
      )

      for s in range(1, max_square_size):
        r = l + s
        b = t + s

        if all([
          grid[t][r] == '#',
          grid[b][l] == '#',
          grid[b][r] == '#',
        ]):
          yield D3OSquare(t, b, s)


if __name__ == '__main__':
  dayrunner.run_code_for_day(Day3, 3)
