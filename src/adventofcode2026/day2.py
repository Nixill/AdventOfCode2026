#!/usr/bin/env python
from adventofcoderunner import dayrunner

PATH = {s: i for i, s in enumerate('roygbv')}

class Day2(dayrunner.DayCode):
  def run(self) -> dayrunner.RunResult:
    last = 0
    pos1 = 0
    pos2a = 0 # Move to nearest. Tie: Move right.
    pos2b = 0 # Move to nearest. Tie: Move left.
    dist2 = 0 # Move to nearest. Track total distance moved. Tie: Doesn't matter.

    for s in self.input.all_remaining_content():
      nxt = PATH[s]
      mover = ((nxt - last) % 6) or 6
      last = nxt
      pos1 += mover

      # Guessing time!
      if mover == 6:
        pass
      elif mover > 3:
        mover = 6 - mover
        pos2a -= mover
        pos2b -= mover
        dist2 += mover
      elif mover == 3:
        pos2a += 3
        pos2b -= 3
        dist2 += 3
      else:
        pos2a += mover
        pos2b += mover
        dist2 += mover

    print(f"Other part 2 guesses: A: {pos2a} / B: {pos2b}")

    return dayrunner.RunResult(
      part_1_answer=pos1,
      part_2_answer=dist2,
    )

if __name__ == '__main__':
  dayrunner.run_code_for_day(Day2, 2)
