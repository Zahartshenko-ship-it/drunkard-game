class FileDeckLoader:

    def __init__(self):
        self.expected_lines_count = 2
        self.cards_per_deck = 5
        self.valid_sequence = list(range(10))

    def load(self, filename: str):
        with open(filename, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
        return self._validate_and_parse(lines)

    def _validate_and_parse(self, lines: list[str]):
        if len(lines) != self.expected_lines_count:
            raise ValueError(f"Файл должен содержать ровно {self.expected_lines_count} строки.")

        try:
            deck1 = [int(x) for x in lines[0].split()]
            deck2 = [int(x) for x in lines[1].split()]
        except ValueError:
            raise ValueError("Карты должны быть целыми числами без букв и символов.")

        if len(deck1) != self.cards_per_deck or len(deck2) != self.cards_per_deck:
            raise ValueError(f"Каждая колода должна содержать ровно {self.cards_per_deck} карт.")

        all_cards = deck1 + deck2
        if sorted(all_cards) != self.valid_sequence:
            raise ValueError("Колоды должны содержать уникальные числа от 0 до 9 без повторений.")

        return deck1, deck2