#!/usr/bin/env python
from collections import Counter

from adventofcoderunner import dayrunner

PATH = {s: i for i, s in enumerate('roygbv')}
SORT_KEYS = {s: i+1 for i, s in enumerate('oygbvr')}

class Day2(dayrunner.DayCode):
  def run(self) -> dayrunner.RunResult:
    input = self.input.all_remaining_content()

    return dayrunner.RunResult(
      part_1_answer=get_distance(input),
      part_2_answer=get_distance(sorted(input, key=lambda s: SORT_KEYS[s], reverse=True)),
    )

def get_distance(input):
  pos = 0
  last = 0
  for s in input:
    nxt = PATH[s]
    mover = ((nxt - last) % 6) or 6
    last = nxt
    pos += mover
  return pos

if __name__ == '__main__':
  dayrunner.run_code_for_day(Day2, 2)
