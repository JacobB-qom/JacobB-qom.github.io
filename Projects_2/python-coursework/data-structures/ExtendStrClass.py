class MyString(str):

    def __init__(self, string=""):
        super().__init__()

    def indexOf(self,ch,fromIndex):
        for i in range(fromIndex, len(self)):
            if self[i] == ch:
                return i

        return -1

    def lastIndexOf(self, ch, fromIndex):
        for i in range(fromIndex, -1, -1):
            if self[i] == ch:
                return i
        return -1
def main():

    s = MyString("programming. programming.")
    ch = 'i'
    print(s.indexOf(ch, 10))
    print(s.indexOf(ch,4))
    print(s.lastIndexOf(ch, 11))
    print(s.lastIndexOf(ch, 9))

main()