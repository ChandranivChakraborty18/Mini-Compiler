from mini_compiler.errors import CompilerError
from mini_compiler.optimizer import is_number, calculate


def get_value(text, memory):
    if is_number(text):
        return int(text)
    return memory[text]


def run_code(code):
    memory = {}
    output = []
    for ins in code:
        if ins["op"] == "=":
            memory[ins["result"]] = get_value(ins["arg1"], memory)
        elif ins["op"] == "print":
            output.append(str(get_value(ins["arg1"], memory)))
        else:
            a = get_value(ins["arg1"], memory)
            b = get_value(ins["arg2"], memory)
            if ins["op"] == "/" and b == 0:
                raise CompilerError("Runtime", "Division by zero while running")
            memory[ins["result"]] = calculate(ins["op"], a, b)
    return output
