class Yahtzee:

    def __init__(self, d1, d2, d3, d4, d5):
        self.dice = [d1, d2, d3, d4, d5]
        self.dice.sort()

    def get_points_by_pips(self, pips):
        return self.dice.count(pips) * pips


    def chance(self):
        return sum(self.dice)

    def yahtzee(self):
        if len(set(self.dice)) == 1:
            return 50
        return 0

    def one_pair(self):
        for die in reversed(self.dice):
            if self.dice.count(die) == 2:
                return die * 2

        return 0

    def two_pair(self):
        count = 0
        score = 0

        for die in set(self.dice):
            if self.dice.count(die) == 2:
                count += 1
                score += die
                    
        if count == 2:
            return score * 2
        else:
            return 0

    def three_of_a_kind(self):
        for die in set(self.dice):
            if self.dice.count(die) == 3:
                return die * 3
        return 0

    def four_of_a_kind(self):
        for die in set(self.dice):
            if self.dice.count(die) == 4:
                return die * 4
        return 0
    

    def small_straight(self):
        if self.dice == [1, 2, 3, 4, 5]:
            return 15
        return 0
    

    def large_straight(self):
        if self.dice == [2, 3, 4, 5, 6]:
            return 20
        return 0
    

    def full_house(self):
        _2 = False
        _3 = False
        score = 0

        for die in set(self.dice):
            if self.dice.count(die) == 3:
                _3 = True
                score += die * 3
            if self.dice.count(die) == 2:
                _2 = True
                score += die * 2

        if _2 and _3:
            return score
        else:
            return 0
