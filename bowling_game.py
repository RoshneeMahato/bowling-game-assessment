class BowlingGame:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        if pins < 0 or pins > 10:
            raise ValueError("Invalid number of pins")
        self.rolls.append(pins)

    def score(self):
        score = 0
        index = 0

        for frame in range(10):
            if self.rolls[index] == 10:
                score += 10 + self.rolls[index + 1] + self.rolls[index + 2]
                index += 1
            elif self.rolls[index] + self.rolls[index + 1] == 10:
                score += 10 + self.rolls[index + 2]
                index += 2
            else:
                score += self.rolls[index] + self.rolls[index + 1]
                index += 2

        return score