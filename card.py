class CardDeck:
    def __init__(self, cards_list):
        self.cards = list(cards_list)

    def pop_card(self):
        return self.cards.pop(0)

    def add_cards(self, card1, card2):
        self.cards.extend([card1, card2])

    def is_empty(self):
        return len(self.cards) == 0

    def __str__(self):
        return " ".join(map(str, self.cards))
