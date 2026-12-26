def addBinary(a: str, b:str) -> str:
    result = []
    i, j, temp = len(a) -1, len(b)-1, 0
    while i >= 0 or j >= 0 or temp:
        if i >= 0:
            temp += int(a[i])
            i -= 1
        if j >= 0:
            temp += int(b[j])
            j -= 1

        result.append(str(temp % 2))
        temp //= 2

    return "".join(reversed(result))

print(addBinary("1002","3"))
