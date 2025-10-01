'''
    File: battleship.py
    Author: Luke Flaker
    Course: CSC 120, Spring 2024
    Purpose:the purpose of this function is to 
        simulate a battleship game, with a placement
        file and a guess file. The function is also 
        able to proccess many errors in the format
        of each file. The function creates a 10x10 grid
        consisting of the ships placements. The function
        then outputs the result of each guess.
'''
import sys
class GridPos:
    '''This class represents the information at each grid position.
    
        The class defines the methods for initalizes the atributes
        at each position.
    '''
    def __init__(self,x,y):
        '''initalizes the attriubtes of each grid position.
        These include if there is a ship at such grid psotion,
        it's x coordinate, y coordinate, and if the grid position
        has been guessed.

        Paramters:GridPos object,x/y coordinates from guess file.

        Returns: None
        '''
        self._ship=None
        self._x=x
        self._y=y
        self._guessed=False
    def __str__(self):
        if not self._ship:
            return "."
        else:
            return self._ship._type
class Board:
    '''This class represnts the entire grid of the battlsehip game.

    The class defines the methods for creating a 10x10 grid, adding
    a ship, and processing guesses.
    '''
    def __init__(self):
        '''initalizes the attributes of the board, which are the 10x10
        grid and a list of ships on the board.

        Paramters: self object

        Returns:None
        '''
        self._grid=[]
        self._ships=[]
    def create_grid(self):
        '''creates a 10x10 grid of grid position objects
        from the gridpos class. This is represnted as a 
        2-D list.
        
        Paramters: self._grid

        Returns:None
        '''
        for y in range(10):
            inner_list=[]
            for x in range(10):
                inner_list.append(GridPos(x,y))
            self._grid.append(inner_list)
    def add_ship(self,ship,x1,y1,x2,y2):
        '''adds a ship to the board from the placement file.
        checks for proper placement and updates the Grid position.
        Also updates the ship object positions, and the ship list
        for self._ships.

        Paramters: ship object, and 2 pairs of x,y coordinates.

        Returns:None/Error message
        '''
        if y1==y2:  # check horizontal ships
            for x in range(min(x1,x2),max(x1,x2)+1):
                if self._grid[y1][x]._ship!=None:  # overlapping ship
                    print("ERROR: overlapping ship:",
                          ship._type,x1,9-y1,x2,9-y2)
                    sys.exit(0)  # exit program
                self._grid[y1][x]._ship=ship
                ship._positions.append((x,y1))
        if x1==x2:  # check vertical ships
            for y in range(min(y1,y2),max(y1,y2)+1):
                if self._grid[y][x1]._ship!=None:   
                    print ("ERROR: overlapping ship:",
                           ship._type,x1,9-y1,x2,9-y2)
                    sys.exit(0)
                self._grid[y][x1]._ship=ship  # update grid
                ship._positions.append((x1,y))  # update ship object positions
        self._ships.append(ship)   # add to ship list
    def guesses(self,x,y):
        '''processes the guesses form the guess file.
        prints a statment of the outcome of the guess,
        which includes hit, miss,repeat guesses, sunken
        ships, and game over.

        Paramters: grid object, x,y coordinates from guess file.
        
        returns: Printed Statements of outcome
        '''
        position=self._grid[y][x]  # access gridpos object
        if position._ship is None:  # checks for ship ojbect at pos.
            if position._guessed==True:
                print("miss (again)")  # position already guesed.
            else:
                position._guessed=True  
                print ("miss")
            return
        if position._guessed!=True: 
            position._ship._remaining-=1  # subtract positions remaining
        if position._ship._remaining==0:  # checks for no positions left
            print("{} sunk".format(position._ship._type))
            self._ships.remove(position._ship)
            position._guessed=True
            if self._ships==[]:  # list of ships if empty: game over
                print("all ships sunk: game over")
                sys.exit(0)  # exit program
            else:
                return
        if position._guessed==True:
            print("hit(again)")
            return
        else:
            position._guessed=True
            print("hit")
            return
    def __str__(self):
        for list in self._grid:
            for position in list:
                print (position,end=" ")
            print()
    

class Ship:
    '''this class represnts the ship object.

    The class defines the methods for initalizing
    the attributes of the ship object. This includes
    the ship type, size, positions it occupies, and 
    remaining positions left.
    '''
    def __init__(self,type,size):
        '''defines the methods for initalizing
        the attributes of the ship object derived
        from the placement file.

        Paramters: ship object,type,size.
        
        returns:None
        '''
        self._type=type
        self._size=size
        self._positions=[]  # added in add_ship function.
        self._remaining=size  # initalized as size
    def __str__(self):
        return self._type

def read_files(placement_file,guess_file):
    '''reads both the placement and guess files.checks for 
    errors in placement file excluding overlapping ship.
    checks for legal guesses in guess file. 
    It also Transposes the coordinates of the placement file.
    
    Parameters: placement file and guess file

    Returns: None/ Error messages
    '''
    board=Board()
    board.create_grid()
    ship_dict={"A":0,"B":0,"S":0,"D":0,"P":0}
    for line in placement_file:
        sline=line.strip().split()
        type=str(sline[0])
        x1,y1=int(sline[1]),9-int(sline[2])  # 9- for transposing coordinates
        x2,y2=int(sline[3]),9-int(sline[4])
        size=check_for_placement_errors(type,x1,y1,x2,y2,line)
        ship_dict[type]+=1  # ship count tracker
        ship=Ship(type,size)
        board.add_ship(ship,x1,y1,x2,y2)
    for key in ship_dict:
        if ship_dict[key]!=1:   # checks for one of each ship
            print ("ERROR: fleet composition incorrect")
            sys.exit(0)
    for line in guess_file:
        line=line.strip().split()
        if len(line)>1:
            x=int(line[0])
            y=9-int(line[1])  # 9- for transposing coordinates
            if x>9 or y>9 or x<0 or y<0:  # coordinates out of bounds
                print ("illegal guess")
            else:
                board.guesses(x,y)

def check_for_placement_errors(type,x1,y1,x2,y2,line):
    '''This is a helper function of read file to check 
    errors of placement file. These include incorrect 
    fleet composition, out of bounds ship, diagnoal ship, 
    and incorrect ship size.

    Paramters: ship type, line from file, and coordinate pairs.

    returns: valid size of ship
    '''
    if type not in "ABSDP":  # type not in game
        print ("ERROR: fleet composition incorrect")
        sys.exit(0)
    else:
        dic={"A":5,"B":4,"S":3,"D":3,"P":2}
        size=dic[type]  # initalizes size from type of ship
    if x1>9 or x1<0 or x2>9 or x2<0:  # out of bounds
        print ("ERROR: ship out-of-bounds: "+line)
        sys.exit(0)
    if y1>9 or y1<0 or y2>9 or y2<0:
        print ("ERROR: ship out-of-bounds: "+line)
        sys.exit(0)
    x_difference,y_difference=x2-x1,y2-y1
    if x_difference>0 and y_difference>0:  # diagonal
        print ("ERROR: ship not horizontal or vertical: "+line)
        sys.exit(0)
    if x1==x2:
        if max(y2,y1)-min(y2,y1)+1 !=size:  # invalid ship size
            print ("ERROR: incorrect ship size: "+line)
            sys.exit(0)
    if y1==y2:
        if max(x1,x2) - min(x2,x1)+1 !=size:
            print ("ERROR: incorrect ship size: " + line)
            sys.exit(0)
    return size
def main():
    placement_file=open(input(),"r")
    guess_file=open(input(),"r")
    read_files(placement_file,guess_file)
main()

