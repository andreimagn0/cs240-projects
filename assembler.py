import sys
import os
import json

#R-Type (register): [ opcode (6A/B) | rs (4A/B) | rt (4A/B) | rd (4A/B) | func (6A/B) ]
#I-Type (immediate): [ opcode (6A/B) | rs (4A/B) | rt (4A/B) | immediate (10A/B) ]
#J-Type (jump): [ opcode (6A/B) | address (18A/B) ]
op_codes = {
    "fusionFlare": "AAABAA", # add
    "crunch": "AAABAA", # sub
    "and": "AAABAA", # ??
    "or":  "AAABAA", # ??
    "slt": "AAABAA", # ??
    "powerTrip": "AAABAA", # mult
    "div": "AAABAA", # ??
    "spitUp": "AAAAAA", # sw
    "ingrain": "AAAAAB", # lw
    "chargeBeam": "AAABAB", # addi
    "shadowSneak": "AABAAB", # bne
    "destinyBond": "AABABA", # beq
    "wish": "ABABAA", # li
    "metronome": "ABABAB",    # mod     # likely a pseudo-R type but currently treated as I-type
    "hypervoice": "ABBAAA", # print_str
    "reveal": "ABBABA", # print_int
    "storedPower": "ABBBAA", # power
    "allySwitch": "ABBABB", # swap
    "evolve": "BAAAAA", # max
    "devolve": "BAAABA", # min
    "grow": "BAABAA", # increment
    "transform": "BAABAB", # duplicate
    "healBell": "ABAABA", # resetReg
    "teleport": "BABAAB", # jump


}


func_codes = {
    "fusionFlare": "BAAAAA", # add
    "crunch": "BAAABA", # sub
    "allySwitch": "BBAAAA", # swap
    "transform":  "BBAAAB", # duplicate
    "powerTrip": "BABABB", # mult
    "evolve":  "BABBAB", # max
    "devolve": "BABBBB", #min
    "metronome": "BBABAB" # mod

}


registers = {
    "P0": "AAAA",
    "P1": "AAAB",
    "P2": "AABA",
    "P3": "AABB",
    "P4": "ABAA",
    "P5": "ABAB",
    "P6": "ABBA",
    "P7": "ABBB",
    "P8": "BAAA",
    "P9": "BAAB",
    "P10": "BABA",
    "P11": "BABB",
    "P12": "BBAA",
    "P13": "BBAB",
    "P14": "BBBA",
    "P15": "BBBB"
}


<<<<<<< HEAD
def interpret_line(mips_file: str):
    with open(mips_file, "r") as input_file, open("program1.bin", "w") as output_file:
        for instruction in input_file:
            bin_code = assemble(instruction)
=======
shift_logic_amount = "AAAAA"

def interpret_line(mips_file: str):
    with open(mips_file, "r") as input_file:
        lines = input_file.readlines()

    labels = {}
    address = 0

    # First pass: collect labels
    for line in lines:
        clean = line.strip().split("#")[0]
        if not clean:
            continue
        if ":" in clean:
            label = clean.replace(":", "").strip()
            labels[label] = address
        else:
            address += 1

    # ✅ Save labels to a file for use in the disassembler
    with open("labels.txt", "w") as label_file:
        json.dump(labels, label_file, indent=2)

    # Second pass: generate machine code
    with open("program1.bin", "w") as output_file:
        pc = 0
        for line in lines:
            clean = line.strip().split("#")[0]
            if not clean or ":" in clean:
                continue
            bin_code = assemble(clean, pc, labels)
>>>>>>> 69ed584... WIP: work to move to main
            if bin_code:
                output_file.write(bin_code + "\n")


    labels = {}
    address = 0


    # First pass: collect labels
    for line in lines:
        clean = line.strip().split("#")[0]
        if not clean:
            continue
        if ":" in clean:
            label = clean.replace(":", "").strip()
            labels[label] = address
        else:
            address += 1


    # Second pass: generate machine code
    with open("program1.bin", "w") as output_file:
        pc = 0
        for line in lines:
            clean = line.strip().split("#")[0]
            if not clean or ":" in clean:
                continue
            bin_code = assemble(clean, pc, labels)
            if bin_code:
                output_file.write(bin_code + "\n")
                pc += 1
               
def to_ab_binary(value: int, bits: int) -> str:
    """Converts an integer to A/B-format binary string of given length."""
    return bin(value & (2**bits - 1))[2:].zfill(bits).replace('0', 'A').replace('1', 'B')

<<<<<<< HEAD
def assemble(line):
=======

def assemble(line, pc=0, labels={}):
>>>>>>> 69ed584... WIP: work to move to main
    line = line.split("#")[0].strip()
    if not line:
        return None


    parts = line.replace(",", "").split()
    op_code = parts[0]
<<<<<<< HEAD
=======
   
    if op_code == "j":
        op_code = "jump"  # normalize alias
>>>>>>> 69ed584... WIP: work to move to main


    if op_code not in op_codes:
        raise ValueError(f"Unknown opcode: {op_code}")


    try:
        # ✅ R-Type: use shared opcode + func code
        if op_code in func_codes:
