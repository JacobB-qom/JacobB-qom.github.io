# looking at how to handle exceptions
def main():
    # try block with code that could throw an exception
    try:
        num1 = int(input("Enter an integer: "))
        num2 = int(input("Enter an integer: "))

        result = num1 / num2

        print(f"Result is {result}")

    # catch division by 0 error
    except ZeroDivisionError as zd:
        print(f"Division by zero {zd}")

    except:
        print("Something wrong as input")

    else:  # will execute after the try block finishes successfully
        print("No exceptions")

    finally:  # no matter what will be executed
        print("The finally clause is always executed")


main()
