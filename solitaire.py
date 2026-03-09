from random import shuffle

class Card:
    def __init__(self, suit, value):
        self.suit = suit
        self.value = value



class Deck:
    def __init__(self):
        self.deck = []
        for s in ['Clubs', 'Diamonds' , 'Hearts' , 'Spades']:
            for v in range(13):
                self.deck.append({'suit': s, 'value' : v})


    def shuffle(self):
        shuffle(self.deck)

    def draw(self):
        return self.deck.pop()
    


class Game:
    def __init__(self):
        self.game_deck = Deck()
        self.game_deck.shuffle()
        self.tableau = [[],[],[],[],[],[],[]]
        k = 0
        for i in range(7):
            for p in range(k,7):
                self.tableau[p].append(self.game_deck.draw())

            k+=1

    def display_tableau(self):
        for row in self.tableau:
            if len(row)>0:

                card = row[0]
                print(card['suit'] , card['value'])
            else:
                print('-', end = "|")

game = Game()

game.display_tableau()