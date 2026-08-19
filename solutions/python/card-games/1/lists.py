"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    rounds = [number , number + 1 , number + 2]
    return rounds



def concatenate_rounds(rounds_1, rounds_2):
    return rounds_1 + rounds_2




def list_contains_round(rounds, number):
    if number in rounds:
        return True
    if number not in rounds:
        return False 


def card_average(hand):
    return float( sum(hand) / len(hand))



def approx_average_is_average(hand):
    median_value = hand[len(hand)//2]
    if (hand[0] + hand[-1]) / 2 == sum(hand) / len(hand) or median_value == sum(hand) / len(hand):
        return True
    else:
        return False



def average_even_is_average_odd(hand): 
    even_indexes = hand[0::2]
    odd_indexes = hand[1::2]
    if sum(even_indexes) / len(even_indexes) == sum(odd_indexes) / len(odd_indexes):
        return True
    else:
        return False


def maybe_double_last(hand):
    if hand[-1] == 11:
        hand = hand[0:-1] + [11*2]
        
    return hand        

