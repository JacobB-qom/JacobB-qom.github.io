

        if urlString not in listOfTraversedURLs:
            listOfTraveresedURLs.append(urlString)
            print("Crawl", urlString)

            for s in getSubURLs(urlString):



def getSubURLs(urlString):
    lst = []
    try:
    input = urllib.request.urlopen(urlString)
    text = input.read().decode()
    # initialize current to 0
    current = 0
    # in the current line looking for text that starts with https
    current = text.find("https:", current)
    while current > 0:
        endIndex = text.find("\"", current)
        # ensure that the correct url is found
        if endIndex > 0:
            lst.append(text[current:endIndex])
            current = text.find("https:", endIndex)
        else:
            current = -1
    # catch any errors
    except Exception as ex:
        print("Error:", ex)

    return lst