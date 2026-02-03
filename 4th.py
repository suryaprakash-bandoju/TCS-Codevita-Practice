def DECtoNBASE(N, NUM):
    SYMBOLS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    answer  = ""
    while NUM > 0:
        remainder = NUM % N
        digit     = SYMBOLS[remainder]
        answer    = digit + answer
        NUM       = NUM // N
    if answer == "":
        return "0"
    return answer
print(DECtoNBASE(12, 718))