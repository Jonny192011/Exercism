"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    if card == 'A':
        return 1
    if card == 'J' or card == 'K' or card == 'Q':
        return 10
    else:
        return int(card)
    
def higher_card(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    if value_one > value_two:
        return str(value_one)
    elif value_one < value_two:
        return str(value_two)
    else:
        return card_one, card_two

def value_of_ace(card_one, card_two):
    value_one = value_of_card(card_one)
    value_two = value_of_card(card_two)
    if value_one + value_two >= 11:
        return 1
    elif card_one == 'A' or card_two == 'A':
        return 1
    else:
        return 11
        

def is_blackjack(card_one, card_two):
    if card_one == 'A' and ('K' or 'Q' or 'J' or '10') in card_two:
        return True
    elif card_two == 'A' and (card_one == '10' or card_one == 'K' or card_one == 'J' or card_one == 'Q') :
        return True
    else:
        return False
    



def can_split_pairs(card_one, card_two):
    if card_one and card_two == 'K' and 'Q':
        return True
    if card_one == card_two:
        return True
    else:
        return False



def can_double_down(card_one, card_two):
    if value_of_card(card_one) + value_of_card(card_two) == 9 or value_of_card(card_one) + value_of_card(card_two) == 10 or value_of_card(card_one) + value_of_card(card_two) == 11:
        return True
    else:
        return False
    
