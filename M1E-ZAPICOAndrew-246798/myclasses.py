# Andrew Gabriel Zapico 
# 246798 
# January 25, 2026
# I hereby attest to the truth of the following facts: I have not discussed the python code in my program with anyone other than my instructor or the teaching assistants assigned to this course.
# I have not used python code obtained from another student, or any other unauthorized source, whether modified or unmodified.
# If any python code or documentation used in my program was obtained from another source, it has been clearly noted with citations in the comments of my program.

class Burger:
    def __init__(self):
        self.burgercost = 0
        self.angusnum = 0
        self.wagyunum = 0
        self.cheese = 0
        self.veggieoption = False

    def addPatty(self, pattytype, pattynum):
        if pattytype == "Angus":
            self.angusnum += pattynum
            self.burgercost += 75 * pattynum
        elif pattytype == "Wagyu":
            self.wagyunum += pattynum
            self.burgercost += 100 * pattynum
        else:
            print("Patty type can only be 'Angus' or 'Wagyu'")
    
    def addCheese(self, cheesenum):
        self.cheese += cheesenum
        self.burgercost += 25 * cheesenum
    
    def addVeggies(self): # veggies will always be false (no veggies in burger) unless this method is called
        self.veggieoption = True
            
    def __str__(self):
        if self.veggieoption == True:
            veggie = "With Veggies"
        else: 
            veggie = "No Veggies"

        return f"Total Patties: {self.angusnum + self.wagyunum}\n\t Wagyu Patties: {self.wagyunum}\n\t Angus Patties: {self.angusnum}\n Cheese Slices: {self.cheese}\n {veggie} \n Total Cost: {self.burgercost}"
    
class Side:
    def __init__(self, sidetype=None, size=None): # none is used because I will be using methods to set my size and type
        self.sidetype = sidetype
        self.size = size
        self.sidecost = None
        if sidetype and size: # both must be true to run the method to get cost of side
            self.setcost()

    def settype(self, sidetype):
        self.sidetype = sidetype
        # changes the price after changing the type (since type is set first and we need both type and size to be true, cost will still be None)
        # makes sure that we don't get a large size with 50 pesos for example (for fries)
        self.setcost()

    def setsize(self, size):
        self.size = size
        # changes the price after changing the size
        self.setcost()

    def setcost(self):
        prices = { # nested dictionary for type, size, and prices
            "Fries": {"Medium": 50, "Large": 75},
            "Onion Rings": {"Medium": 60, "Large": 90},
            "Bacon Chips": {"Medium": 70, "Large": 105}
        }

        if self.sidetype in prices and self.size in prices[self.sidetype]: # checks that the chosen side exists, and the size exists for that side AND THEN we can get the price
            self.sidecost = prices[self.sidetype][self.size]
        else: 
            self.sidecost = None # this is where the self.setcost() in the setype and setsize is used, it will only change from None to a specific price if both are True

    def __str__(self):
        if self.sidetype and self.size and self.sidecost:
            return f"{self.size} {self.sidetype}: PHP {self.sidecost}" # capitalize is used    
        else:
            return "Side is not finished, please ensure you have chosen a type and size"

class Order:
    def __init__(self):
        self.burgers = []
        self.sides = []

    def addburger(self, burger):
        self.burgers.append(burger)

    def addsides(self, side):
        self.sides.append(side)

    def totalburger(self):
        return f"Total Burgers: {len(self.burgers)}" 
    
    def totalsides(self):
        return f"Total Sides: {len(self.sides)}"
    
    def totalcost(self):
        total = 0
        for burger in self.burgers:
            total += burger.burgercost # gets the cost from the Burger class
        for side in self.sides:
            total += side.sidecost # gets the cost from the Sides class
        return f"Total Order Cost: PHP {total}"
    
    def __str__(self): # very fun formatting this part :)
        final = "Summary of Burgers and Fries\n"

        # for the burger
        final += "------\nBurgers\n------\n"
        for burger in self.burgers:
            final += str(burger) + "\n"

        # for the sides
        final += "------\nSides\n------\n"
        for side in self.sides:
            final += str(side) + "\n"
        
        # final price
        final += "------\nSummary of Order\n------\n"
        final += f"{self.totalburger()}\n{self.totalsides()}\n{self.totalcost()}" 
        return final
