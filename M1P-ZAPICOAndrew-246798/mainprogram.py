# Andrew Gabriel Zapico 
# 246798 
# January 25, 2026
# I hereby attest to the truth of the following facts: I have not discussed the python code in my program with anyone other than my instructor or the teaching assistants assigned to this course.
# I have not used python code obtained from another student, or any other unauthorized source, whether modified or unmodified.
# If any python code or documentation used in my program was obtained from another source, it has been clearly noted with citations in the comments of my program.


from models.myclasses import *

# a. Create the following 3 producers
prod1 = Producer("Famille Perrin", "France")
prod2 = Producer("Thierry & Guy", "France")
prod3 = Producer("Gabriel Meffre", "France")

# b. Create a WineList object
winelist = WineList()

# c. Create the following 5 wines, and add each wine to the WineList
wine1 = Wine("La Vieille Ferme Rouge")
wine1.setVintage(2017)
wine1.setPrice(470.00)
wine1.setProducer(prod1)

wine2 = Wine("Fat Bastard Pinot Noir")
wine2.setVintage(2016)
wine2.setPrice(650.00)
wine2.setProducer(prod2)

wine3 = Wine("Fat Bastard Cabernet Sauvignon")
wine3.setVintage(2016)
wine3.setPrice(650.00)
wine3.setProducer(prod2)

wine4 = Wine("Laurus Viognier")
wine4.setVintage(2015)
wine4.setPrice(780.00)
wine4.setProducer(prod3)

wine5 = Wine("Laurus Viognier")
wine5.setVintage(2017)
wine5.setPrice(780.00)
wine5.setProducer(prod3)

winelist.addWine(wine1)
winelist.addWine(wine2)
winelist.addWine(wine3)
winelist.addWine(wine4)
winelist.addWine(wine5)

# d. Print the current wine list, format for printing is based on sample
print(winelist)
print("----------")

# e. Check for the following wines. AFTER checking, reprint the current wine list
print(winelist.checkWine("Fat Bastard Pinot Noir", 2016))
print(winelist.checkWine("Fat Bastard Pinot Noir", 2017))
print(winelist.checkWine("Fat Bastard Merlot", 2016))
print(winelist)
print("----------")

# f. Remove the following wines. AFTER removing, reprint the current wine list
print(winelist.removeWine("Laurus Viognier", 2018))
print(winelist.removeWine("Laurus Viognier", 2017))
print(winelist.removeWine("La Vieille Ferme Blanc", 2017))
print(winelist)
print("----------")
