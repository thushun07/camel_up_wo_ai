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
        for tile in range(0, 16):
            self.track.append([])

        self.pyramid = Pyramid(STYLES) #what the frick is this
        self.place_camels()
        self.reset_leg()
        self.ticket_tents = {}

        for color in self.STYLES:
            self.ticket_tents[color] = [5, 3, 2, 2]

         #dictionary
        self.dice_tents = []

    def place_camels(self): #camels are the color
        '''Places stacked camels in a random order on the first position of the track.
        '''
        #places the camels in whatever order, picks a random color and puts that camel down First
        #randomly chooses a random colored camel and puts that down first


        self.track[0] = []  # Start with an empty tile
        colors_added = []

        camel_colors = list(self.STYLES.keys())  # ['r', 'b', 'g', 'p', 'y']
        random.shuffle(camel_colors)  #shuffle randomly reorders the camels
        self.track[0] = camel_colors.copy() #creates a copy of the camel colors so that I can place camels everytime I reorder it
        #appends it to the first track

        # while len(colors_added)
        #     color, val = self.pyramid.shake()
        #
        #     if color != "" and color not in colors_added:
        #         self.track[0].append(color)
        #         colors_added.append(color)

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
        color = die[0]
        steps = die[1] #tells us how many steps the camel needs to move and what color
        new_pos = 0

        for i in range(0, len(self.track)):

            tile = self.track[i]

            if color in tile: #while iterating through the different tracks, if there's a camel of that color on that track
                index = tile.index(color) #find the index where the camel is
                camel_stack = tile[index:] #camel_stack takes on the entire stack of camels starting from that index??
                self.track[i] = tile[:index]
                current_tile = i

                new_pos = i + steps

                if new_pos >= self.TRACK_LENGTH:
                    new_pos = (self.TRACK_LENGTH - 1)

        for value in camel_stack:
            self.track[new_pos].append(value)


    def roll_die(self):
        '''Shakes the pyramid and places the rolled die on the next dice tent
            If the pyramid is empty, returns a die with color "" and value 0.

            Returns:
                tuple[str, int] - A tuple representation of the rolled die
        '''

        #place that on the next dice tent which is also a list of lists
        #want to append to the list

        current_die = self.pyramid.shake()  #shakes the pyramid which returns the color and the int value

        if current_die != ("", 0): #accounts for empty pyramid
            self.dice_tents.append(current_die)
            return current_die

        return ("", 0)


    def take_ticket(self, color:str):
        '''Reomves the top ticket available from the ticket tent of the given color.
           Tickets are removed from the tent in the order of their values, with the highest value ticket being removed first.

            If no tickets are available, returns a ticket with value of 0.

            Returns:
                tuple[str, int] - A tuple representation of the ticket
        '''
        #ticket tent is a dictionary of values

        #ticket_tents which is a dictionary sequenced

        # for color in self.STYLES():
        #     self.ticket_tents[color] = [5, 3, 2, 2]

        if len(self.ticket_tents[color]) > 0:
            value = self.ticket_tents[color] #holding my list at a certain color
            ticket_removed = value[0]
            value.remove(ticket_removed)

            return color, ticket_removed

        else:
            return color, 0

    def is_leg_finished(self):
        ''' A leg is finished when all dice have been rolled. This is determined by checking dice tents
            as playing with crazy camels involves more than five dice.

            Returns:
                bool - True if all dice have been rolled, False otherwise
        '''
        if len(self.dice_tents) == len(self.pyramid.DIE_COLORS):
            return True

        return False

    def get_rankings(self):
        '''Returns the first and second place camels as a tuple of strings.

            Return
                tuple[str, str] - A tuple containing the first and second place camels
        '''
        #how to get the location of the camel
        #naviage through the tracks
        #if i have two counts

        count = 0
        rank_tuple = []

        # for i in range(15, -1, -1):
        #     for j in range(len(self.track[i])-1, -1, -1):
        #         if self.track[i]:
        #             rank_tuple.append(self.track[i])
        #             count+=1
        #
        # if count == 2:
        #     return rank_tuple

        for i in range(len(self.track) - 1, -1, -1):  # From end to start
            tile = self.track[i]

            for j in range(len(self.track[i])-1, -1, -1):  # top camels first
                rank_tuple.append(self.track[i][j])
                if len(rank_tuple) == 2:
                    return tuple(rank_tuple)

        return ("", "")  # fallback


    def reset_leg(self):
        '''Resets the board for a new leg of the game.
            - Resets the pyramid
            - Resets the ticket tents
            - Empties the dice tents
            - Does not move camels
        '''

        self.pyramid.reset_leg() #what the frick is this
        self.ticket_tents = {}
        self.dice_tents = []

        for color in self.STYLES:
                self.ticket_tents[color] = [5, 3, 2, 2]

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
    ticket = board.take_ticket(rolled_die[0])
    print(f"Player took a {rolled_die[0]} ticket: {ticket}")
    print(board)

    first, second = board.get_rankings()
    print(f"First place: {first}, Second place: {second}")
    print("\nResetting leg...")
    board.reset_leg()
    print(board)
