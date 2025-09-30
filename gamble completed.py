import random

def roll():
    icons=["👹", "😭", "🥵", "🥶", "💩"]
    return [random.choice(icons) for _ in range(3)]
def get_money():
    if gamble[0] == gamble[1] == gamble[2]:
        if gamble[0] == "👹":
            return balance*2
        elif gamble[0] == "😭":
            return balance*3
        elif gamble[0] == "🥵":
            return balance*4
        elif gamble[0] == "🥶":
            return balance*5
        elif gamble[0] == "💩":
            return balance/2
            print("you lose moni")
    return 0
balance = 1000
print("*****************")
print("welcome to vibe's casino")
print("*****************")
while balance > 0:
    print(f"your current balance{balance}")
    print("-----------------")
    bet=input("enter the amount of money you want to bet")
    print("-----------------")
    bet= int(bet)
    if bet > balance:
        print("you can not bet more than u have")
        continue
    elif bet < 0:
        print("???")
        continue
    balance=balance-bet
    print(f"you bet'ed{bet}")
    print("-----------------")
    
    gamble = roll()
    print("spinning...")
    print(gamble)
    print("-----------------")
    payout=get_money()
    if payout >0:
        balance+=payout
        print("-----------------")
        print(f"you won{payout}")
    else:
        print("-----------------")
        print("you lose this round")
        print("-----------------")