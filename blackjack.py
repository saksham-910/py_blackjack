import random
def deal():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)

def score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    while 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)
def compare(uscore, cscore):
    if uscore == cscore:
        return "Draw"
    elif uscore == 0:
        return "You win with a Blackjack!"
    elif cscore == 0:
        return "You lose. Computer has a Blackjack!"
    elif uscore > 21:
        return "You went over. You lose."
    elif cscore > 21:
        return "Computer went over. You win!"
    elif uscore > cscore:
        return "You win!"
    else:
        return "You lose."

def play_game():
    user_cards = [deal(), deal()]
    computer_cards = [deal(), deal()]

    game_over = False

    while not game_over:
        user_score = score(user_cards)
        computer_score = score(computer_cards)

        print(f"\nYour cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        
        if user_score == 0 or computer_score == 0 or user_score > 21:
            game_over = True
        else:
            choice = input("Type 'y' to get another card, 'n' to pass: ").lower()

            if choice == "y":
                user_cards.append(deal())
            elif choice == "n":
                game_over = True
            else:
                print("Invalid input. Please enter 'y' or 'n'.")

    computer_score = score(computer_cards)
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal())
        computer_score = score(computer_cards)
    user_score = score(user_cards)
    computer_score = score(computer_cards)

    print("\n----- Final Result -----")
    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))
import blackjack_art
while True:
    ch=input("Do you want to play Blackjack y/n: ")
    if ch in "yY":
        print("\n"*100)
        print(blackjack_art.logo)
        play_game()
    else:
        break