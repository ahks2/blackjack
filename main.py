import random
start = ""
def ask_start():
    start = input("Do you want to tplay a game of blackjack? Type 'y' or 'n': ").lower()
    while start not in ("y" , "n") :
        start = input("Do you want to tplay a game of blackjack? Type 'y' or 'n': ").lower()
    return start

    
ask_start()
while start in ("y"):
    logo = '''
    ╔══════════════════════════════════════╗
    ║   ♦ ♣   B L A C K J A C K   ♠ ♥      ║
    ╠══════════════════════════════════════╣
    ║     [ A♠ ]   [ J♥ ]   [ 10♣ ]        ║
    ╚══════════════════════════════════════╝
    '''
    print(logo)

    cards = [2,3,4,5,6,7,8,9,10,10,10,10,11]
    
    def draws(side, current_total):
        card_drawn = random.choice(cards)
        side.append(card_drawn)   
        if card_drawn == 11:
            if current_total + 11 > 21:
                current_total += 1
            else:
                current_total += 11
        else:
            current_total += card_drawn    
        return current_total

    # def draws(side):
    #     hand = 0
    #     card_draws = random.choice(cards)
    #     side.append(card_draws)       
    #     hand += card_draws
    #     # print(side)
    #     if 11 == card_draws :
    #         if player_sum > 21 :
    #             hand-= 10
    #         elif dealer_sum > 21 :
    #             hand-= 10
    #     return hand
        

    player = []
    dealer = []
    player_sum = draws(player, 0)
    player_sum = draws(player, player_sum)
    print(f"player has {player}")
    dealer_sum = draws(dealer, 0)
    print(f"dealer has {dealer}")

    # print(f"player has {player}")
    # dealer_sum = draws(dealer)
    # print(f"dealer has {dealer}")


    r2 = input("type 'h' for HIT , type 's' for STAY: ").lower()
    while r2 not in ("h", "s"): 
        r2 = input("type 'h' for HIT , type 's' for STAY: ").lower()

    while r2 in ("h"):
        player_sum = draws(player, player_sum)
        if player_sum>21 :
            print(f"player has {player}")
            print(f"dealer has {dealer}")
            print("You Busted!")
            ask_start()
            break 
        elif player_sum==21 :
            print(f"player has {player}")
            print("Blackjack!")
            ask_start()
            break           
        else:
            print(f"player has {player}")
            print(f"dealer has {dealer}")
            r2 = input("type 'h' for HIT , type 's' for STAY: ").lower()
    else :
        print(f"player hand : {player}")
        while dealer_sum < 17 : 
            dealer_sum = draws(dealer, dealer_sum)
        if dealer_sum > 21 :
            print(f"dealer hand : {dealer}")
            print("Dealer busted, you won!")
            ask_start()
        elif player_sum > dealer_sum :
            print(f"dealer hand : {dealer}")
            print("you won!")
            ask_start()
        elif player_sum == dealer_sum :
            print(f"dealer hand : {dealer}")
            print("draw!")
            ask_start()
        elif player_sum < dealer_sum :
            print(f"dealer hand : {dealer}")
            print("you lose!")
            ask_start()
