from re import findall


class Yahtzee:

    def __init__(self, d1, d2, d3, d4, d5):
        self.dice = [0]*5
        self.dice[0] = d1
        self.dice[1] = d2
        self.dice[2] = d3
        self.dice[3] = d4
        self.dice[4] = d5

    def chance(self):
        return sum(self.dice)

    def yahtzee(self):
        if len(set(self.dice)) == 1:
            return 50
        return 0

    def count(self, eyes):
        return self.dice.count(eyes) * eyes

    def ones(self):
        return self.count(1)

    def twos(self):
        return self.count(2)

    def threes(self):
        return self.count(3)
    
    def fours(self):
        return self.count(4)

    def fives(self):
        return self.count(5)

    def sixes(self):
        return self.count(6)

    def one_pair(self):
        self.dice.sort()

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
    

    @staticmethod
    def smallStraight( d1,  d2,  d3,  d4,  d5):
        tallies = [0]*6
        tallies[d1-1] += 1
        tallies[d2-1] += 1
        tallies[d3-1] += 1
        tallies[d4-1] += 1
        tallies[d5-1] += 1
        if (tallies[0] == 1 and
            tallies[1] == 1 and
            tallies[2] == 1 and
            tallies[3] == 1 and
            tallies[4] == 1):
            return 15
        return 0
    

    @staticmethod
    def largeStraight( d1,  d2,  d3,  d4,  d5):
        tallies = [0]*6
        tallies[d1-1] += 1
        tallies[d2-1] += 1
        tallies[d3-1] += 1
        tallies[d4-1] += 1
        tallies[d5-1] += 1
        if (tallies[1] == 1 and
            tallies[2] == 1 and
            tallies[3] == 1 and
            tallies[4] == 1
            and tallies[5] == 1):
            return 20
        return 0
    

    @staticmethod
    def fullHouse( d1,  d2,  d3,  d4,  d5):
        tallies = []
        _2 = False
        i = 0
        _2_at = 0
        _3 = False
        _3_at = 0

        tallies = [0]*6
        tallies[d1-1] += 1
        tallies[d2-1] += 1
        tallies[d3-1] += 1
        tallies[d4-1] += 1
        tallies[d5-1] += 1

        for i in range(6):
            if (tallies[i] == 2): 
                _2 = True
                _2_at = i+1
            

        for i in range(6):
            if (tallies[i] == 3): 
                _3 = True
                _3_at = i+1
            

        if (_2 and _3):
            return _2_at * 2 + _3_at * 3
        else:
            return 0
