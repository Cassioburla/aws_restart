import json


def readJsonFile(fileName):
    dados = ""
    try:
        with open(fileName) as json_file:
            dados = json.load(json_file)
    except IOError:
        print("Could not read arquivo")
    return dados