<<<<<<< HEAD
=======
memoryAddress = 150
tRegister = 1
vars = dict()
label_counter = 0
label_stack = []
open_blocks = []
loop_incmodents = []

def get_instruction_line(var_name):
    global memoryAddress, tRegister
    t_register_name = f"P{tRegister}"
    set_variable_register(var_name, t_register_name)
    instruction = f"chargeBeam {t_register_name}, P0, {memoryAddress}"
    tRegister += 1
    memoryAddress += 5
    return instruction

def set_variable_register(var_name, t_register):
    vars[var_name] = t_register

def get_variable_register(var_name):
    return vars.get(var_name, "ERROR")

def get_unique_label(base="LABEL"):
    global label_counter
    label = f"{base}_{label_counter}"
    label_counter += 1
    return label

def get_assignment_immediate(val, var_name):
    global tRegister
    t_reg = f"P{tRegister}"
    reg_dest = get_variable_register(var_name)
    output = f"chargeBeam {t_reg}, P0, {val}\nspitUp {t_reg}, 0({reg_dest})"
    tRegister += 1
    return output

def get_assignment_variable(src, dest):
    global tRegister
    reg_src = get_variable_register(src)
    reg_dest = get_variable_register(dest)
    t_reg = f"P{tRegister}"
    output = f"ingrain {t_reg}, 0({reg_src})\nspitUp {t_reg}, 0({reg_dest})"
    tRegister += 1
    return output

def handle_closing_brace(lines, i):
    global label_stack, open_blocks, loop_incmodents
    output = ""
    next_line = lines[i + 1].strip() if i + 1 < len(lines) else ""

    if open_blocks:
        block_type = open_blocks[-1]
        if block_type in ("if", "else if") and (next_line.startswith("else") or next_line.startswith("else if")):
            pass
        else:
            block_type = open_blocks.pop()
            if block_type == "for":
                loop_start, loop_end = label_stack.pop()
                incmodent = loop_incmodents.pop()
                var = incmodent.replace("++", "").strip()
                reg = get_variable_register(var)
                output += f"chargeBeam {reg}, {reg}, 1\n"
                output += f"teleport {loop_start}\n"
                output += f"{loop_end}:\n"
            elif label_stack:
                _, end_label = label_stack.pop()
                output += f"{end_label}:\n"
            else:
                output += "// ERROR: unmatched closing brace\n"
    else:
        output += "// ERROR: unmatched closing brace\n"

    return output

def handle_arithmetic_condition(expression, label, operator="=="):
    global tRegister
    output = ""
    left_expr, _, right_val = expression.partition(operator)
    left_expr = left_expr.strip()
    right_val = right_val.strip()

    for op in ['+', '-', '*', '/', '%']:
        if op in left_expr:
            left, right = left_expr.split(op)
            left = left.strip()
            right = right.strip()

            reg_left = get_variable_register(left) if not left.isdigit() else f"P{tRegister}"
            if left.isdigit():
                output += f"chargeBeam {reg_left}, P0, {left}\n"
                tRegister += 1

            reg_right = get_variable_register(right) if not right.isdigit() else f"P{tRegister}"
            if right.isdigit():
                output += f"chargeBeam {reg_right}, P0, {right}\n"
                tRegister += 1

            temp_reg = f"P{tRegister}"
            op_map = {'+': 'fusionFlare', '-': 'crunch', '*': 'powerTrip', '/': 'div', '%': 'metronome'}
            output += f"{op_map[op]} {temp_reg}, {reg_left}, {reg_right}\n"
            tRegister += 1

            if right_val.isdigit():
                reg_comp = f"P{tRegister}"
                output += f"chargeBeam {reg_comp}, P0, {right_val}\n"
                tRegister += 1
            else:
                reg_comp = get_variable_register(right_val)

            branch_instr = "shadowSneak" if operator == "==" else "destinyBond"
            output += f"{branch_instr} {temp_reg}, {reg_comp}, {label}\n"
            break
    return output

def handle_logical_and_condition(expr, fail_label):
    subconditions = [s.strip() for s in expr.split("&&")]
    output = ""
    for sub in subconditions:
        if "!=" in sub:
            output += handle_arithmetic_condition(sub, fail_label, operator="!=")
        elif "==" in sub:
            output += handle_arithmetic_condition(sub, fail_label, operator="==")
        else:
            var = sub
            reg = get_variable_register(var)
            output += f"destinyBond {reg}, P0, {fail_label}\n"
    return output

def handle_for_loop(expr, loop_start_label, loop_end_label):
    global tRegister
    output = ""

    init, condition, incmodent = [e.strip() for e in expr.split(";")]
    loop_incmodents.append(incmodent)

    if init.startswith("int "):
        var, val = init[len("int "):].split("=")
        output += get_instruction_line(var.strip()) + "\n"
        output += get_assignment_immediate(val.strip(), var.strip()) + "\n"
    else:
        var, val = init.split("=")
        output += get_assignment_immediate(val.strip(), var.strip()) + "\n"

    output += f"{loop_start_label}:\n"

    if "<=" in condition:
        var, val = condition.split("<=")
        reg_var = get_variable_register(var.strip())
        reg_val = f"P{tRegister}"
        output += f"chargeBeam {reg_val}, P0, {val.strip()}\n"
        tRegister += 1
        output += f"bgt {reg_var}, {reg_val}, {loop_end_label}\n"
    return output

