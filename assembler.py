import sys
import os


op_codes = {
    "sw": "AAAAA",
    "lw": "AAAAB",
    "add": "AAABA",
    "addi": "AAABB",
    "bne": "AABAA",
    "beq": "AABAB",
    "sub": "AABBA",
    "mult": "AABBB",
    "div": "ABAAA",
    "jump": "ABAAB",
    "li": "ABABA",
    "mod": "ABABB",
    "print": "ABBAA",
    "compzero": "ABBAB",
    "compnotzero": "ABBBA",
    "outputstr": "ABBBB",
    "resetreg": "BAAAA",
    "incr": "BAAAB",
    "loop": "BAABA",
    "checkdiv": "BAABB",
    "exit": "BABAA"
}

func_codes = {
    "add": "baaaaa",
    "sub": "baaaba",
    "and:": "baabaa",
    "or:": "baabab",
    "slt": "bababa",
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
shift_logic_amount = "00000"


def interpret_line(mips_file: str):
    with open(mips_file, "r") as input_file, open("program1.bin", "w") as output_file:
        for instruction in input_file:
            bin_code = assemble(instruction)
            if bin_code:
                output_file.write(bin_code + "\n")


def assemble(line):
    line = line.split("#")[0].strip()  # Remove comments and whitespace

    if not line:
        return None  # Skip empty lines

    parts = line.split(" ")
    op_code = parts[0]

    if op_code not in op_codes:
        raise ValueError(f"Unknown opcode: {op_code}")

    try:
        if op_code in func_codes:  # R-type instructions
            rd, rs, rt = (
                parts[1].replace(",", ""),
                parts[2].replace(",", ""),
                parts[3].replace(",", ""),
            )
            return (
                op_codes[op_code]
                + registers[rs]
                + registers[rt]
                + registers[rd]
                + shift_logic_amount
                + func_codes[op_code]
            )
        elif op_code in ["lw", "sw", "beq", "bne"]:  # I-type instructions
            if op_code in ["lw", "sw"]:
                rt = parts[1].replace(",", "")
                offset, rs = parts[2].replace(")", "").split("(")
                offset_bin = bin(int(offset)).replace("0b", "").zfill(16)
                return op_codes[op_code] + registers[rs] + registers[rt] + offset_bin
            else:  # beq or similar
                rs, rt, offset = (
                    parts[1].replace(",", ""),
                    parts[2].replace(",", ""),
                    parts[3].replace(",", ""),
                )
                offset_bin = bin(int(offset)).replace("0b", "").zfill(16)
                return op_codes[op_code] + registers[rs] + registers[rt] + offset_bin
        else:
            raise ValueError(f"Unsupported instruction type: {op_code}")
    except KeyError as e:
        raise ValueError(f"Invalid register or syntax in line: {line}") from e


if __name__ == "__main__":
    # mips_file = sys.argv[1]
    mips_file = "program1.txt"
    interpret_line(mips_file)
