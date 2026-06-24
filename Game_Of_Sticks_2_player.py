sticks = 21

while sticks > 0:
    
    print("Number of Sticks left:", sticks)
    take = int(input("Player 1: Take 1 to 4 sticks: "))

    if take < 1 or take > 4 or take > sticks:
        print("Invalid move, please try again.")
        continue

    sticks = sticks - take

    if sticks == 0:
        print("Player 1 took the last stick and LOST!")
        break

    # Player 2 turn
    print("Number of Sticks left:", sticks)
    take = int(input("Player 2: Take 1 to 4 sticks: "))

    if take < 1 or take > 4 or take > sticks:
        print("Invalid move, please try again.")
        continue

    sticks = sticks - take

    if sticks == 0:
        print("Player 2 took the last stick and LOST!")
        break

 
 