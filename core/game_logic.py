def calculate_hand_value(hand: list[dict]) -> int:
    value = {"2": 2,
             "3": 3,
             "4": 4,
             "5": 5,
             "6": 6,
             "7": 7,
             "8": 8,
             "9": 9,
             "10": 10,
             "J": 10,
             "Q": 10,
             "K": 10,
             "A": 1 }
    sum = 0
    rank_str = []
    for i in range(len(hand)):
        rank_str.append(hand[i]["rank"])
    for i in rank_str:
        sum += value[i]
    return 0


def deal_two_each(deck: list[dict], player: dict, dealer: dict) -> None:
    for i in range(2):
        player["hand"].append(deck[i])
        dealer["hand"].append(deck[i + 2])
    for i in range(4):
        deck.pop(i)
    print(f"value in hand player: {calculate_hand_value(player["hand"])}\n value in hand dealer: {calculate_hand_value(dealer["hand"])}")
    return None

def dealer_play(deck: list[dict], dealer: dict) -> bool:

    while calculate_hand_value(dealer["hand"]) < 17 :
        index = 0
        dealer["hand"].append(deck[index])
        deck.pop(index)
        index += 1

    if calculate_hand_value(dealer["hand"]) > 21 :
        return False
    
    elif calculate_hand_value(dealer["hand"]) < 21 :
        return True
    

def run_full_game(deck: list[dict], player: dict, dealer: dict) -> None:

    return None