def process_lines(lines):
    global tRegister, label_stack, open_blocks
    output = ""

    for i, line in enumerate(lines):
        line = line.strip()
        if not line or line.startswith("//"):
            continue

        if line.startswith("int "):
            declaration = line[len("int "):].strip().rstrip(";")
            if "=" in declaration:
                var, val = declaration.split("=")
                output += get_instruction_line(var.strip()) + "\n"
                output += get_assignment_immediate(val.strip(), var.strip()) + "\n"
            else:
                output += get_instruction_line(declaration.strip()) + "\n"

        elif line.startswith("for "):
            expr = line[line.find("(")+1:line.find(")")]
            loop_start = get_unique_label("LOOP_START")
            loop_end = get_unique_label("LOOP_END")
            label_stack.append((loop_start, loop_end))
            open_blocks.append("for")
            output += handle_for_loop(expr, loop_start, loop_end)

        elif line.startswith("if "):
            _, expr = line.split("if")
            expr = expr.replace("(", "").replace(")", "").replace("{", "").strip()
            else_label = get_unique_label("ELSE")
            end_label = get_unique_label("ENDIF")
            label_stack.append((else_label, end_label))
            open_blocks.append("if")
            if "&&" in expr:
                output += handle_logical_and_condition(expr, else_label)
            elif "!=" in expr:
                output += handle_arithmetic_condition(expr, else_label, operator="!=")
            elif any(op in expr for op in ['+', '-', '*', '/', '%']):
                output += handle_arithmetic_condition(expr, else_label)
            else:
                var, op, val = expr.partition("==")
                if not op:
                    var, _, val = expr.partition("!=")
                    output += f"destinyBond {get_variable_register(var.strip())}, {get_variable_register(val.strip())}, {else_label}\n"
                else:
                    output += f"shadowSneak {get_variable_register(var.strip())}, {get_variable_register(val.strip())}, {else_label}\n"

        elif line.startswith("else if"):
            expr = line[len("else if"):].replace("(", "").replace(")", "").replace("{", "").strip()
            if label_stack:
                prev_else, end_label = label_stack[-1]
                output += f"teleport {end_label}\n{prev_else}:\n"
                next_else = get_unique_label("ELSE")
                label_stack[-1] = (next_else, end_label)
                open_blocks.append("else if")
                if "&&" in expr:
                    output += handle_logical_and_condition(expr, next_else)
                elif "!=" in expr:
                    output += handle_arithmetic_condition(expr, next_else, operator="!=")
                elif any(op in expr for op in ['+', '-', '*', '/', '%']):
                    output += handle_arithmetic_condition(expr, next_else)
                else:
                    var, op, val = expr.partition("==")
                    if not op:
                        var, _, val = expr.partition("!=")
                        output += f"destinyBond {get_variable_register(var.strip())}, {get_variable_register(val.strip())}, {next_else}\n"
                    else:
                        output += f"shadowSneak {get_variable_register(var.strip())}, {get_variable_register(val.strip())}, {next_else}\n"
            else:
                output += "// ERROR: 'else if' without matching 'if'\n"

        elif line.startswith("else"):
            if label_stack:
                prev_else, end_label = label_stack.pop()
                output += f"teleport {end_label}\n{prev_else}:\n"
                label_stack.append((None, end_label))
                open_blocks.append("else")
            else:
                output += "// ERROR: 'else' without matching 'if'\n"

        elif line.startswith("}"):
            output += handle_closing_brace(lines, i)

        elif line.startswith("printf"):
            content = line[len("printf("):].rstrip(");").strip()
            if content.startswith("\""):
                msg = content.strip("\"")
                output += f"hypervoice \"{msg}\"\n"
            elif "%d" in content:
                var = content.split(",")[1].strip()
                output += f"hypervoice {var}\n"
            else:
                output += f"// ERROR: Unsupported printf content: {content}\n"

        elif "=" in line and not line.startswith("int "):
            varName, _, val = line.partition("=")
            varName = varName.strip()
            val = val.strip().rstrip(";")
            if any(op in val for op in ['+', '-', '*', '/', '%']):
                output += handle_arithmetic_assignment(val, varName)
            elif val.isdigit():
                output += get_assignment_immediate(val, varName) + "\n"
            else:
                output += get_assignment_variable(val, varName) + "\n"

    return output

def handle_arithmetic_assignment(expr, target):
    global tRegister
    for op in ['+', '-', '*', '/', '%']:
        if op in expr:
            left, right = expr.split(op)
            left = left.strip()
            right = right.strip()

            reg_left = get_variable_register(left) if not left.isdigit() else f"P{tRegister}"
            out = ""
            if left.isdigit():
                out += f"chargeBeam {reg_left}, P0, {left}\n"
                tRegister += 1

            reg_right = get_variable_register(right) if not right.isdigit() else f"P{tRegister}"
            if right.isdigit():
                out += f"chargeBeam {reg_right}, P0, {right}\n"
                tRegister += 1

            result_reg = f"P{tRegister}"
            op_map = {'+': 'fusionFlare', '-': 'crunch', '*': 'powerTrip', '/': 'div', '%': 'metronome'}
            out += f"{op_map[op]} {result_reg}, {reg_left}, {reg_right}\n"
            tRegister += 1

            dest_reg = get_variable_register(target)
            out += f"spitUp {result_reg}, 0({dest_reg})\n"
            return out
if __name__ == "__main__":
    with open("program1.c", "r") as f:
        lines = f.readlines()

    asm_output = process_lines(lines)

    with open("output.asm", "w") as f_out:
        f_out.write(asm_output)
>>>>>>> 69ed584... WIP: work to move to main
