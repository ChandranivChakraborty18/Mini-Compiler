import os

from mini_compiler import compile_all
from mini_compiler.parser import tree_to_text
from mini_compiler.intermediate import tac_to_lines
from mini_compiler.ai_explainer import explain_error


def show(source_code):
    print("===== SOURCE CODE =====")
    print(source_code)

    result = compile_all(source_code)

    if result["tokens"] is not None:
        print("\n===== PHASE 1: TOKENS =====")
        for token in result["tokens"]:
            print("  " + token[0] + "  " + token[1])

    if result["tree"] is not None:
        print("\n===== PHASE 2: PARSE TREE =====")
        for line in tree_to_text(result["tree"], 1, []):
            print(line)

    if result["symbol_table"] is not None:
        print("\n===== PHASE 3: SYMBOL TABLE =====")
        print("  ", result["symbol_table"])

    if result["tac"] is not None:
        print("\n===== PHASE 4: THREE-ADDRESS CODE =====")
        for line in tac_to_lines(result["tac"]):
            print("  " + line)

    if result["optimized"] is not None:
        print("\n===== PHASE 5: OPTIMIZED CODE =====")
        for line in tac_to_lines(result["optimized"]):
            print("  " + line)

    if result["assembly"] is not None:
        print("\n===== PHASE 6: ASSEMBLY =====")
        for line in result["assembly"]:
            print("  " + line)

    if result["output"] is not None:
        print("\n===== OUTPUT =====")
        for line in result["output"]:
            print("  " + line)

    if result["error"] is not None:
        print("\n  ERROR ->", result["error"])
        print("\n===== AI EXPLANATION =====")
        print(explain_error(source_code, result["error"], os.environ.get("GROQ_API_KEY")))


if __name__ == "__main__":
    show("x = 5 + 3 * 2;\ny = (x - 4) / 2;\nprint y;\nprint x * y;")
    print("\n\n")
    show("a = 10;\nb = a + z;\nprint b;")
