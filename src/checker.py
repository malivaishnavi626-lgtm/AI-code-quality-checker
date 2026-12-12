
def check_file(filename):

    try:
        with open(filename, "r") as file:
            code = file.read()

        compile(code, filename, "exec")

        print("Code is valid!")
        return True

    except SyntaxError as error:
        print("Syntax Error Found!")
        print("Line Number:", error.lineno)
        print("Error:", error.msg)
        return False

    except FileNotFoundError:
        print("File not found!")
        return False






