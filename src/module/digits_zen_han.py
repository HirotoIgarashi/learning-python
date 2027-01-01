def han_to_zen():
    zen_digits = "０１２３４５６７８９"
    han_digits = "0123456789"
    table = str.maketrans(zen_digits, han_digits)

    print("住所１２３－４".translate(table))
    # -> "住所123－4"
