from yahtzee import Yahtzee

# These unit tests can be run using the pytest framework
# available from http://pytest.org/

def test_chance_scores_sum_of_all_dice():
        expected = 15

        throw1 = Yahtzee(2,3,4,5,1)
        throw2 = Yahtzee(3,3,4,5,1)

        throw1result = throw1.chance()
        assert expected == throw1result

        throw2result = throw2.chance()
        assert 16 == throw2result
  

def test_yahtzee_scores_50():
        throw1 = Yahtzee(4,4,4,4,4)
        throw1expected = 50

        throw2 = Yahtzee(6,6,6,6,6)
        throw2expected = 50

        throw3 = Yahtzee(6,6,6,6,3)
        throw3expected = 0

        assert throw1.yahtzee() == throw1expected
        assert throw2.yahtzee() == throw2expected
        assert throw3.yahtzee() == throw3expected
  

def test_ones():
        throw1 = Yahtzee(1,2,3,4,5)
        throw1expected = 1

        throw2 = Yahtzee(1,2,1,4,5)
        throw2expected = 2

        throw3 = Yahtzee(6,2,2,4,5)
        throw3expected = 0

        throw4 = Yahtzee(1,2,1,1,1)
        throw4expected = 4

        assert throw1.ones() == throw1expected
        assert throw2.ones() == throw2expected
        assert throw3.ones() == throw3expected
        assert throw4.ones() == throw4expected
  

def test_2s():
        throw1 = Yahtzee(1,2,3,2,6)
        throw1expected = 4

        throw2 = Yahtzee(2,2,2,2,2)
        throw2expected = 10

        assert throw1.twos() == throw1expected
        assert throw2.twos() == throw2expected


def test_threes():
        throw1 = Yahtzee(1,2,3,2,3)
        throw1expected = 6

        throw2 = Yahtzee(2,3,3,3,3)
        throw2expected = 12

        assert throw1.threes() == throw1expected
        assert throw2.threes() == throw2expected
  

def test_fours():
        throw1 = Yahtzee(4,4,4,5,5)
        throw1expected = 12

        throw2 = Yahtzee(4,4,5,5,5)
        throw2expected = 8

        throw3 = Yahtzee(4,5,5,5,5)
        throw3expected = 4

        assert throw1.fours() == throw1expected
        assert throw2.fours() == throw2expected
        assert throw3.fours() == throw3expected
  

def test_fives():
        assert 10 == Yahtzee(4,4,4,5,5).fives()
        assert 15 == Yahtzee(4,4,5,5,5).fives()
        assert 20 == Yahtzee(4,5,5,5,5).fives()
  

def test_sixes_test():
        assert 0 == Yahtzee(4,4,4,5,5).sixes()
        assert 6 == Yahtzee(4,4,6,5,5).sixes()
        assert 18 == Yahtzee(6,5,6,6,5).sixes()
  

def test_one_pair():
        throw1 = Yahtzee(3,4,3,5,6)
        throw1expected = 6

        throw2 = Yahtzee(5,3,3,3,5)
        throw2expected = 10

        throw3 = Yahtzee(5,3,6,6,5)
        throw3expected = 12

        assert throw1.one_pair() == throw1expected
        assert throw2.one_pair() == throw2expected
        assert throw3.one_pair() == throw3expected
  

def test_two_pair():
        throw1 = Yahtzee(3,3,5,4,5)
        throw1expected = 16

        throw2 = Yahtzee(3,3,5,5,5)
        throw2expected = 0

        assert throw1.two_pair() == throw1expected
        assert throw2.two_pair() == throw2expected
  

def test_three_of_a_kind():
        throw1 = Yahtzee(3,3,3,4,5)
        throw1expected = 9

        throw2 = Yahtzee(5,3,5,4,5)
        throw2expected = 15

        throw3 = Yahtzee(3,3,3,3,5)
        throw3expected = 0

        assert throw1.three_of_a_kind() == throw1expected
        assert throw2.three_of_a_kind() == throw2expected
        assert throw3.three_of_a_kind() == throw3expected
  

def test_four_of_a_knd():
        throw1 = Yahtzee(3,3,3,3,5)
        throw1expected = 12

        throw2 = Yahtzee(5,5,5,4,5)
        throw2expected = 20

        throw3 = Yahtzee(3,3,3,3,3)
        throw3expected = 0

        assert throw1.four_of_a_kind() == throw1expected
        assert throw2.four_of_a_kind() == throw2expected
        assert throw3.four_of_a_kind() == throw3expected
  

def test_small_straight():
        throw1 = Yahtzee(1,2,3,4,5)
        throw1expected = 15

        throw2 = Yahtzee(2,3,4,5,1)
        throw2expected = 15

        throw3 = Yahtzee(1,2,2,4,5)
        throw3expected = 0

        assert throw1.small_straight() == throw1expected
        assert throw2.small_straight() == throw2expected
        assert throw3.small_straight() == throw3expected
  

def test_large_straight():
        throw1 = Yahtzee(6,2,3,4,5)
        throw1expected = 20

        throw2 = Yahtzee(2,3,4,5,6)
        throw2expected = 20

        throw3 = Yahtzee(1, 2, 2, 4, 5)
        throw3expected = 0

        assert throw1.large_straight() == throw1expected
        assert throw2.large_straight() == throw2expected
        assert throw3.large_straight() == throw3expected
  

def test_full_house():
        throw1 = Yahtzee(6,2,2,2,6)
        throw1expected = 18

        throw2 = Yahtzee(2,3,4,5,6)
        throw2expected = 0

        assert throw1.full_house() == throw1expected
        assert throw2.full_house() == throw2expected
   
