# a set can contain the elements of the same or mixed types
# each element in a set must be hashable
# hashable is an object if the hash value never changes during its lifetime
# all immutable objects are hashable
# lists, sets, and dictionaries are not hashable
# this means you cannot add a list, set, or dictionary element to a set
# more info can be found in book chapter 21

# create an empty set
# python uses braces for sets AND dictionaries
# {} denotes an empty dictionary
# use the set function to make a set
s = {}  # this is an empty dictionary
print(type(s), s)
s = set()  # this is an empty set
print(type(s), s)

# create a set with 3 elements
s1 = {1, 3, 5}
print(s1)

# create a set from a tuple
s2 = set((1, 3, 5, 7, 9))
print(s2)

# create a set from a list
s3 = set([12, 2, 4, 6, 8, 10])
print(s3)

# li = [1, 2, 3, 4, 5, 6]  # lists are not hashable
# s4 = {li}  # cannot assign to a set this way

# turn a set into a list
li = sorted(s3)
print(li)

s3 = set(li)
print(s3)

# to remove elements from a set
# s3.clear()

# a set is considered to be heterogeneous
s = {True, 1, 2.45, "hello"}

# create a set from a string
# if a character appears twice it will only appear once in the set
# sets do not have duplicates
s4 = set("ababababcabcacad")
print(s4)

# in and not in operators on sets
print(1 in s)
print(1 not in s)

# built-in functions that can be used with sets
print(f"length is {len(s3)}")  # len function starts at 1
print(max(s3))
print(min(s3))
print(sum(s3))

# create sets for season months
summer = {"Jun", "Jul", "Aug"}
fall = set(("Sep", "Oct", "Nov"))
winter = set()  # empty set

# sets can be modified which makes them mutable objects
# you can add and remove elements from a set
# using the add method and the remove method
winter.add("Dec")
winter.add("Jan")
winter.add("Feb")

spring = {"Mar", "Apr", "May"}

# may is already in the set, it will not be added into
spring.remove("May")
print(spring)
spring.add("May")
print(spring)

# throw key error exception if element doesnt exist to be removed
# spring.remove("April")
# discard method does not throw error, may be used instead of remove
spring.discard("April")

# union, difference, intersection
# add one more element to the seasons
summer.add("Sep")
fall.add("Dec")
winter.add("Mar")
spring.add("Jun")
print(summer)
print(fall)
print(winter)
print(spring)
# intersection of two sets is a set that contains the elements that appear in both sets
change1 = fall.intersection(summer)
change2 = fall & summer  # also intersection using the & operator
print(f"The intersection between fall and summer is {change2}")

# the union of two sets is a set that contains all the elements from both sets
# use the union method or the straight divider operator |
change1.union(fall.intersection(summer))
print(change1)

change3 = change1.union(fall.intersection(winter))
print(change3)

change4 = change1.union()

allMonths = (summer.union(fall)).union(winter.union(spring))
print(allMonths)

set1 = {"green", "blue", "yellow", "red"}
set2 = {"green", "orange", "purple"}
set3 = set1.union(set2)
set4 = set1 | set2
print(set3)
print(set4)

# difference between set1 and set2 is a set that contains the elements in set1 but not set 2
# use the difference method or - operator
set5 = set1.difference(set2)
set6 = set1 - set2
print(set5)
print(set6)

