from random import randint 
def build_standard_deck() -> list[dict]:
    deck_list = []
    for i in ["H","D","C","S"]:
        for j in ["2","3","4","5","6","7","8","9","10","J","Q","K","A"]:
            deck_list.append({"rank": j, "suite": i})
    return deck_list

def shuffle_by_suit(deck: list[dict], swaps: int = 5000) -> list[dict]:
    for swap in swaps:
        index1 = randint(0,51)
        index2 = randint(0,51)
        deck[index1]
        
    return deck 

