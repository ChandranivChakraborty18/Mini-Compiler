class CodeMaker:
    def __init__(self):
        self.code = []
        self.temp_count = 0

    def new_temp(self):
        self.temp_count = self.temp_count + 1
        return "t" + str(self.temp_count)

    def make_expr(self, node):
        # Returns the name or number that holds the answer
        if node["type"] == "num":
            return node["value"]
        if node["type"] == "var":
            return node["name"]
        if node["type"] == "binop":
            left = self.make_expr(node["left"])
            right = self.make_expr(node["right"])
            temp = self.new_temp()
            self.code.append({"op": node["op"], "arg1": left, "arg2": right, "result": temp})
            return temp

    def make_program(self, tree):
        for statement in tree["body"]:
            answer = self.make_expr(statement["value"])
            if statement["type"] == "assign":
                self.code.append({"op": "=", "arg1": answer, "arg2": "", "result": statement["name"]})
            else:
                self.code.append({"op": "print", "arg1": answer, "arg2": "", "result": ""})
        return self.code


def tac_to_lines(code):
    lines = []
    line_no = 1
    for ins in code:
        if ins["op"] == "=":
            text = ins["result"] + " = " + ins["arg1"]
        elif ins["op"] == "print":
            text = "print " + ins["arg1"]
        else:
            text = ins["result"] + " = " + ins["arg1"] + " " + ins["op"] + " " + ins["arg2"]
        lines.append(str(line_no) + ".  " + text)
        line_no = line_no + 1
    return lines
