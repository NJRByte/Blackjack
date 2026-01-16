#Natalia Rennie
#Blackjack_UsingPY_Objects
#14/1/2026

import random

class Card:

    def __init__(self, suit, rank, value, played= False):
        self.suit = suit
        self.rank = rank
        self.value = value
        self.played = bool(played)


def getDeck():

    deck = []

    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['Ace', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'Jack', 'Queen', 'King']
    values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    played = False

    for suit in suits:
        for i in range(len(ranks)):
            rank = ranks[i]
            value = values[i]


            deck.append(Card(suit, rank, value, played))

    return deck


def shuffleDeck(deck):
    random.shuffle(deck)
    return deck


def deal(deck):
    index = random.randint(0, len(deck) - 1)
    card = deck[index]
    while card.played == True:
        index = random.randint(0, len(deck) - 1)
        card = deck[index]
    card.played = True
    return card


def displayCard(card):
    print(f"{card.rank} of {card.suit} (Value: {card.value})")
    return


def dealer(deck):

    dealerTotal = 0
    
    card = deal(deck)
    displayCard(card)
    dealerTotal += card.value
    card = deal(deck)
    dealerTotal += card.value
    displayCard(card)
    print(f"Dealer's total is: {dealerTotal}\n")


    userTotal = user(deck)

    while dealerTotal < 17:
        card = deal(deck)
        dealerTotal += card.value
        displayCard(card)

    return userTotal, dealerTotal


def user(deck):

    userTotal = 0

    card = deal(deck)
    userTotal += card.value
    displayCard(card)   
    card = deal(deck)   
    userTotal += card.value
    displayCard(card)
    print(f" --> Your total is: {userTotal}")
    hold = False

    while not hold:
        choice = input("Would you like to hit or hold? (h for hit, any other key to hold): ").strip().lower()
        if choice== 'h':
            card = deal(deck)
            userTotal += card.value
            displayCard(card)
            print(f"\n--> Your total is: {userTotal}")
            if userTotal > 21:
                print("\nBust! Dealer wins.")
                quit()
            elif userTotal == 21:
                print("\nBlackjack! You win!")
                quit()
        else:
            hold = True 
    
            return userTotal


def determineFate(userTotal, dealerTotal):  

    if userTotal > 21:
        print("You bust! Dealer wins.")
    elif dealerTotal > 21:
        print("Dealer busts! You win.")
    elif userTotal > dealerTotal:
        print("You win!")
    elif dealerTotal > userTotal:
        print("Dealer wins!")
    else:
        print("It's a tie!")

    return

#main program
print("Blackjack in Python (Using Objects)\n")
playAgain = True
while playAgain:

    deck = getDeck()
    deck = shuffleDeck(deck)
    userTotal, dealerTotal = dealer(deck)
    determineFate(userTotal, dealerTotal)

    again = input("\nWould you like to play again? (y/n): ")
    if again.lower() != 'y':
        playAgain = False
    print("\nbye bye")

    #1h 10m working time (practice with objects & refresher on python)