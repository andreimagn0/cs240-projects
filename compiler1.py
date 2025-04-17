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

def getAssignmentLinesImmediateValue(val, varName):
    global tRegister
    outputText = f"""addi $t{tRegister}, $zero, {val}
sw $t{tRegister}, 0({getVariableRegister(varName)})"""
    tRegister += 1
    return outputText

def getAssignmentLinesVariable(varSource, varDest):
    global tRegister
    outputText = ""
    registerSource = getVariableRegister(varSource)
    outputText += f"lw $t{tRegister}, 0({registerSource})" + "\n"

    tRegister += 1

    registerDest = getVariableRegister(varDest)
    outputText = f"sw $t{tRegister - 1}, 0({registerDest})" + "\n"
    return outputText

f = open("program2.c", "r")

lines = f.readlines()

outputText = ""

for line in lines:
    if line.startswith("if "):
        _, expr = line.split("if ")
        expr = expr.replace("(","").replace(")","").replace("{","")
        outputText += expr
    elif line.startswith("}"):
        outputText += "AFTER:" +"\n"
    #int declarations
    if line.startswith("int "):
        _, var = line.split()
        var = var.strip(";")
        outputText += getInstructionLine(var) + "\n"
    #int assignments
    elif "=" in line:
        varName, _, val = line.split()
        val  = val.strip(";")
        if val.isdigit():
            outputText += getAssignmentLinesImmediateValue(val, varName) + "\n"
        else:
            outputText += getAssignmentLinesVariable(val, varName) + "\n"
    else:
        pass

outPutFile = open("output.asm", "w")

outPutFile.write(outputText)

outPutFile.close()

f.close()



