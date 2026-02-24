# [FIXED by Claude]
# Original issue: The test() function used a nested loop — for every character
#   in the outer while loop it re-iterated the entire string, pushing AND
#   immediately popping each letter. This meant the stack was always empty at
#   the end and the comparison was comparing popped letters to a list that grew
#   chaotically. The function returned the wrong answer for every input.
# Fix applied:    Two separate loops — first push every character onto the stack,
#   then pop one character per iteration and compare it to the original string
#   left-to-right. Because a stack reverses order, a palindrome is the only
#   case where reversed == forward, so mismatches are caught immediately.
from stack import Stack
# Tests: "noon", "racecar", "tacocat", "yay", "pop" should return True

def test(first):
    s = Stack()
    for letter in first:
        s.push(letter)
    for letter in first:
        if s.pop() != letter:
            return False
    return True


def main():
    word = str(input("Enter a word to check: "))
    print(test(word))
main()
