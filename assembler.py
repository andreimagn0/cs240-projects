import sys
import os

#R-Type (register): [ opcode (6A/B) | rs (4A/B) | rt (4A/B) | rd (4A/B) | func (6A/B) ]
#I-Type (immediate): [ opcode (6A/B) | rs (4A/B) | rt (4A/B) | immediate (10A/B) ]
#J-Type (jump): [ opcode (6A/B) | address (18A/B) ]
op_codes = {
    "add": "AAABAA",
    "sub": "AAABAA",
    "and": "AAABAA",
    "or":  "AAABAA",
    "slt": "AAABAA",
    "mult": "AAABAA",
    "div": "AAABAA",
    "sw": "AAAAAA",
    "lw": "AAAAAB",
    "addi": "AAABAB",
    "bne": "AABAAB",
    "beq": "AABABA",
    "li": "ABABAA",
    "mod": "ABABAB",         # likely a pseudo-R type but currently treated as I-type
    "print": "ABBAAA",
    "compzero": "ABBABA",
    "compnotzero": "ABBBAA",
    "outputstr": "ABBABB",
    "resetreg": "BAAAAA",
    "incr": "BAAABA",
    "loop": "BAABAA",
    "checkdiv": "BAABAB",
    "jump": "ABAABA",
    "exit": "BABAAB"

}

func_codes = {
    "add": "BAAAAA",
    "sub": "BAAABA",
    "and": "BAABAA",
    "or":  "BAABAB",
    "slt": "BABABA",
    "mult": "BABABB",
    "div":  "BABBAA"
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

shift_logic_amount = "AAAAA"

def interpret_line(mips_file: str):
    with open(mips_file, "r") as input_file, open("program1.bin", "w") as output_file:
        for instruction in input_file:
            bin_code = assemble(instruction)
            if bin_code:
                output_file.write(bin_code + "\n")

def to_ab_binary(value: int, bits: int) -> str:
    """Converts an integer to A/B-format binary string of given length."""
    return bin(value & (2**bits - 1))[2:].zfill(bits).replace('0', 'A').replace('1', 'B')

def assemble(line):
    line = line.split("#")[0].strip()
    if not line:
        return None

    parts = line.replace(",", "").split()
    op_code = parts[0]

    if op_code not in op_codes:
        raise ValueError(f"Unknown opcode: {op_code}")

    try:
        # ✅ R-Type: use shared opcode + func code
        if op_code in func_codes:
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
    
if __name__ == "__main__":
    # mips_file = sys.argv[1]
    interpret_line("program1.txt")
