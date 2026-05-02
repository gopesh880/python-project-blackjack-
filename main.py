import random


def score(hand):
    total = sum(hand)
    if total > 21 and 11 in hand:
        total -= 10
    return total



cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
NUMBER_OF_DECKS = 6

deck = cards * NUMBER_OF_DECKS
random.shuffle(deck)

user_cards = [deck.pop(), deck.pop()]
computer_cards = [deck.pop(), deck.pop()]

user_score = score(user_cards)
computer_score = score(computer_cards)


print("Your cards:", user_cards, "Score:", user_score)
print("Dealer shows:", computer_cards[0])


while user_score <= 21:
    choice = input("\nType 'h' to hit or 's' to stand: ").lower()

    if choice == 'h':
        user_cards.append(deck.pop())
        user_score = score(user_cards)
        print("Your cards:", user_cards)
        print("Your score:", user_score)

        if user_score > 21:
            print("You bust!")
            break
    else:
        break


print("\nDealer reveals cards...")
print("Dealer cards:", computer_cards)
print("Dealer score:", computer_score)

while computer_score < 17:
    computer_cards.append(deck.pop())
    computer_score = score(computer_cards)
    print("Dealer draws:", computer_cards[-1])
    print("Dealer score:", computer_score)


print("\n--- FINAL RESULT ---")
print("Your cards:", user_cards, "Score:", user_score)
print("Dealer cards:", computer_cards, "Score:", computer_score)

if user_score > 21:
    print("Dealer wins! You busted.")
elif computer_score > 21:
    print("You win! Dealer busted.")
elif user_score > computer_score:
    print("You win!")
elif user_score < computer_score:
    print("Dealer wins!")
else:
    print("It's a draw!")
