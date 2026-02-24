# [FIXED by Claude]
# Original issue: The for-loops inside test1() and test2() were not indented —
#   they sat at module level, running once at import time on a stale/undefined
#   `lyst`. The function bodies themselves were just `lyst = []` (no loop), so
#   the Timer calls benchmarked functions that did essentially nothing, and the
#   module-level loops crashed with a NameError on lyst.
# Fix applied:    Indented both for-loops to be inside their respective function
#   bodies so each function actually builds the list when called.
import timeit
from timeit import Timer

def test1():
    lyst = []
    for i in range(1000):
        lyst = lyst + [i]

def test2():
    lyst = []
    for i in range(1000):
        lyst.append(i)

def test3():
    lyst = [i for i in range(1000)]

def test4():
    lyst = list(range(1000))

def main():
    t1 = Timer("test1()", "from __main__ import test1")
    print("concat ", t1.timeit(number=1000), "milliseconds")
    t2 = Timer("test2()", "from __main__ import test2")
    print("append ", t2.timeit(number=1000), "milliseconds")
    t3 = Timer("test3()", "from __main__ import test3")
    print("comprehension ", t3.timeit(number=1000), "milliseconds")
    t4 = Timer("test4()", "from __main__ import test4")
    print("list range ", t4.timeit(number=1000), "milliseconds")

main()
