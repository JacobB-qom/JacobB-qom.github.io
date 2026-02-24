# read data from a webpage
# http://liveexample.pearsoncmg.com/data/Lincoln.txt
# https://www.facebook.com/privacy/policy
# https://www.ucmo.edu
# import urllib.request module
# if not present, pip install urllib
# URL = Uniform Resource Locator
# the http(s):// prefix is required
# url for the url open function to recognize a valid url
import urllib.request
from pprint import pprint

# get the score code from the website
# requesturl = urllib.request.urlopen('https://www.ucmo.edu/')
# pprint(requesturl.read())


def main():
    # prompt user to input a valid url
    url = input("Enter a url for a file: ").strip()
    # urlopen function opens a url resource like a file
    input1 = urllib.request.urlopen(url)
    # data is read from the url using read() which is going to read in raw data in bytes
    # invoke the decode method to convert the raw data into strings
    s = input1.read().decode()
    # convert the string into lowercase letters
    counts = countLetters(s.lower())

    # iterate through the sequence and display
    # the letter for each index and how many occurences
    for i in range(len(counts)):
        # only displaying character that occurred
        if counts[i] != 0:
            print(chr(ord('a') + i) + " appears " + str(counts[i]) + (" time" if counts == 1 else " times"))


def countLetters(s):
    # create and initialize the list to store the counts
    counts = 26 * [0]
    # iterate through the sequence
    for ch in s:
        # check character if its a letter
        if ch.isalpha():
            # convert the letter to its index and increment by 1
            counts[ord(ch) - ord('a')] += 1
    return counts


main()
