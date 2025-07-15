import random
from colorama import Fore, Back, Style, init

try:
    from Pyramid import Pyramid
except ModuleNotFoundError:
    print("Pyramid.py is not found.")
    pass

class Board:
    def __init__(self, STYLES: dict[str, str] ):
        self.TRACK_LENGTH = 16
        self.STYLES = STYLES #the different styles of camels which is a dictionary

        self.track = [] #list of sixteen lists
        self.pyramid = Pyramid(STYLES) #what the frick is this
        self.ticket_tents = {} #dictionary
        self.dice_tents = [] #list/tuple


    def place_camels(self): #camels are the color
        '''Places stacked camels in a random order on the first position of the track.
        '''
        #places the camels in whatever order, picks a random color and puts that camel down First
        #randomly chooses a random colored camel and puts that down first

        self.track[0] = [] # ['r', 'b', 'g', 'p', 'y'] yellow would be on top

        for i in range(5):
            color, val = self.pyramid.shake()
            self.track[0].append(color)

        return self.track

    def move_camel(self, die: tuple[str, int]):
        '''Moves the camel of the given color forward by the given number of spaces.
            If the camel is on a tile with other camels, it moves with all camels
            on top of it.

            If the camel reaches the end of the track, it ... TODO

            Args:
                die (tuple[str, int]): A tuple containing the color and value of the die.
                    The color is a string representing the camel's color.
                    The value is an integer representing the number of spaces to move.

        '''
        #shake the dice and get the integer and value
        camel_col = die[0] #takes on the camel color
        steps = die[1] #tells us how many steps the camel needs to move

        for i in range(0, len(self.track)):
            tile = self.track[i]
            if camel_col in tile: #while iterating through the different tracks, if there's a camel of that color on that track
                index = tile.index(camel_col) #find the index where the camel is
                camel_stack = tile[index:] #camel_stack takes on the entire stack of camels starting from that index??
                self.track[i] = tile[:index]

                new_pos = i + steps
                self.track[new_pos].extend(camel_stack)

                print(self.track)

                # for i in range(0,len(self.track[i])):
                #     if tile[i] == camel_col:
            if new_pos >= len(self.track):
                new_pos = len(self.track) - 1

        return self.track

        # if die[1]:
        #if more than one camel is on a tile5
            #move the camels on top too

    def roll_die(self):
        '''Shakes the pyramid and places the rolled die on the next dice tent
            If the pyramid is empty, returns a die with color "" and value 0.

            Returns:
                tuple[str, int] - A tuple representation of the rolled die
        '''

        #place that on the next dice tent which is also a list of lists

        #want to append to the list

        color, val = self.pyramid.shake()  #shakes the pyramid which returns the color and the int value


        if color == "" and val == 0: #accounts for empty pyramid
            return ("", 0)

        for tent in self.dice_tents:
            if tent == []:  # empty tent found
                tent.append((color, val))
                break

        return (color, val)


    def take_ticket(self, color:str):
        '''Reomves the top ticket available from the ticket tent of the given color.
           Tickets are removed from the tent in the order of their values, with the highest value ticket being removed first.

            If no tickets are available, returns a ticket with value of 0.

            Returns:
                tuple[str, int] - A tuple representation of the ticket
        '''
        pass

    def is_leg_finished(self):
        ''' A leg is finished when all dice have been rolled. This is determined by checking dice tents
            as playing with crazy camels involves more than five dice.

            Returns:
                bool - True if all dice have been rolled, False otherwise


        '''
        for tent in self.dice_tents:
            if tent == []:
                return False
        return True

    def get_rankings(self):
        '''Returns the first and second place camels as a tuple of strings.

            Return
                tuple[str, str] - A tuple containing the first and second place camels
        '''
        pass

    def reset_leg(self):
        '''Resets the board for a new leg of the game.
            - Resets the pyramid
            - Resets the ticket tents
            - Empties the dice tents
            - Does not move camels
        '''

        pass

    def __str__(self):
        board_string = ""
         #Ticket Tents
        ticket_string = "Ticket Tents: "
        for ticket_color in self.ticket_tents:
            if len(self.ticket_tents[ticket_color]) > 0:
                next_ticket_value = str(self.ticket_tents[ticket_color][0])
            else:
                next_ticket_value = 'X'
            ticket_string+=self.STYLES[ticket_color]+next_ticket_value+Style.RESET_ALL+" "
        board_string += ticket_string +"\t\t"

        #Dice Tents
        dice_string = "Dice Tents: "
        for die in self.dice_tents:
            dice_string+=self.STYLES[die[0]]+str(die[1])+Style.RESET_ALL+" "
        for i in range (5-len(self.dice_tents)):
            dice_string+=Back.WHITE+" "+Style.RESET_ALL+" "

        #Camels and Race Track
        board_string += dice_string +"\n"
        for row in range(4, -1, -1):
            row_str = [" "]*16
            for i in range(len(self.track)):
                for camel_place, camel in enumerate(self.track[i]):
                    if camel_place == row:
                        row_str[i]=self.STYLES[camel]+ camel +  Style.RESET_ALL
            board_string += "🌴 "+str("   ".join(row_str))+" |🏁\n"
        board_string += "   "+"".join([str(i)+"   " for i in range(1, 10)])
        board_string += "".join([str(i)+"  " for i in range(10, 17)])

        return board_string



if __name__ == "__main__":
    STYLES= {
            "r": Back.RED+Style.BRIGHT,
            "b": Back.BLUE+Style.BRIGHT,
            "g": Back.GREEN+Style.BRIGHT,
            "y": Back.YELLOW+Style.BRIGHT,
            "p": Back.MAGENTA
    }
    board = Board(STYLES)
    print(str(board)+"\n")

    num_rolls=2
    for _ in range(num_rolls):
        rolled_die=board.roll_die()
        board.move_camel(rolled_die)
        print(f"{rolled_die} was shaken from the pyramid")
    print(board.pyramid)
    # ticket = board.take_ticket(rolled_die[0])
    # print(f"Player took a {rolled_die[0]} ticket: {ticket}")
    print(board)

    first, second = board.get_rankings()
    print(f"First place: {first}, Second place: {second}")
    print("\nResetting leg...")
    board.reset_leg()
    print(board)
