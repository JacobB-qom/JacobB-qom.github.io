from stack import Stack
def main():
    grades = Stack()
    # [FIXED by Claude] Missing closing quote around 'REVERSE' in prompt text
    score = input("Enter a test score, 'DONE' to quit, 'REVERSE' to remove last: ")
    while score != "DONE":
        if score == "REVERSE":
            if grades.isEmpty():
                print("There are no scores")
            else:
                remove = grades.pop()
                print("the grade", remove, "has been removed")
        if score.isdigit():
            grades.push(int(score))
        score = input("Enter a test score, 'DONE' to quit, 'REVERSE' to remove last: ")
    displayResults(grades)

def displayResults(grades):
    total = 0
    count = 0
    print("Test scores that were entered: ")
    while grades.size() > 0:
        grade = grades.pop()
        total += grade
        count += 1
        print(grade, end = "")
        if not grades.isEmpty():
            print(", ", end = "")
    print()
    average = total/count
    print("the average is: ", average)
    print("the letter grade is: ", findLetterGrade(average))

def findLetterGrade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
    
main()
    

