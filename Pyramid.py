import random
from colorama import Fore, Back, Style, init

class Pyramid:
    def __init__(self, camel_styles:dict[str, str]):
        '''Creates a pyramid of dice for the game Camel Up.'''
        self.STYLES = camel_styles
        self.DIE_VALUES = [1, 2, 3] #values of 1 to 3
        self.DIE_COLORS = ["r", "g", "b", "y", "p"]
        self.remaining_dice = ["r", "g", "b", "y", "p"] #list

    def shake(self):
        '''Shakes the pyramid to remove a random color from the remaining dice.

            Return
                tuple[str, int] - A tuple representation of the rolled die
                                  If there are no dice remaining, return ("", 0)
        '''

        die_colors_copy = self.DIE_COLORS.copy()

        #if there's still dice in the container, keep shaking
        if len(self.remaining_dice) != 0:
            die_val = random.randint(1,3) #randint chooses a random integer between 1,3 inclusive
            die_colors = random.choice(self.remaining_dice) #chooses a random value from the remaining dice and assigns it
            #to the variable die_colors

            if die_colors in self.remaining_dice: #if die_color just chosen is in remaining dice, i need to remove it
                self.remaining_dice.remove(die_colors)

            return (die_colors, die_val)

        else: #if there's no more dice
            return ("", 0)

        #randomize the pyramid which generates a random color or dice

    def reset_leg(self):
        '''Ensures that all dice colors are returned to the pyramid
        '''
        self.remaining_dice = ["r", "g", "b", "y", "p"]


    def __str__(self):
        dice_str="Remaining dice: "
        for die in self.remaining_dice:
            dice_str+=self.STYLES[die[0]]+die[0]+Style.RESET_ALL+" "
        return dice_str

if __name__ == "__main__":
    STYLES= {
            "r": Back.RED+Style.BRIGHT,
            "b": Back.BLUE+Style.BRIGHT,
            "g": Back.GREEN+Style.BRIGHT,
            "y": Back.YELLOW+Style.BRIGHT,
            "p": Back.MAGENTA
    }
    pyramid = Pyramid(STYLES)
    print(pyramid)
    num_rolls=3
    for _ in range(num_rolls):
        rolled_die = pyramid.shake()
        print(f"{rolled_die} was shaken from the pyramid")
    print(pyramid)
