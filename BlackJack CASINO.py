import random
blocks= ('Hearts', 'Diamonds', 'Spades', 'Clubs')
nums= ('Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Jack', 'Queen', 'King', 'Ace')
values = {'Two':2, 'Three':3, 'Four':4, 'Five':5, 'Six':6, 'Seven':7, 'Eight':8, 'Nine':9, 'Ten':10, 'Jack':10,
         'Queen':10, 'King':10, 'Ace':11}
playing=True
class card: 
    
    def __init__(self,blocks,nums):
        self.blocks=blocks
        self.nums=nums
        self.value=values[nums]
    
    def __str__(self):
        return f' {self.nums} of {self.blocks}'

class deck:
    
    def __init__(self):
        self.all_cards=[]
        for block in blocks:
            for num in nums:
                created_card=card(block,num)
                self.all_cards.append(created_card)
    
    def shuffle(self):
        random.shuffle(self.all_cards)
    
    def deal(self):
        single_card=self.all_cards.pop()
        return single_card
    
    def __str__(self):
        deck=''
        for card in self.all_cards:
            deck='\n'+card.__str__()
        return deck


    
class Hand:
    
    def __init__(self):
        self.card=[]
        self.value=0
        self.ace=0
    
    def add_card(self,card):
        self.card.append(card)
        self.value += card.value

        if card.nums == 'Ace':
            self.ace += 1

    def adjust_for_ace(self):
        while self.value >21 and self.ace > 0:
            self.value-=10
            self.ace-=1

class chip:

    def __init__(self,total=100):
        self.total = total
        self.bet =0

    def win_bet(self):
        self.total+=self.bet

    def lose_bet(self):
        self.total-=self.bet 

def take_bet(chip):
    while True:
        try:
            bet=int(input("Enter the value to BET:- "))
        except:
            print("Please enter the valid input")
        else:
            if bet > chip.total:
                print("Your dont have that much of chips to bet")
            else:
                chip.bet=bet
                break

def hit(deck,hand):
    single_card=deck.deal()
    hand.add_card(single_card)
    hand.adjust_for_ace()

def hit_or_stay(deck,hand):
    global playing

    while True:
        x=input("Enter HIT OR STAY| h or s :-")

        if x[0].lower() =='h':
            hit(deck,hand)
        elif x[0].lower() =='s':
            print("Player choose to stay")
            playing=False
        else:
            print("sorry i dont understand !")
            continue
        break

def show_some(player,dealer):
    print("Dealers card")
    print('first is hidden')
    print(dealer.card[1])
    print("/n Your card are :- ")
    for card in player.card:
        print(card)
    print("value:",player.value)

def show_all(player,dealer):
    for card in dealer.card :
        print(card)

    print(f"dealer cards {dealer.value}" )

    for card in player.card:
        print(card)
    print(f"Player has card {player.value}")


def player_bust(player,dealer,chip):
    print("dealer win")
    chip.lose_bet()

def player_win(player,dealer,chip):
    print("player win")
    chip.win_bet()

def dealer_bust(player,dealer,chip):
    print("player win")
    chip.win_bet()

def dealer_win(player,dealer,chip):
    print("dealer win")
    chip.lose_bet()

def push(player,dealer):
    print("its a tie")



while True:
    print("----------------Welcome to the BlackJack Casino Game-----------")
    Deck=deck()
    Deck.shuffle()

    player_hand=Hand()
    player_hand.add_card(Deck.deal())
    player_hand.add_card(Deck.deal())

    dealer_hand=Hand()
    dealer_hand.add_card(Deck.deal())
    dealer_hand.add_card(Deck.deal())

    player_chip=chip()

    take_bet(player_chip)
    show_some(player_hand,dealer_hand)

    while playing:
        hit_or_stay(Deck,player_hand)
        show_some(player_hand,dealer_hand)

        if player_hand.value > 21 :
            player_bust(player_hand,dealer_hand,player_chip)
            break
        if not playing:
            break
        
    if player_hand.value <= 21:
        while dealer_hand.value < 17:
            hit(Deck,dealer_hand)    
    
        # Show all cards
        show_all(player_hand,dealer_hand)
        
        # Run different winning scenarios
        if dealer_hand.value > 21:
            dealer_bust(player_hand,dealer_hand,player_chip)

        elif dealer_hand.value > player_hand.value:
            dealer_win(player_hand,dealer_hand,player_chip)

        elif dealer_hand.value < player_hand.value:
            player_win(player_hand,dealer_hand,player_chip)

        else:
            push(player_hand,dealer_hand)        
    
    # Inform Player of their chips total 
    print("\nPlayer's winnings stand at",player_chip.total)
    
    # Ask to play again
    new_game = input("Would you like to play another hand? Enter 'y' or 'n' ")
    
    if new_game[0].lower()=='y':
        playing=True
        continue
    else:
        print("Thanks for playing!")
        break 