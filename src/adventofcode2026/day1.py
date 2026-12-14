#!/usr/bin/env python
from adventofcoderunner import dayrunner
from collections import Counter
from functools import reduce
import operator

class Day1(dayrunner.DayCode):
  def run(self) -> dayrunner.RunResult:
    numbers = Counter(int(n) for n in self.input.all_lines())
    numbers_sorted = sorted(numbers.items(), key=lambda i: i[1], reverse=True)

    part_1_answer = reduce(operator.mul, (i[0] for i in numbers_sorted[:3]))
    part_2_answer = reduce(operator.mul, (i[0] for i in numbers_sorted[-3:]))

    return dayrunner.RunResult(
      part_1_answer=part_1_answer,
      part_2_answer=part_2_answer,
    )

if __name__ == '__main__':
  dayrunner.run_code_for_day(Day1, 1)
