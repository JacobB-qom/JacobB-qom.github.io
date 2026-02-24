def main():
    states = {}
    stFile = open("states.txt", "r")
    abFile = open("abbr.txt", "r")
    state = stFile.readline()
    while state != "":
        state = state.rstrip("\n")
        abbreviation = abFile.readline()
        abbreviation = abbreviation.rstrip("\n")
        states[state] = abbreviation
        state = stFile.readline()

    state_name = input("Enter a state name (press enter to quit): ")
    while state_name != "":
        if state_name not in states:
            print(state_name, "not in states, try again")
        else:
            print("The abbreviation for ", state_name, "is:", states[state_name])
        state_name = input("Enter a state name (press enter to quit): ")

main()
        