<<<<<<< HEAD
            rd, rs, rt = parts[1], parts[2], parts[3]
            return (
                op_codes[op_code] +
                registers[rs] +
                registers[rt] +
                registers[rd] +
                func_codes[op_code]
            )

        # ✅ I-Type memory/offset: lw, sw, li, mod
        elif op_code in ["lw", "sw", "li", "mod"]:
            rt = parts[1]
            offset, rs = parts[2].replace(")", "").split("(")
            return (
                op_codes[op_code] +
                registers[rs] +
                registers[rt] +
                to_ab_binary(int(offset), 10)
            )

        # ✅ I-Type: 3 operands (e.g., addi, beq, bne)
        elif op_code in ["addi", "beq", "bne"]:
            rt, rs, imm = parts[1], parts[2], parts[3]
            return (
                op_codes[op_code] +
                registers[rs] +
                registers[rt] +
                to_ab_binary(int(imm), 10)
            )

        # ✅ I-Type: 1-register instructions (e.g., print P3)
        elif op_code in ["print", "compzero", "compnotzero", "outputstr", "resetreg", "incr", "loop", "checkdiv"]:
            rt = parts[1]
            return (
                op_codes[op_code] +
                "AAAA" +  # placeholder for rs
                registers[rt] +
                "A" * 10  # unused immediate field
            )

        else:
            raise ValueError(f"Unsupported instruction type: {op_code}")
    except KeyError as e:
        raise ValueError(f"Invalid register or syntax in line: {line}") from e
    
=======
            if op_code in ["powerTrip"] and len(parts) == 3:
                rs, rt = parts[1], parts[2]
                rd = "P0"
            elif len(parts) == 4:
                rd, rs, rt = parts[1], parts[2], parts[3]
            elif len(parts) == 3:
                rs, rt = parts[1], parts[2]
                rd = "P0"
            else:
                raise ValueError(f"Instruction '{op_code}' requires 3 operands: rd, rs, rt")
            return f"{op_codes[op_code]}{registers[rs]}{registers[rt]}{registers[rd]}{func_codes[op_code]}"
        elif op_code in ["ingrain", "spitUp"]:
            if len(parts) < 2:
                raise ValueError(f"Instruction '{op_code}' requires 1 operands: rd, rs, rt")
            rt = parts[1]
            offset, rs = parts[2].replace(")", "").split("(")
            return f"{op_codes[op_code]}{registers[rs]}{registers[rt]}{to_ab_binary(int(offset), 10)}"


        elif op_code in ["destinyBond", "shadowSneak"]:
            if len(parts) < 4:
                raise ValueError(f"Instruction '{op_code}' requires 3 operands: rd, rs, rt")
            rs, rt, label = parts[1], parts[2], parts[3]
            if label in labels:
                imm_val = labels[label] - (pc + 1)  # label offset
            else:
                raise ValueError(f"Label '{label}' not found.")
            return f"{op_codes[op_code]}{registers[rs]}{registers[rt]}{to_ab_binary(imm_val, 10)}"


        elif op_code == "chargeBeam":
            if len(parts) < 4:
                raise ValueError(f"Instruction '{op_code}' requires 3 operands: rd, rs, rt")
            rt, rs, imm = parts[1], parts[2], parts[3]
            imm_val = int(imm)
            return f"{op_codes[op_code]}{registers[rs]}{registers[rt]}{to_ab_binary(imm_val, 10)}"




        elif op_code == "wish":
            if len(parts) < 3:
                raise ValueError(f"Instruction '{op_code}' requires 2 operands: rd, rs, rt")
            rt, imm = parts[1], parts[2]
            return f"{op_codes[op_code]}AAAA{registers[rt]}{to_ab_binary(int(imm), 10)}"


        elif op_code == "teleport":
            if len(parts) < 2:
                raise ValueError(f"Instruction '{op_code}' requires 1 operands: rd, rs, rt")
            label = parts[1]
            address = labels[label]
            return f"{op_codes[op_code]}{to_ab_binary(address, 18)}"
        
        elif op_code == "hypervoice":
            if len(parts) < 2:
                raise ValueError(f"Instruction '{op_code}' requires a string literal.")
            msg = line.split(" ", 1)[1].strip()
            return f"{op_codes[op_code]}{msg}"


        elif op_code in ["reveal", "storedPower", "allySwitch", "healBell", "grow", "transform", "devolve", "evolve"]:
            if len(parts) < 2:
                raise ValueError(f"Instruction '{op_code}' requires 1 operands: rd, rs, rt")
            rt = parts[1]
            return f"{op_codes[op_code]}AAAA{registers[rt]}{'A'*10}"
            if len(parts) < 4:
                raise ValueError(f"Instruction '{op_code}' requires 3 operands: rt, rs, label")
            rt, rs, label = parts[1], parts[2], parts[3]  # ← moved up
            if label in labels:
                imm_val = labels[label] - (pc + 1)
            else:
                raise ValueError(f"Label '{label} not found.")
            return f"{op_codes[op_code]}{registers[rt]}{registers[rs]}{to_ab_binary(imm_val, 10)}"
        else:
            raise ValueError(f"Unsupported instruction type: {op_code}")


    except KeyError as e:
        raise ValueError(f"Invalid register or label/syntax in line: {line}") from e




>>>>>>> 69ed584... WIP: work to move to main
if __name__ == "__main__":
    # mips_file = sys.argv[1]
    interpret_line("program1.txt")



