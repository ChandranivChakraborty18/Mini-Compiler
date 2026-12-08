import os
import streamlit as st

from mini_compiler import compile_all
from mini_compiler.parser import tree_to_dot
from mini_compiler.intermediate import tac_to_lines
from mini_compiler.ai_explainer import explain_error


# ------------------------------------------------------------
# Read the Groq API key (from environment OR Streamlit secrets)
# ------------------------------------------------------------
def get_api_key():
    key = os.environ.get("GROQ_API_KEY")
    if key is not None and key != "":
        return key
    try:
        return st.secrets["GROQ_API_KEY"]
    except Exception:
        return None


def join_lines(lines):
    text = ""
    for line in lines:
        text = text + line + "\n"
    return text


# ------------------------------------------------------------
# Page header
# ------------------------------------------------------------
st.set_page_config(page_title="Mini Compiler Visualizer", page_icon="⚙️", layout="wide")
st.title("⚙️ Mini Compiler Visualizer")
st.write("Watch your code go through all **6 phases of a compiler**, step by step.")

with st.expander("📖 Rules of our tiny language"):
    st.markdown(
        "- Give a value: `x = 5 + 3 * 2;`\n"
        "- Print a value: `print x;`\n"
        "- Only whole numbers, variables, `+ - * /` and brackets `( )`\n"
        "- Every line ends with `;`"
    )

example_code = "x = 5 + 3 * 2;\ny = (x - 4) / 2;\nprint y;\nprint x * y;"
source_code = st.text_area("✍️ Write your code here:", value=example_code, height=160)

# ------------------------------------------------------------
# When the button is clicked, run all phases and show them
# ------------------------------------------------------------
if st.button("▶️ Compile", type="primary"):
    result = compile_all(source_code)

    # ---------- Phase 1: Tokens ----------
    if result["tokens"] is not None:
        st.header("1️⃣ Lexical Analysis — Tokens")
        rows = []
        for token in result["tokens"]:
            if token[0] != "EOF":
                rows.append({"Type": token[0], "Value": token[1], "Line": token[2]})
        st.dataframe(rows, width="stretch")

    # ---------- Phase 2: Parse tree ----------
    if result["tree"] is not None:
        st.header("2️⃣ Syntax Analysis — Parse Tree")
        st.graphviz_chart(tree_to_dot(result["tree"]))

    # ---------- Phase 3: Semantic check ----------
    if result["symbol_table"] is not None:
        st.header("3️⃣ Semantic Analysis — Symbol Table")
        st.success("✔ All variables are given a value before they are used.")
        rows = []
        for name in result["symbol_table"]:
            rows.append({"Variable": name, "Type": result["symbol_table"][name]})
        st.table(rows)

    # ---------- Phase 4 + 5: TAC and optimized TAC ----------
    if result["tac"] is not None:
        st.header("4️⃣ Intermediate Code & 5️⃣ Optimization")
        left_col, right_col = st.columns(2)
        with left_col:
            st.subheader("Three-Address Code")
            st.code(join_lines(tac_to_lines(result["tac"])), language="text")
        with right_col:
            st.subheader("After Optimization")
            if result["optimized"] is not None:
                st.code(join_lines(tac_to_lines(result["optimized"])), language="text")
                before = len(result["tac"])
                after = len(result["optimized"])
                st.info("Reduced from " + str(before) + " lines to " + str(after) + " lines.")

    # ---------- Phase 6: Assembly ----------
    if result["assembly"] is not None:
        st.header("6️⃣ Code Generation — Assembly")
        st.code(join_lines(result["assembly"]), language="text")

    # ---------- Output ----------
    if result["output"] is not None:
        st.header("🖥️ Program Output")
        st.code(join_lines(result["output"]), language="text")

    # ---------- Error + AI explanation ----------
    if result["error"] is not None:
        st.header("❌ Error Found")
        st.error(str(result["error"]))
        st.subheader("🤖 AI Explanation")
        with st.spinner("Asking the AI to explain..."):
            answer = explain_error(source_code, result["error"], get_api_key())
        st.markdown(answer)
