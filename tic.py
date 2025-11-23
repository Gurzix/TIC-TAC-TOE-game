import random

game_is_on = True
board = [1, 2, 3, 4, 5, 6, 7, 8, 9]


def choose_mark():
    mark = input("Choose a mark - X or @: ").upper()
    if mark == "X":
        return "X", "@"
    else:
        return "@", "X"


def draw(choices):
    while True:
        number = random.randint(1, 9)
        if number not in choices:
            return number


your_mark, computer_mark = choose_mark()
choices_already_made = []

# displaying the board
def display_board():
    print(f"|{board[0]}|{board[1]}|{board[2]}|")
    print(f"|{board[3]}|{board[4]}|{board[5]}|")
    print(f"|{board[6]}|{board[7]}|{board[8]}|\n")


display_board()

def check_win(board, mark):
    # horizontal lines
    if board[0] == board[1] == board[2] == mark: return True
    if board[3] == board[4] == board[5] == mark: return True
    if board[6] == board[7] == board[8] == mark: return True

    # columns
    if board[0] == board[3] == board[6] == mark: return True
    if board[1] == board[4] == board[7] == mark: return True
    if board[2] == board[5] == board[8] == mark: return True

    # diagonal
    if board[0] == board[4] == board[8] == mark: return True
    if board[2] == board[4] == board[6] == mark: return True

    return False

while game_is_on:

    # --- PLAYER'S MOVE ---
    your_choice = int(input("Where would you put your mark? "))

    # check if we can move
    if your_choice in choices_already_made:
        print("\033[94mThis field is already taken!\033[0m")
        continue

    # making a move
    choices_already_made.append(your_choice)
    board[your_choice - 1] = your_mark

    if check_win(board, your_mark):
        display_board()
        print("\033[92mCONGRATULATIONS! YOU WON!\033[0m")
        break

    display_board()

    # --- COMPUTER'S MOVE ---
    if len(choices_already_made) == 9:
        print("\033[93mWE HAVE A DRAW — no empty spaces left to move!\033[0m")
        break

    computer_choice = draw(choices_already_made)
    choices_already_made.append(computer_choice)
    board[computer_choice - 1] = computer_mark

    print(f"Computer chose: {computer_choice}")

    if check_win(board, computer_mark):
        display_board()
        print("\033[91mOH NO! YOU LOST!\033[0m")
        break

    display_board()