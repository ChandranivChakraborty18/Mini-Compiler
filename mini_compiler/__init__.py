from mini_compiler.errors import CompilerError
from mini_compiler.lexer import lexer
from mini_compiler.parser import Parser
from mini_compiler.semantic import semantic_check
from mini_compiler.intermediate import CodeMaker
from mini_compiler.optimizer import optimize
from mini_compiler.codegen import generate_assembly
from mini_compiler.runner import run_code


def compile_all(source_code):
    result = {
        "tokens": None,
        "tree": None,
        "symbol_table": None,
        "tac": None,
        "optimized": None,
        "assembly": None,
        "output": None,
        "error": None,
    }

    try:
        # Phase 1
        result["tokens"] = lexer(source_code)

        # Phase 2
        parser = Parser(result["tokens"])
        result["tree"] = parser.parse_program()

        # Phase 3
        result["symbol_table"] = semantic_check(result["tree"])

        # Phase 4
        maker = CodeMaker()
        result["tac"] = maker.make_program(result["tree"])

        # Phase 5
        result["optimized"] = optimize(result["tac"])

        # Phase 6
        result["assembly"] = generate_assembly(result["optimized"])

        # Run
        result["output"] = run_code(result["optimized"])

    except CompilerError as error:
        result["error"] = error

    return result
