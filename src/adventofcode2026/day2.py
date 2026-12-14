#!/usr/bin/env python
from adventofcoderunner import dayrunner

class Day2(dayrunner.DayCode):
  def run(self) -> dayrunner.RunResult:
    return dayrunner.RunResult(
      part_1_answer=None,
      part_2_answer=None,
    )

if __name__ == '__main__':
  dayrunner.run_code_for_day(Day2, 2)
