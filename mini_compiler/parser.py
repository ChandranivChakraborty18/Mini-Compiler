from mini_compiler.errors import CompilerError


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def expect(self, token_type):
        token = self.current()
        if token[0] != token_type:
            raise CompilerError(
                "Syntax",
                "Expected " + token_type + " but found '" + token[1] + "' on line " + str(token[2]),
            )
        self.pos = self.pos + 1
        return token

    def parse_program(self):
        statements = []
        while self.current()[0] != "EOF":
            statement = self.parse_statement()
            statements.append(statement)
        return {"type": "program", "body": statements}

    def parse_statement(self):
        token = self.current()

        if token[0] == "PRINT":
            self.pos = self.pos + 1
            value = self.parse_expr()
            self.expect("SEMI")
            return {"type": "print", "value": value, "line": token[2]}

        if token[0] == "ID":
            name = token[1]
            self.pos = self.pos + 1
            self.expect("ASSIGN")
            value = self.parse_expr()
            self.expect("SEMI")
            return {"type": "assign", "name": name, "value": value, "line": token[2]}

        raise CompilerError(
            "Syntax",
            "A statement cannot start with '" + token[1] + "' on line " + str(token[2]),
        )

    def parse_expr(self):
        left = self.parse_term()
        while self.current()[0] == "OP" and (self.current()[1] == "+" or self.current()[1] == "-"):
            op = self.current()[1]
            self.pos = self.pos + 1
            right = self.parse_term()
            left = {"type": "binop", "op": op, "left": left, "right": right}
        return left

    def parse_term(self):
        left = self.parse_factor()
        while self.current()[0] == "OP" and (self.current()[1] == "*" or self.current()[1] == "/"):
            op = self.current()[1]
            self.pos = self.pos + 1
            right = self.parse_factor()
            left = {"type": "binop", "op": op, "left": left, "right": right}
        return left

    def parse_factor(self):
        token = self.current()

        if token[0] == "NUMBER":
            self.pos = self.pos + 1
            return {"type": "num", "value": token[1]}

        if token[0] == "ID":
            self.pos = self.pos + 1
            return {"type": "var", "name": token[1], "line": token[2]}

        if token[0] == "LPAREN":
            self.pos = self.pos + 1
            inside = self.parse_expr()
            self.expect("RPAREN")
            return inside

        raise CompilerError(
            "Syntax",
            "Expected a number, variable or '(' but found '" + token[1] + "' on line " + str(token[2]),
        )


# ------------------------------------------------------------
# Helper 1: give a short label for a tree node
# ------------------------------------------------------------
def node_label(node):
    if node["type"] == "program":
        return "Program"
    if node["type"] == "assign":
        return "Assign " + node["name"]
    if node["type"] == "print":
        return "Print"
    if node["type"] == "binop":
        return "Operator " + node["op"]
    if node["type"] == "num":
        return "Number " + node["value"]
    if node["type"] == "var":
        return "Variable " + node["name"]
    return "?"


def node_children(node):
    children = []
    if node["type"] == "program":
        for statement in node["body"]:
            children.append(statement)
    elif node["type"] == "assign" or node["type"] == "print":
        children.append(node["value"])
    elif node["type"] == "binop":
        children.append(node["left"])
        children.append(node["right"])
    return children


# ------------------------------------------------------------
# Helper 2: tree as text lines (for the terminal)
# ------------------------------------------------------------
def tree_to_text(node, indent, lines):
    space = ""
    for k in range(indent):
        space = space + "    "
    lines.append(space + node_label(node))
    for child in node_children(node):
        tree_to_text(child, indent + 1, lines)
    return lines


# ------------------------------------------------------------
# Helper 3: tree as Graphviz "DOT" text (for the picture)
# Every node gets an id: n1, n2, n3 ...
# Every arrow is written as:  n1 -> n2
# ------------------------------------------------------------
class DotMaker:
    def __init__(self):
        self.count = 0
        self.lines = []

    def add(self, node):
        self.count = self.count + 1
        my_id = "n" + str(self.count)

        # Colour the boxes by node type
        color = "#dbeafe"
        if node["type"] == "binop":
            color = "#fde68a"
        elif node["type"] == "num" or node["type"] == "var":
            color = "#bbf7d0"
        elif node["type"] == "program":
            color = "#e9d5ff"

        self.lines.append(
            "  " + my_id + ' [label="' + node_label(node) + '", style=filled, fillcolor="' + color + '"];'
        )

        for child in node_children(node):
            child_id = self.add(child)
            self.lines.append("  " + my_id + " -> " + child_id + ";")

        return my_id


def tree_to_dot(tree):
    maker = DotMaker()
    maker.add(tree)
    text = "digraph ParseTree {\n"
    text = text + '  node [shape=box, fontname="Helvetica"];\n'
    for line in maker.lines:
        text = text + line + "\n"
    text = text + "}"
    return text
