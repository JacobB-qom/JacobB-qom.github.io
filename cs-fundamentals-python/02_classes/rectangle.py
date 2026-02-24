# [FIXED by Claude]
# Original issue: (1) getHeight() returned bare `height` and getWidth() returned
#   bare `width` — both are unbound names that don't exist in scope, causing a
#   NameError every time either getter was called.
#   (2) getArea(self, width, height) and getPerimeter(self, width, height) took
#   width and height as extra parameters, so callers had to pass the dimensions
#   in again even though they were already stored on self. This made the instance
#   attributes useless for those methods.
# Fix applied:    getHeight/getWidth now return self.height and self.width.
#   getArea/getPerimeter take no extra parameters and compute from self.width
#   and self.height directly.
class Rectangle:

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def setWidth(self, width):
        self.width = width

    def setHeight(self, height):
        self.height = height

    def getHeight(self):
        return self.height

    def getWidth(self):
        return self.width

    def getArea(self):
        return self.width * self.height

    def getPerimeter(self):
        return (self.width * 2) + (self.height * 2)
