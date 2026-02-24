# Jacob Brenner 700757758
# tic-tac-toe
# couldn't figure it out in time to turn in. Isn't able to properly check for a win, nor display a board with the new
# contents. just doesn't work

def main():  # main function
    mat = [  # empty 3d list
        [[], [], []],
        [[], [], []],
        [[], [], []]
    ]
    win = False
    full = False
    current_player = 1  # keeps track of whose turn it is
    board()  # print the base board state
    while not win or not full:  # runs until a player has won, or until the board is full
        if current_player == 1:  # checks if the current player is X
            p1_in = int(input("Enter a row for player X: "))
            p2_in = int(input("Enter a column for player X: "))
            mat[[p1_in - 1][p2_in - 1]] = 'X'  # inserts X into the input index
            e = check(mat, current_player)  # calls the check function
            if e:  # checks if e has returned as True
                win = True  # then win is true, and the while loop ends
            current_player -= 1  # swaps to player o
        elif current_player == 0:  # checks if the current player is O
            # user inputs integers
            p1_in = int(input("Enter a row for player O: "))  # first chosen index
            p2_in = int(input("Enter a column for player O: "))  # second chosen index
            mat[[p1_in - 1][p2_in - 1]] = 'O'  # inserts the O at the input indexes
            e = check(mat, current_player)  # calls the check function
            if e:  # checks if e has returned as True
                win = True  # then win is true, and the while loop ends
            current_player += 1  # swaps to player x


def check(m, player):  # this function is used to see if the player has won if they did, then a victory message is
    # displayed and returns True for e
    for i in range(len(m)):
        if m[i][i] == 'X' and player == 1:
            print("Player X wins")
            return True
        elif m[i][i] == 'O' and player == 0:
            print("Player O wins")
            return True


def board():  # print the base board state
    print("----------------")
    print("|    |    |    |")
    print("----------------")
    print("|    |    |    |")
    print("----------------")
    print("|    |    |    |")
    print("----------------")


main()  # main function called
