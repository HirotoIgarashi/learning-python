from src.module import is_function


def format_thousands_separator(int):
    if is_function.is_int(int):
        return format(int, ",")
    else:
        print("与えられた引数は整数ではありません")
        return False
