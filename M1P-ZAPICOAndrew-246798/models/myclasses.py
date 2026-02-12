# Andrew Gabriel Zapico 
# 246798 
# January 29, 2026
# I hereby attest to the truth of the following facts: I have not discussed the python code in my program with anyone other than my instructor or the teaching assistants assigned to this course.
# I have not used python code obtained from another student, or any other unauthorized source, whether modified or unmodified.
# If any python code or documentation used in my program was obtained from another source, it has been clearly noted with citations in the comments of my program.


class Producer:
    def __init__(self, name, country):
        self.name = name
        self.country = country
    
    def getCountry(self):
        return self.country
    
    def getName(self):
        return self.name
    
    def __str__(self):
        return f"{self.name}, {self.country}"
    
class Wine:
    def __init__(self, name): # none is used as a placeholder since we will set these using methods below
        self.name = name
        self.vintage = None
        self.price = None
        self.producer = None

    def setVintage(self, vintage):
        self.vintage = vintage

    def setPrice(self, price):
        self.price = price

    def setProducer(self, producer):
        self.producer = producer

    def getName(self):
        return self.name

    def getVintage(self):
        return self.vintage

    def getPrice(self):
        return self.price
    
    def getProducer(self):
        return self.producer

    def __str__(self):
        #  format is based on the samples, self.producer is a combination of name and country since we'll use the producer class (ex: pr1 = Producer("Name", "Country"))
        return f"{self.name}, {self.vintage}. {self.producer}. PHP {self.price}" 

class WineList:
    def __init__(self):
        self.winelist = []

    def addWine(self, wine):
        self.winelist.append(wine)

    def getWine(self):
        return self.winelist

    def checkWine(self, name, vintage):
        for wine in self.winelist:
            if wine.getName() == name and wine.getVintage() == vintage:
                return wine
        return False

    def removeWine(self, name, vintage):
        for wine in self.winelist:
            if wine.getName() == name and wine.getVintage() == vintage:
                self.winelist.remove(wine)
                return f"{wine} has been removed"
        return f"Wine does not exist"

    def __str__(self):
        details = ""
        for wine in self.winelist:
            details += str(wine) + "\n"
        return details
    