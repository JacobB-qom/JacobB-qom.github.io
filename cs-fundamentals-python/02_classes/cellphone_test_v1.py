# [FIXED by Claude] Multiple issues in original code:
#   1. Import used wrong casing: `from CellPhone import CellPhone` — module is `cellphone` (lowercase)
#   2. Double class reference: `CellPhone.CellPhone(...)` — should be just `CellPhone(...)`
#   3. `phone.model()` called as method — `model` is an attribute, getter is `getModel()`
#   4. `format(..., sep="")` — format() does not accept `sep` parameter; used f-string instead
from cellphone import CellPhone

def main():
    man = input("Enter the manufacturer: ")
    mod = input("Enter the model number: ")
    retail = float(input("Enter the retail price: "))

    phone = CellPhone(man, mod, retail)

    print("Here is the data that you entered")
    print("Manufacturer:", phone.getManufact())
    print("Model:", phone.getModel())
    print(f"Retail Price: ${phone.getRetailPrice():,.2f}")


main()
