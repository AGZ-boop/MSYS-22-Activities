# Andrew Gabriel Zapico 
# 246798 
# January 25, 2026
# I hereby attest to the truth of the following facts: I have not discussed the python code in my program with anyone other than my instructor or the teaching assistants assigned to this course.
# I have not used python code obtained from another student, or any other unauthorized source, whether modified or unmodified.
# If any python code or documentation used in my program was obtained from another source, it has been clearly noted with citations in the comments of my program.

from myclasses import *

b = Burger()
b.addPatty("Wagyu", 1)
b.addPatty("Angus", 1)
b.addCheese(3)
b.addVeggies()

s1 = Side()
s1.settype("Fries")
s1.setsize("Large")

s2 = Side()
s2.settype("Onion Rings")
s2.setsize("Medium")

s3 = Side()
s3.settype("Bacon Chips")
s3.setsize("Large")

order = Order()
order.addburger(b)
order.addsides(s1)
order.addsides(s2)
order.addsides(s3)
print(order)