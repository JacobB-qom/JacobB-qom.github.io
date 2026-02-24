# [FIXED by Claude]
# Original issue: All four getter methods were defined with an extra parameter,
#   e.g. `def getProcedure(self, procedure)`. This means calling
#   proc.getProcedure() raises TypeError: getProcedure() missing 1 required
#   positional argument. The extra parameters served no purpose — the methods
#   only return self.* values anyway.
# Fix applied:    Removed the extra parameter from all four getters so they
#   correctly take only `self`.
class Procedure:

    def __init__(self, procedure, date, drName, cost):
        self.procedure = procedure
        self.date = date
        self.drName = drName
        self.cost = cost

    def setProcedure(self, procedure):
        self.procedure = procedure

    def setDate(self, date):
        self.date = date

    def setdrName(self, drName):
        self.drName = drName

    def setCost(self, cost):
        self.cost = cost

    def getProcedure(self):
        return self.procedure

    def getDate(self):
        return self.date

    def getdrName(self):
        return self.drName

    def getCost(self):
        return self.cost

    def __str__(self):
        procedure_info = "Procedure: " + self.procedure
        procedure_info += "\nDate of Operation: " + self.date
        procedure_info += "\nDoctor Name: " + self.drName
        procedure_info += "\nCost of procedure: " + self.cost
        return procedure_info
