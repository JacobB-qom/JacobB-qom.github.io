# from circleSub import Circle
# create an empty tuple
t = ()
print(t)
# create a tuple with string values
t1 = ("green", "red", "blue")
print(type(t1), t1)
# create a tuple from a list
t2 = tuple([7, 1, 2, 23, 4, 5, 4, 3])
print(type(t2), t2)
# or using list comprehension inside the tuple function
t3 = tuple([2 * x for x in range(1, 6)])
print(type(t3), t3)

# using built in functions with tuples
print(f"length is {len(t2)}")  # len() starts counting from 1
print(f"max is {max(t2)}")
print(f"min is {min(t2)}")
print(f"sum is {sum(t2)}")

# the index operator can be used to access an index
print(f"The first element is {t2[0]}")
# cannot do just like the string
# t2[1] = 2
# combine two tuples together
t4 = t2 + t3
print(t4)

# multiple tuples of the same elements
t4 *= 2
print(t4)

# can use the slice, in, and not in operators like in a list, comparisons are just like in a list

# obtain a list from a tuple
li1 = list(t2)
li1.sort()
t4 = tuple(li1)
t5 = tuple(li1)
print(t4)
print(t4 == t5)

# iterate through a tuple
for t in t2:
    print(t, end=" ")
print()

# count method will return the number of times the given element disappears
print(t4.count(4))

# index method returns the first occurrence of the given element
# index(element, startingIndex (optional), endingIndex (optional))
print(t4.index(4))  # finds the first occurrence
print(t4.index(3, 1,  3))

# a tuple contains a fixed list of elements. an individual element in a tuple may be mutable
# create a tuple of circles objects and change their radius
# circles = (Circle(2), Circle(4), Circle(6))
# circles[0].setRadius(30)
# print(f"Circle object at index 0 radius is {circles[0].getRadius()}")

# packing puts values into a new tuple
# unpacking extracts those values into a single variable
# python allows you to create a tuple from comma-seperated values
# this is called automatic packing of a tuple
t = 4, 6, 2
print(type(t), t)

# python can automatically unpack a sequence, allowing you to assign a sequence of values to individual variables
v1, v2 = range(2, 4)
print(v1)
print(v2)

# in unpacking a tuple number of variables on the left should be equal
# to the number of values in the given tuple
# python uses a special syntax to pass optional arguments for tuple unpacking
# assign the first and last value to v1 and v3
# remaining elements will be assigned to v2
v1, *v2, v3 = ("Hello", "How", "Are", "You")
print(v1)
print(v2)
print(v3)
