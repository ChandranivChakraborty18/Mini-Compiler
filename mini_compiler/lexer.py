from mini_compiler.errors import CompilerError


def is_digit(ch):
    return ch >= "0" and ch <= "9"


def is_letter(ch):
    if ch >= "a" and ch <= "z":
        return True
    if ch >= "A" and ch <= "Z":
        return True
    if ch == "_":
        return True
    return False


def lexer(code):
    tokens = []
    i = 0
    line = 1

    while i < len(code):
        ch = code[i]

        # Skip spaces, tabs and Windows line endings
        if ch == " " or ch == "\t" or ch == "\r":
            i = i + 1
            continue

        # New line: count it (useful for error messages)
        if ch == "\n":
            line = line + 1
            i = i + 1
            continue

        # Numbers like 25
        if is_digit(ch):
            number = ""
            while i < len(code) and is_digit(code[i]):
                number = number + code[i]
                i = i + 1
            tokens.append(["NUMBER", number, line])
            continue

        # Words: variable names or the keyword "print"
        if is_letter(ch):
            word = ""
            while i < len(code) and (is_letter(code[i]) or is_digit(code[i])):
                word = word + code[i]
                i = i + 1
            if word == "print":
                tokens.append(["PRINT", word, line])
            else:
                tokens.append(["ID", word, line])
            continue

        # Single-character symbols
        if ch == "+" or ch == "-" or ch == "*" or ch == "/":
            tokens.append(["OP", ch, line])
            i = i + 1
            continue
        if ch == "=":
            tokens.append(["ASSIGN", ch, line])
            i = i + 1
            continue
        if ch == ";":
            tokens.append(["SEMI", ch, line])
            i = i + 1
            continue
        if ch == "(":
            tokens.append(["LPAREN", ch, line])
            i = i + 1
            continue
        if ch == ")":
            tokens.append(["RPAREN", ch, line])
            i = i + 1
            continue

        # Anything else is not allowed in our language
        raise CompilerError("Lexical", "Unknown character '" + ch + "' on line " + str(line))

    tokens.append(["EOF", "", line])
    return tokens
