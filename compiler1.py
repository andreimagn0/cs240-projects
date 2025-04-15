memoryAddress = 5000
tRegister = 0

def getInstructionLine():
    global memoryAddress, tRegister
    returnText = f"addi $, $t{tRegister}, {memoryAddress}"
    tRegister += 1
    memoryAddress += 4
    return returnText

def getVariableRegister(varName):
    if varName == "a":
        return "$t0"
    elif varName == "b":
        return "$t1"
    elif varName == "c":
        return "$t2"
    else:
        return "ERROR"

def getAssignmentLines(val, varName):
    global tRegister
    outputText = f"""addi $t {tRegister}, $zero, {val}
sw $t{tRegister}, 0({getVariableRegister(varName)})"""
    tRegister += 1
    return outputText

f = open("program1.c", "r")

lines = f.readlines()

outputText = ""

for line in lines:
    if line.startswith("int "):
        _, var = line.split()
        outputText += getInstructionLine()
    elif "= " in line:
        varName, _, val = line.split()
        outputText += getAssignmentLines(val, varName) + "\n"
    else:
        pass

outPutFile = open("output.asm", "w")

outPutFile.write(outputText)

outPutFile.close()

f.close()



