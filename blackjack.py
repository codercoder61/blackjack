from art import logo
import random
import os


cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def deal_card():
    return random.choice(cards)

# In Blackjack, an Ace (11)
# can turn into 1 if the total goes over 21.

def calculate_score(cards_user):
    if 11 in cards_user and sum(cards_user) > 21:
        cards_user.remove(11)
        cards_user.append(1)
        
    if sum(cards_user) == 21 and len(cards_user)==2:
        return 0

    return sum(cards_user)

def choice_n(user_score,computer_score):
    while computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")

    if user_score == computer_score:
        print("Draw 🙃")
    elif computer_score == 0:
        print("You lose 😱 (computer has Blackjack)")
    elif user_score == 0:
        print("You win 😎 (Blackjack!)")
    elif user_score > 21:
        print("You lose 😭 (bust)")
    elif computer_score > 21:
        print("You win 😁 (computer bust)")
    elif user_score > computer_score:
        print("You win 😃")
    else:
        print("You lose 😤")

def choice_y(u_cards,c_cards,deal):
    if deal == 1:
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    user_score = calculate_score(u_cards)
    computer_score = calculate_score(c_cards)

    print(f"Your cards: {u_cards}, current score: {user_score}")
    print(f"Computer's first card: {c_cards[0]}")

    if computer_score == 0:
        print("Computer wins!")
        print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    else:
        if user_score == 0:
            print("You win!")
            print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
        elif user_score > 21:
            print("You lose 😭 (bust)")
            print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
        elif computer_score > 21:
            print("You win 😁 (computer bust)")
            print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
        else:
            choice2 = input("Type 'y' to get another card, type 'n' to pass:")
            if choice2 == 'y':
                choice_y(user_cards, computer_cards,1)
            if choice2 == 'n':
                choice_n(user_score, computer_score)

choice = "y"    

while choice == "y":
    choice = input("Do you want to play a game of Blackjack? Type 'y' or 'n'.")

    user_cards = []
    computer_cards = []

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    if choice == 'y':
        os.system("cls" if os.name == "nt" else "clear")

        print(logo)

        choice_y(user_cards,computer_cards,0)
        





