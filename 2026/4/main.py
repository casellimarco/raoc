from aocd import data
from dataclasses import dataclass

@dataclass
class Barcode:
    code: str

    def score(self):
        for i in range(1, len(self.code)):
            if self._check(i):
                return i
        return len(self.code)

    def _check(self, i):
        gen, tail = list(self.code[:i]), self.code[i:]
        while tail:
            head, tail = tail[:i], tail[i:]
            for pos, (c_gen, c_head) in enumerate(zip(gen, head)):
                if c_head == "?" or c_gen == c_head:
                    continue
                if c_gen == "?":
                    gen[pos] = c_head
                    continue
                return False
        return True

part1 = 0
part2_code = ""
for code in data.splitlines():
    part1 += Barcode(code).score() 
    part2_code += code

print("Part 1:", part1) 
print("Part 2:", Barcode(part2_code).score())