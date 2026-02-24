class TV:
    def __init__(self):
        self.channel = 1  # default channel
        self.volumeLevel = 1  # default volume
        self.on = False  # default tv is off

    # methods for turning on and off the tv
    def turnOn(self):
        self.on = True

    def turnOff(self):
        self.on = False

    # getting the channel
    def getChannel(self):
        return self.channel

    # setting the channel
    def setChannel(self, channel):
        # tv needs to be on and channel range is 1 - 120
        if self.on and 1 <= self.channel <= 120:
            self.channel = channel

    # method to get volume
    def getVolume(self):
        return self.volumeLevel

    # method to change volume
    def setVolume(self, volumeLevel):
        # tv needs to be on and the volume needs range 1 - 7
        if self.on and 1 <= volumeLevel <= 7:
            self.volumeLevel = volumeLevel

    # method to channel up
    def channelUp(self):
        # check if tv is on and the channel is less than 120
        if self.on and self.channel < 120:
            self.channel += 1

    # method cor channel down
    def channelDown(self):
        # check if tv is on and channel is greater than 1
        if self.on and self.channel > 1:
            self.channel -= 1

    # method for volume up
    def volumeUp(self):
        # check if tv is on and volume less than 7
        if self.on and self.volumeLevel < 7:
            self.volumeLevel += 1

    # method for volume down
    def volumeDown(self):
        # check if tv is on and volume less than 7
        if self.on and self.volumeLevel < 7:
            self.volumeLevel -= 1
