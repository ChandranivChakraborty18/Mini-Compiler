# ⚙️ Mini Compiler Visualizer

A small compiler written in **beginner-friendly Python** that shows all **6 phases of a compiler**
in the browser, and uses an **LLM (Groq API)** to explain errors in simple words.

## Features
- **Lexical Analysis**: code → tokens (table)
- **Syntax Analysis**: tokens → **visual parse tree** (Graphviz)
- **Semantic Analysis**: symbol table + "used before assigned" check
- **Intermediate Code**: three-address code
- **Optimization**: constant folding, constant propagation, dead-code removal
- **Code Generation**: simple assembly-like code
- **Run** the program and see the output
- **AI Error Explainer**: if your code has an error, an LLM explains it and suggests a fix

## Example program
```
x = 5 + 3 * 2;
y = (x - 4) / 2;
print y;
print x * y;
```

## Folder structure
```
mini-compiler/
├── app.py                  # Streamlit web app (the visualizer)
├── main.py                 # Terminal version
├── requirements.txt
├── mini_compiler/
│   ├── __init__.py         # compile_all(): runs every phase
│   ├── errors.py           # CompilerError
│   ├── lexer.py            # Phase 1
│   ├── parser.py           # Phase 2 (+ tree picture)
│   ├── semantic.py         # Phase 3
│   ├── intermediate.py     # Phase 4
│   ├── optimizer.py        # Phase 5
│   ├── codegen.py          # Phase 6
│   ├── runner.py           # Runs the program
│   └── ai_explainer.py     # Groq LLM error explainer
└── .streamlit/
    └── secrets.toml.example
```

## Run it on your computer
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Mac / Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```


## Tech used
Python, Streamlit, Graphviz, Groq API (LLM)
