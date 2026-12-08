from mini_compiler.errors import CompilerError
from mini_compiler.lexer import is_digit


def is_number(text):
    if text == "":
        return False
    for ch in text:
        if not is_digit(ch):
            return False
    return True


def calculate(op, a, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise CompilerError("Optimization", "Division by zero found while optimizing")
        return a // b   # we use whole-number division


def is_temp(name):
    # Temps look like t1, t2, t3 ...
    if len(name) < 2:
        return False
    if name[0] != "t":
        return False
    return is_number(name[1:])


def optimize(code):
    known_values = {}   # name -> constant value we already know
    new_code = []

    # Steps a) and b)
    for ins in code:
        new_ins = {"op": ins["op"], "arg1": ins["arg1"], "arg2": ins["arg2"], "result": ins["result"]}

        # Replace names whose value we already know
        if new_ins["arg1"] in known_values:
            new_ins["arg1"] = known_values[new_ins["arg1"]]
        if new_ins["arg2"] in known_values:
            new_ins["arg2"] = known_values[new_ins["arg2"]]

        # Fold: both sides are numbers, so do the maths now
        if new_ins["op"] == "+" or new_ins["op"] == "-" or new_ins["op"] == "*" or new_ins["op"] == "/":
            if is_number(new_ins["arg1"]) and is_number(new_ins["arg2"]):
                answer = calculate(new_ins["op"], int(new_ins["arg1"]), int(new_ins["arg2"]))
                new_ins = {"op": "=", "arg1": str(answer), "arg2": "", "result": new_ins["result"]}

        # Remember constant values
        if new_ins["op"] == "=":
            if is_number(new_ins["arg1"]):
                known_values[new_ins["result"]] = new_ins["arg1"]
            elif new_ins["result"] in known_values:
                del known_values[new_ins["result"]]
        elif new_ins["result"] != "":
            if new_ins["result"] in known_values:
                del known_values[new_ins["result"]]

        new_code.append(new_ins)

    # Step c) Dead code removal for temporaries (t1, t2, ...)
    used_names = {}
    for ins in new_code:
        used_names[ins["arg1"]] = True
        used_names[ins["arg2"]] = True

    final_code = []
    for ins in new_code:
        if is_temp(ins["result"]) and ins["result"] not in used_names:
            continue   # nobody uses this temp, so skip it
        final_code.append(ins)

    return final_code
