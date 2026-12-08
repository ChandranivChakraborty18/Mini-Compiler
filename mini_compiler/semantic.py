from mini_compiler.errors import CompilerError


def check_expr(node, symbol_table):
    if node["type"] == "num":
        return
    if node["type"] == "var":
        if node["name"] not in symbol_table:
            raise CompilerError(
                "Semantic",
                "Variable '" + node["name"] + "' is used before it is given a value (line "
                + str(node["line"]) + ")",
            )
        return
    if node["type"] == "binop":
        check_expr(node["left"], symbol_table)
        check_expr(node["right"], symbol_table)
        # Catch division by a plain zero, like  x = 5 / 0;
        if node["op"] == "/" and node["right"]["type"] == "num" and node["right"]["value"] == "0":
            raise CompilerError("Semantic", "Division by zero")


def semantic_check(tree):
    symbol_table = {}
    for statement in tree["body"]:
        check_expr(statement["value"], symbol_table)
        if statement["type"] == "assign":
            symbol_table[statement["name"]] = "int"
    return symbol_table
