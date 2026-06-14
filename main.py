import random

from card import CardDeck
from logic import CardGame
from utils import FileDeckLoader


class CardGameApp:

    def __init__(self):
        self.name1 = "Игрок 1"
        self.name2 = "Игрок 2"
        self.deck1 = None
        self.deck2 = None
        self.loader = FileDeckLoader()

    def print_welcome_message(self):
        print("=" * 50)
        print("       ДОБРО ПОЖАЛОВАТЬ В ИГРУ 'ПЬЯНИЦА'!      ")
        print("=" * 50)
        print("Правила просты: игроки открывают по одной карте из своей колоды.")
        print("Большая карта забирает меньшую, но помните: 0 бьет 9!")
        print("Игра длится до момента, пока ")
        print("у одного из игроков не останется карт ")
        print("или количество ходов превысит 1 000 000")
        print("=" * 50)
        print()

    def _generate_random_decks(self):
        digits = list(range(10))
        random.shuffle(digits)
        return digits[:5], digits[5:]

    def prepare_decks(self):
        while True:
            print(" НАСТРОЙКА РАЗДАЧИ КАРТ ")
            print("1 — Сгенерировать случайные колоды (Рандом)")
            print("2 — Загрузить готовый сценарий из файла")

            choice = input("Ваш выбор >>> ").strip()
            print("-" * 50)

            if choice == "1":
                print("Карты успешно перемешаны и разданы случайным образом!")
                cards1, cards2 = self._generate_random_decks()
                break

            elif choice == "2":
                filename = input("Введите имя файла со сценарием (например, botva.txt) >>> ").strip()
                print("-" * 50)
                try:
                    cards1, cards2 = self.loader.load(filename)
                    print(f"Успешно! Карты загружены из файла '{filename}'.")
                    break
                except FileNotFoundError:
                    print(f"ОШИБКА: Файл '{filename}' не найден.")
                    print("Возврат к выбору режима раздачи")
                    print("-" * 50)
                except ValueError as error:
                    print(f"ОШИБКА: {error}")
                    print("Возврат к выбору режима раздачи")
                    print("-" * 50)
            else:
                print("ОШИБКА: Неверный ввод. Пожалуйста, введите 1 или 2.")
                print("-" * 50)

        self.deck1 = CardDeck(cards1)
        self.deck2 = CardDeck(cards2)
        print()
        return True

    def register_players(self):
        print(" РЕГИСТРАЦИЯ ИГРОКОВ ")
        self.name1 = input("Введите имя Игрока 1 >>> ").strip() or "Игрок 1"
        self.name2 = input("Введите имя Игрока 2 >>> ").strip() or "Игрок 2"

        with open("result.txt", "w", encoding="utf-8") as file:
            file.write(f"Стартовая колода {self.name1}: {self.deck1}\n")
            file.write(f"Стартовая колода {self.name2}: {self.deck2}\n")
        print("-" * 50)

    def run_simulation(self):
        print(f"\nБИТВА НАЧИНАЕТСЯ: {self.name1} против {self.name2}!\n")
        input("Нажмите Enter, чтобы запустить симуляцию ходов")
        print("-" * 50)

        game = CardGame(self.deck1, self.deck2)

        while not self.deck1.is_empty() and not self.deck2.is_empty() and game.turns <= game.max_turns:
            turn_data = game.play_turn()
            if not turn_data:
                break

            turn_num, card1, card2, winner = turn_data
            current_winner = self.name1 if winner == 1 else self.name2
            print(f"Ход {turn_num:1}:  {card1} vs {card2}  →  {current_winner} забирает")

        print("-" * 50)
        self._show_results(game)

    def _get_turns_word(self, n: int):
        if 11 <= n % 100 <= 14:
            return "ходов"
        remainder = n % 10
        if remainder == 1:
            return "ход"
        elif 2 <= remainder <= 4:
            return "хода"
        else:
            return "ходов"

    def _show_results(self, game: CardGame):
        print(" РЕЗУЛЬТАТЫ МАТЧА ")
        raw_result = game.get_result()

        if raw_result == "botva":
            print("Итог симуляции: botva")
            print(f"\nНичья! Игра зациклилась и превысила лимит в {game.max_turns} ходов.")
        else:
            winner_key, turns = raw_result.split()
            winner_name = self.name1 if winner_key == "first" else self.name2
            word = self._get_turns_word(game.turns)
            print(f"Поздравляем! Победил игрок {winner_name} за {game.turns} {word}!")
        print("=" * 50)

    def ask_for_replay(self):
        while True:
            print("\nХотите сыграть еще раз?")
            print("1 — Да, запустить новую игру")
            print("2 — Нет, выйти из программы")
            choice = input("Ваш выбор >>> ").strip()
            print("\n" + "=" * 50 + "\n")

            if choice == "1":
                return True
            if choice == "2":
                return False

            print("ОШИБКА: Неверный ввод. Пожалуйста, введите 1 или 2.")

    def start(self):
        self.print_welcome_message()
        while True:
            while not self.prepare_decks():
                pass
            self.register_players()
            self.run_simulation()
            if not self.ask_for_replay():
                print("Спасибо за игру! До новых встреч!")
                break


if __name__ == "__main__":
    app = CardGameApp()
    app.start()