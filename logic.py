class CardGame:
    def __init__(self, deck1, deck2):
        self.d1 = deck1
        self.d2 = deck2
        self.turns = 0
        self.max_turns = 1_000_000

    def play_turn(self):
        if self.d1.is_empty() or self.d2.is_empty():
            return None

        self.turns += 1
        c1 = self.d1.pop_card()
        c2 = self.d2.pop_card()

        if c1 == 0 and c2 == 9:
            winner = 1
            self.d1.add_cards(c1, c2)
        elif c1 == 9 and c2 == 0:
            winner = 2
            self.d2.add_cards(c2, c1)
        elif c1 > c2:
            winner = 1
            self.d1.add_cards(c1, c2)
        else:
            winner = 2
            self.d2.add_cards(c2, c1)

        return self.turns, c1, c2, winner

    def get_result(self):
        if self.turns > self.max_turns:
            return "botva"
        return f"second {self.turns}" if self.d1.is_empty() else f"first {self.turns}"