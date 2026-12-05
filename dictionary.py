import pickle

'''The binary file UNdict.dat stores a dictionary-valued dictionary containing data for 193 UN countries 
(e.g., {"Canada": {"cont": "North America", "popl": 34.8, "area": 3855000}}'''

def main():
    nations = getDictionary("UNdict.dat")
    continent = input("Enter the name of a continent other than Antarctica: ")
    continentDict = constructContinentNations(nations, continent)
    displaySortedResults(continentDict)

def getDictionary(fileName):
    infile = open(fileName, 'rb')
    nations = pickle.load(infile) # BLANK 1: load dictionary from binary file
    # wrong one => {line.rstrip() for line in infile}
    infile.close()
    return nations

def constructContinentNations(nations, continent):
    continentDict = {}
    for nation in nations:
        if  nations[nation]["cont"] == continent:  # BLANK 2: check if country's continent matches
            continentDict[nation] = nations[nation]
    return continentDict

def displaySortedResults(dictionaryName):
    continentList = sorted(dictionaryName.items(),
                           key=lambda k: k[1]["popl"], reverse=True)  # BLANK 3: sort key for population
                            # Each element k in .items() is a 2-tuple of (key, value)
    for k in continentList:
        print("{0:s}: {1:,.2f}".format(k[0], k[1]["popl"]))

main()