import sys

# R-type (all share the same opcode)
r_type_opcode = "AAABAA"

# func codes (A/B format as keys)
func_codes = {
    "BAAAAA": "add",
    "BAAABA": "sub",
    "BAABAA": "and",
    "BAABAB": "or",
    "BABABA": "slt",
    "BABABB": "mult",
    "BABBAA": "div"
}

# opcode map (A/B format as keys)
op_codes = {
    "AAAAAA": "sw",
    "AAAAAB": "lw",
    "AAABAB": "addi",
    "AABAAB": "bne",
    "AABABA": "beq",
    "ABABAA": "li",
    "ABABAB": "mod",
    "ABBAAA": "print",
    "ABBABA": "compzero",
    "ABBBAA": "compnotzero",
    "ABBABB": "outputstr",
    "BAAAAA": "resetreg",
    "BAAABA": "incr",
    "BAABAA": "loop",
    "BAABAB": "checkdiv",
    "ABAABA": "jump",
    "BABAAB": "exit"
}

# register map (A/B format as keys)
registers = {
    "AAAA": "P0",
    "AAAB": "P1",
    "AABA": "P2",
    "AABB": "P3",
    "ABAA": "P4",
    "ABAB": "P5",
    "ABBA": "P6",
    "ABBB": "P7",
    "BAAA": "P8",
    "BAAB": "P9",
    "BABA": "P10",
    "BABB": "P11",
    "BBAA": "P12",
    "BBAB": "P13",
    "BBBA": "P14",
    "BBBB": "P15"
}

def ab_to_int(ab_str):
    """Convert A/B string to integer."""
    binary = ab_str.replace("A", "0").replace("B", "1")
    return int(binary, 2)

def handle_lines(bin_file: str):
    with open(bin_file, "r") as input_file:
        lines = input_file.readlines()

    mips_instructions = []
    for line in lines:
        line = line.strip()
        mips_instructions.extend(bin_to_mips(line))

    with open("BACK_TO_MIPS.txt", "w") as output_file:
        for instruction in mips_instructions:
            output_file.write(instruction + "\n")

def bin_to_mips(line):
    mips = []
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

    return mips

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python disassembler.py program1.bin")
    else:
        handle_lines(sys.argv[1])
