class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    def print_board(self):
        b = self.board
        print(f"""
            A   B   C
        1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
            ----------
        2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
            ----------
        3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print("It is a Tie Game!")
        elif self.winner:
            print(f"Player {self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
        while True:
            move = input("Enter a valid move (example: A1): ").lower()
            if move not in self.board:
                print("Invalid Input. Use format (A1, A2 and A3), (B1, B2 and B3)")
                continue
            if self.board[move] is not None:
                print("Box already taken. Try again.")
                continue
            return move

    def check_for_winner(self):
        combos = [
            ['a1','b1','c1'], ['a2','b2','c2'], ['a3','b3','c3'],
            ['a1','a2','a3'], ['b1','b2','b3'], ['c1','c2','c3'],
            ['a1','b2','c3'], ['a3','b2','c1']
        ]
        for combo in combos:
            a, b, c = combo
            if self.board[a] and (self.board[a] == self.board[b] == self.board[c]):
                self.winner = self.board[a]
                return True
        return False

    def check_for_tie(self):
        if not self.winner and all(self.board.values()):
            self.tie = True
            return True
        return False

    def switch_turn(self):
        if self.turn == 'X':
            self.turn = 'O'
        else:
            self.turn = 'X'

    def start_game(self):
        print("Welcome to X and O Game")
        for turn in range(9):
            self.render()
            move = self.get_move()
            self.board[move] = self.turn
            if self.check_for_winner() or self.check_for_tie():
                break
            self.switch_turn()
        self.render()

if __name__ == "__main__":
    game_instance = Game()
    game_instance.start_game()