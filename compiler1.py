memoryAddress = 5000
tRegister = 0

def getInstructionLine():
    global memoryAddress, tRegister
    returnText = f"addi $, $t{tRegister}, {memoryAddress}"
    tRegister += 1
    memoryAddress += 4
    return returnText

f = open("program1.c", "r")

lines = f.readlines()

outputText = ""

for line in lines:
    outputText += getInstructionLine() + "\n"

outPutFile = open("output.asm", "w")

outPutFile.write(outputText)

outPutFile.close()

f.close()



