memoryAddress = 5000
tRegister = 0
vars = dict()

def getInstructionLine(varName):
    global memoryAddress, tRegister
    tRegisterName = f"$t{tRegister}"
    setVariableRegister(varName, tRegisterName)
    returnText = f"addi, {tRegisterName}, $zero, {memoryAddress}"
    tRegister += 1
    memoryAddress += 4
    return returnText

def setVariableRegister(varName, tRegister):
    vars[varName] = tRegister

def getVariableRegister(varName):
    if varName in vars:
        return vars[varName]
    else:
        return "ERROR"

def getAssignmentLines(val, varName):
    global tRegister
    outputText = f"""addi $t{tRegister}, $zero, {val}
sw $t{tRegister}, 0({getVariableRegister(varName)})"""
    tRegister += 1
    return outputText

f = open("program2.c", "r")

lines = f.readlines()

outputText = ""

for line in lines:
    if line.startswith("int "):
        _, var = line.split()
        var = var.strip(";")
        outputText += getInstructionLine(var) + "\n"
    elif "= " in line:
        varName, _, val = line.split()
        outputText += getAssignmentLines(val, varName) + "\n"
    else:
        pass

outPutFile = open("output.asm", "w")

outPutFile.write(outputText)

outPutFile.close()

f.close()



