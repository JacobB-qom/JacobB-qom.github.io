# each row records an employees 7-day work hours with seven columns
# create main function
def main():
    # create work hours 2d list
    workHours = [
        [2, 3, 4, 5, 8, 8],
        [5, 3, 6, 7, 4, 2],
        [4, 2, 6, 7, 4, 2],
        [4, 9, 7, 4, 3, 6],
        [3, 4, 6, 1, 7, 3],
        [1, 4, 2, 5, 7, 4]]
    # create empty list to store total weekly hours
    weeklyHours = []

    # iterate through workHours to sum each employee week
    for i in range(len(workHours)):
        # append the sum of hours for the current employee id
        weeklyHours.append([sum(workHours[i]), i])
    # sorting the weekly hours smallest to largest amount
    weeklyHours.sort()
    # display results
    for employeeHours in weeklyHours:
        print(f"Employee ID:{employeeHours[1]} Hours: {employeeHours[0]}")


# invoke the main function
main()
