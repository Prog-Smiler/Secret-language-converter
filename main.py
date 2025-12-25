ask = input("e/d: ")

if ask == 'e':
    text = input("Enter message: ")
    key = int(input("Enter the key: "))

    for ch in text:
        if ch == " ":
            print(0 + key, end=" ")
        else:
            number = ord(ch.lower()) - 96
            print(number + key, end=" ")
    print("")

if ask == 'd':
    code = input("Enter numbers: ").split()
    key = int(input("Enter the key: "))

    for num in code:
        n = int(num) - key
        if n == 0:
            print(" ", end="")
        else:
            print(chr(n + 96), end="")
    print("")
