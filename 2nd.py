def encrypt(text, shift):
    result = ""
    k = shift % 26

    for char in text:
        if "A" <= char <= "Z":
            new_code = (ord(char) - ord("A") + k) % 26 + ord("A")
            result += chr(new_code)

        elif "a" <= char <= "z":
            new_code = (ord(char) - ord("a") + k) % 26 + ord("a")
            result += chr(new_code)

        else:
            result += char

    return result


text = "Surya"
shift = 2
print(encrypt(text, shift))
