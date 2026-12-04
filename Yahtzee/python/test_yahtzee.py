from yahtzee import Yahtzee

# These unit tests can be run using the pytest framework
# available from http://pytest.org/

def test_chance():
        throw1 = Yahtzee(2,3,4,5,1)
        throw1expected = 15

        throw2 = Yahtzee(3,3,4,5,1)
        throw2expected = 16

        assert throw1.chance() == throw1expected
        assert throw2.chance() == throw2expected

def test_yahtzee():
        throw1 = Yahtzee(4,4,4,4,4)
        throw1expected = 50

        throw2 = Yahtzee(6,6,6,6,6)
        throw2expected = 50

        throw3 = Yahtzee(6,6,6,6,3)
        throw3expected = 0

        assert throw1.yahtzee() == throw1expected
        assert throw2.yahtzee() == throw2expected
        assert throw3.yahtzee() == throw3expected
  

def test_points_by_pips_ones():
        pips = 1

        throw1 = Yahtzee(1,2,3,4,5)
        throw1expected = 1

        throw2 = Yahtzee(1,2,1,4,5)
        throw2expected = 2

        throw3 = Yahtzee(6,2,2,4,5)
        throw3expected = 0

        throw4 = Yahtzee(1,2,1,1,1)
        throw4expected = 4

        assert throw1.get_points_by_pips(pips) == throw1expected
        assert throw2.get_points_by_pips(pips) == throw2expected
        assert throw3.get_points_by_pips(pips) == throw3expected
        assert throw4.get_points_by_pips(pips) == throw4expected

def test_points_by_pips_twos():
        pips = 2

        throw1 = Yahtzee(1,2,3,2,6)
        throw1expected = 4

        throw2 = Yahtzee(2,2,2,2,2)
        throw2expected = 10

        assert throw1.get_points_by_pips(pips) == throw1expected
        assert throw2.get_points_by_pips(pips) == throw2expected

def test_points_by_pips_threes():
        pips = 3
        throw1 = Yahtzee(1,2,3,2,3)
        throw1expected = 6

        throw2 = Yahtzee(2,3,3,3,3)
        throw2expected = 12

        assert throw1.get_points_by_pips(pips) == throw1expected
        assert throw2.get_points_by_pips(pips) == throw2expected

def test_points_by_pips_fours():
        pips = 4
        throw1 = Yahtzee(4,4,4,5,5)
        throw1expected = 12

        throw2 = Yahtzee(4,4,5,5,5)
        throw2expected = 8

        throw3 = Yahtzee(4,5,5,5,5)
        throw3expected = 4

        assert throw1.get_points_by_pips(pips) == throw1expected
        assert throw2.get_points_by_pips(pips) == throw2expected
        assert throw3.get_points_by_pips(pips) == throw3expected

def test_points_by_pips_fives():
        pips = 5
        throw1 = Yahtzee(4,4,4,5,5)
        throw1expected = 10

        throw2 = Yahtzee(4,4,5,5,5)
        throw2expected = 15

        throw3 = Yahtzee(4,5,5,5,5)
        throw3expected = 20

        assert throw1.get_points_by_pips(pips) == throw1expected
        assert throw2.get_points_by_pips(pips) == throw2expected
        assert throw3.get_points_by_pips(pips) == throw3expected

def test_points_by_pips_sixes():
        pips = 6
        throw1 = Yahtzee(4,4,4,5,5)
        throw1expected = 0

        throw2 = Yahtzee(4,4,6,5,5)
        throw2expected = 6

        throw3 = Yahtzee(6,5,6,6,5)
        throw3expected = 18

        assert throw1.get_points_by_pips(pips) == throw1expected
        assert throw2.get_points_by_pips(pips) == throw2expected
        assert throw3.get_points_by_pips(pips) == throw3expected

def test_one_pair():
        amount = 1
        throw1 = Yahtzee(3,4,3,5,6)
        throw1expected = 6

        throw2 = Yahtzee(5,3,3,3,5)
        throw2expected = 10

        throw3 = Yahtzee(5,3,6,6,5)
        throw3expected = 12

        assert throw1.pair(amount) == throw1expected
        assert throw2.pair(amount) == throw2expected
        assert throw3.pair(amount) == throw3expected

def test_two_pair():
        amount = 2
        throw1 = Yahtzee(3,3,5,4,5)
        throw1expected = 16

        throw2 = Yahtzee(3,3,5,5,5)
        throw2expected = 0

        assert throw1.pair(amount) == throw1expected
        assert throw2.pair(amount) == throw2expected

def test_three_of_a_kind():
        amount = 3

        throw1 = Yahtzee(3,3,3,4,5)
        throw1expected = 9

        throw2 = Yahtzee(5,3,5,4,5)
        throw2expected = 15

        throw3 = Yahtzee(3,3,3,3,5)
        throw3expected = 0

        assert throw1.of_a_kind(amount) == throw1expected
        assert throw2.of_a_kind(amount) == throw2expected
        assert throw3.of_a_kind(amount) == throw3expected

def test_four_of_a_kind():
        amount = 4

        throw1 = Yahtzee(3,3,3,3,5)
        throw1expected = 12

        throw2 = Yahtzee(5,5,5,4,5)
        throw2expected = 20

        throw3 = Yahtzee(3,3,3,3,3)
        throw3expected = 0

        assert throw1.of_a_kind(amount) == throw1expected
        assert throw2.of_a_kind(amount) == throw2expected
        assert throw3.of_a_kind(amount) == throw3expected

def test_small_straight():
        is_large = False

        throw1 = Yahtzee(1,2,3,4,5)
        throw1expected = 15

        throw2 = Yahtzee(2,3,4,5,1)
        throw2expected = 15

        throw3 = Yahtzee(1,2,2,4,5)
        throw3expected = 0

        assert throw1.straight(is_large) == throw1expected
        assert throw2.straight(is_large) == throw2expected
        assert throw3.straight(is_large) == throw3expected

def test_large_straight():
        is_large = True

        throw1 = Yahtzee(6,2,3,4,5)
        throw1expected = 20

        throw2 = Yahtzee(2,3,4,5,6)
        throw2expected = 20

        throw3 = Yahtzee(1, 2, 2, 4, 5)
        throw3expected = 0

        assert throw1.straight(is_large) == throw1expected
        assert throw2.straight(is_large) == throw2expected
        assert throw3.straight(is_large) == throw3expected

def test_full_house():
        throw1 = Yahtzee(6,2,2,2,6)
        throw1expected = 18

        throw2 = Yahtzee(2,3,4,5,6)
        throw2expected = 0

        assert throw1.full_house() == throw1expected
        assert throw2.full_house() == throw2expected
