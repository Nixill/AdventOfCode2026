#!/usr/bin/env python
from typing import NamedTuple

from adventofcoderunner import dayrunner

from nixill.coord import ICoord, ICoordDirection

class D3Square(NamedTuple):
  """A square in the grid. Defined by its first two points clockwise."""
  p1: ICoord
  """The first encountered point."""
  p2: ICoord
  """
  The second encountered point. In a well-formed square, this will be to the right of, and either
  below or vertically aligned with, p1.
  """

  @property
  def p3(self) -> ICoord:
    """The opposite corner of the square from p1."""
    return self.p1.rotate_left(self.p2)

  @property
  def p4(self) -> ICoord:
    """The opposite corner of the square from p2."""
    return self.p2.rotate_right(self.p1)

  def is_trivial(self) -> bool:
    """
    A square is 'trivial' if its two defining corners are the same.
    """
    return self.p1 == self.p2

  def is_orthagonal(self) -> bool:
    """
    A square is 'orthagonal' if its two defining corners are along the X or Y axes.
    """
    return (self.p1.x == self.p2.x or self.p1.y == self.p2.y)

  def is_well_formed(self) -> bool:
    """
    A square is 'well-formed' if p1 is the topmost corner of the square (top-left if it is orthagonal).
    """
    if self.p1 == self.p2: return True
    if self.p1.x <= self.p2.x: return False
    if self.p1.y < self.p2.y: return False
    return True

  def get_well_formed(self) -> D3Square:
    """
    Returns the 'well-formed' version of this square.
    """
    direction = (self.p2 - self.p1).direction
    match direction:
      case ICoordDirection.CENTER | ICoordDirection.EAST | ICoordDirection.SOUTH_EAST:
        return self
      case ICoordDirection.SOUTH | ICoordDirection.SOUTH_WEST:
        return D3Square(self.p4, self.p1)
      case ICoordDirection.WEST | ICoordDirection.NORTH_WEST:
        return D3Square(self.p3, self.p4)
      case ICoordDirection.NORTH | ICoordDirection.NORTH_EAST:
        return D3Square(self.p2, self.p3)

class Day3(dayrunner.DayCode):
  corners: set[ICoord]
  squares: set[D3Square]

  square_count: int
  ortho_square_count: int

  def __init__(self, input: dayrunner.InputFile):
    self.corners = set()
    self.squares = set()
    self.square_count = 0
    self.ortho_square_count = 0
    super().__init__(input)

  def run(self) -> dayrunner.RunResult:
    for y, ly in enumerate(self.input.all_lines()):
      for x, cx in enumerate(ly):
        if cx == '#':
          self.corners.add(ICoord(x, y))

    self.get_squares()

    return dayrunner.RunResult(
      part_1_answer=self.ortho_square_count,
      part_2_answer=self.square_count,
    )

  def get_squares(self) -> None:
    corners = set(self.corners)
    self.squares = set[D3Square]()
    self.square_count = 0
    self.ortho_square_count = 0

    while len(corners) >= 4:
      p1 = corners.pop()
      for p2 in corners:
        ps = D3Square(p1, p2)
        if ps.p3 not in corners or ps.p4 not in corners: continue
        square = ps.get_well_formed()
        self.squares.add(square)
        self.square_count += 1
        if square.is_orthagonal():
          self.ortho_square_count += 1

if __name__ == '__main__':
  dayrunner.run_code_for_day(Day3, 3)
