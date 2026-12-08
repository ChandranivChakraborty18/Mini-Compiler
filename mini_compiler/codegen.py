def generate_assembly(code):
    names = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV"}
    asm = []
    for ins in code:
        if ins["op"] == "=":
            asm.append("LOAD  R1, " + ins["arg1"])
            asm.append("STORE " + ins["result"] + ", R1")
        elif ins["op"] == "print":
            asm.append("LOAD  R1, " + ins["arg1"])
            asm.append("PRINT R1")
        else:
            asm.append("LOAD  R1, " + ins["arg1"])
            asm.append("LOAD  R2, " + ins["arg2"])
            asm.append(names[ins["op"]] + "   R1, R2")
            asm.append("STORE " + ins["result"] + ", R1")
    return asm
