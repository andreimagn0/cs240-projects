import sys
import json

# R-type (all share the same opcode)
r_type_opcode = "AAABAA"

# func codes (A/B format as keys)
func_codes = {
    "fusionFlare": "BAAAAA",  # add
    "crunch": "BAAABA",       # sub
    "allySwitch": "BBAAAA",   # swap
    "transform": "BBAAAB",    # duplicate
    "powerTrip": "BABABB",    # mult
    "evolve": "BABBAB",       # max
    "devolve": "BABBBB"       # min
}

# I/J-type opcodes
i_j_op_codes = {
    "spitUp": "AAAAAA",
    "ingrain": "AAAAAB",
    "chargeBeam": "AAABAB",
    "shadowSneak": "AABAAB",
    "destinyBond": "AABABA",
    "wish": "ABABAA",
    "metronome": "ABABAB",
    "hypervoice": "ABBAAA",
    "reveal": "ABBABA",
    "storedPower": "ABBBAA",
    "allySwitch": "ABBABB",
    "evolve": "BAAAAA",
    "devolve": "BAAABA",
    "grow": "BAABAA",
    "transform": "BAABAB",
    "healBell": "ABAABA",
    "teleport": "BABAAB",
}

# register map
registers = {
    "AAAA": "P0",  "AAAB": "P1",  "AABA": "P2",  "AABB": "P3",
    "ABAA": "P4",  "ABAB": "P5",  "ABBA": "P6",  "ABBB": "P7",
    "BAAA": "P8",  "BAAB": "P9",  "BABA": "P10", "BABB": "P11",
    "BBAA": "P12", "BBAB": "P13", "BBBA": "P14", "BBBB": "P15"
}

# reverse maps
rev_func_codes = {v: k for k, v in func_codes.items()}
rev_i_j_opcodes = {v: k for k, v in i_j_op_codes.items()}

def ab_to_int(ab_str):
    """Convert A/B string to integer."""
    binary = ab_str.replace("A", "0").replace("B", "1")
    return int(binary, 2)

def handle_lines(bin_file: str):
    with open(bin_file, "r") as input_file:
        lines = [line.strip().replace(" ", "") for line in input_file if line.strip()]

    # Load original label names from labels.txt
    try:
        with open("labels.txt", "r") as label_file:
            original_label_map = {int(v): k for k, v in json.load(label_file).items()}
    except FileNotFoundError:
        original_label_map = {}

    # Step 1: Identify jump/branch targets
    label_addrs = set()
    pc = 0
    for line in lines:
        opcode = line[:6]
        if opcode in ["AABAAB", "AABABA", "ABABAB"]:  # bne, beq, mod
            imm = ab_to_int(line[14:24])
            target = pc + 1 + imm
            label_addrs.add(target)
        elif opcode == "BABAAB":  # jump
            target = ab_to_int(line[6:24])
            label_addrs.add(target)
        pc += 1

    # Step 2: Build label map
    label_map = {
        addr: original_label_map.get(addr, f"label_{addr}")
        for addr in label_addrs
    }

    # Step 3: Disassemble
    mips_instructions = []
    pc = 0
    for line in lines:
        if pc in label_map:
            mips_instructions.append(f"{label_map[pc]}:")
        mips_instructions.extend(bin_to_mips(line, pc, label_map))
        pc += 1

    with open("BACK_TO_MIPS.txt", "w") as output_file:
        for instruction in mips_instructions:
            print(instruction)
            output_file.write(instruction + "\n")

    if not mips_instructions:
        print("No instructions were disassembled. Check input file.")

def bin_to_mips(line, pc, label_map):
    mips = []
<<<<<<< HEAD
    for i in range(0, len(line), 24):
        bit_string = line[i:i+24]
        if len(bit_string) != 24:
            continue

        opcode = bit_string[0:6]

        # R-Type
        if opcode == r_type_opcode:
            rs = bit_string[6:10]
            rt = bit_string[10:14]
            rd = bit_string[14:18]
            func_code = bit_string[18:24]
            instr = func_codes.get(func_code, "UNKNOWN_FUNC")
            mips.append(f"{instr} {registers[rd]}, {registers[rs]}, {registers[rt]}")

        # J-Type
        elif opcode in ["ABAABA", "BABAAB"]:
            address = bit_string[6:24]
            mips.append(f"{op_codes[opcode]} {ab_to_int(address)}")  # Show decimal address

        # I-Type
        elif opcode in op_codes:
            instr = op_codes[opcode]
            rs = bit_string[6:10]
            rt = bit_string[10:14]
            imm = bit_string[14:24]
            imm_val = ab_to_int(imm)

            # Single-register instructions
            if instr in ["print", "resetreg", "incr", "compzero", "compnotzero", "outputstr", "loop", "checkdiv"]:
                mips.append(f"{instr} {registers[rt]}")

            # Memory format
            elif instr in ["lw", "sw"]:
                mips.append(f"{instr} {registers[rt]}, {imm_val}({registers[rs]})")

            # Standard I-type
            else:
                mips.append(f"{instr} {registers[rt]}, {registers[rs]}, {imm_val}")
        else:
            mips.append(f"UNKNOWN_OPCODE {opcode}")
=======

    if line.startswith("ABBAAA\""):  # string literal for hypervoice
        mips.append(f'hypervoice {line[6:]}')
        return mips

    if len(line) < 24:
        mips.append(f"INVALID_LINE_TOO_SHORT: {line}")
        return mips

    opcode = line[0:6]
    rs = line[6:10]
    rt = line[10:14]
    rd = line[14:18]
    func_code = line[18:24]
    imm = line[14:24]

    # R-type instruction
    if opcode == r_type_opcode:
        instr = rev_func_codes.get(func_code, "UNKNOWN_FUNC")
        rs_reg = registers.get(rs, f"UNK({rs})")
        rt_reg = registers.get(rt, f"UNK({rt})")
        rd_reg = registers.get(rd, f"UNK({rd})")
        mips.append(f"{instr} {rd_reg}, {rs_reg}, {rt_reg}")
        return mips

    # J-type (jump)
    if opcode == "BABAAB":
        address = ab_to_int(line[6:24])
        label = label_map.get(address, str(address))
        mips.append(f"teleport {label}")
        return mips

    # I-type instruction
    instr = rev_i_j_opcodes.get(opcode, "UNKNOWN")
    rs_reg = registers.get(rs, f"UNK({rs})")
    rt_reg = registers.get(rt, f"UNK({rt})")
    imm_val = ab_to_int(imm)

    if instr == "wish":
        mips.append(f"{instr} {rt_reg}, {imm_val}")
    elif instr in ["hypervoice", "reveal", "storedPower", "allySwitch", "healBell", "grow", "transform", "devolve", "evolve"]:
        mips.append(f"{instr} {rt_reg}")
    elif instr in ["ingrain", "spitUp"]:
        mips.append(f"{instr} {rt_reg}, 0({rs_reg})")
    elif instr in ["shadowSneak", "destinyBond"]:
        target_pc = pc + 1 + imm_val
        label = label_map.get(target_pc, str(imm_val))
        mips.append(f"{instr} {rs_reg}, {rt_reg}, {label}")
    else:
        mips.append(f"{instr} {rt_reg}, {rs_reg}, {imm_val}")
>>>>>>> 69ed584... WIP: work to move to main

    return mips

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python disassembler.py program1.bin")
    else:
        handle_lines(sys.argv[1])
