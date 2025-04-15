memoryAddress = 5000

def getInstructionLine():
    returnText = f"addi $t0, $zero, {memoryAddress}"
    memoryAddress += 4
    return returnText

f = open("program1.c", "r")
lines = f.readlines()
outputText = ""

for line in lines:
    outputText += getInstructionLine() + "\n"

    
