class CellPhone:
    def __init__(self, manufact, model, price):
        self.manufact = manufact
        self.model = model
        self.retail = price  # FIXED: was `self.retail = retail` — `retail` is not a parameter; parameter is named `price`

    def setManufact(self, manufact):
        self.manufact = manufact

    def setModel(self, model):
        self.model = model

    def setRetailPrice(self, price):
        self.retail = price

    def getManufact(self):
        return self.manufact

    def getModel(self):
        return self.model

    def getRetailPrice(self):
        return self.retail
