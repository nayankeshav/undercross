bits = 9
for num in range(1 << bits):
    s = f"{num:0{bits}b}"

    if (
        s.endswith("111")
        or s.startswith("111")
        or s[3:6] == "111"

        or (s[0] == '1' and s[4] == '1' and s[8] == '1')
        or (s[2] == '1' and s[4] == '1' and s[6] == '1')

        or (s[0] == '1' and s[3] == '1' and s[6] == '1')
        or (s[1] == '1' and s[4] == '1' and s[7] == '1')
        or (s[2] == '1' and s[5] == '1' and s[8] == '1')
    ):
        x = '1'
    else:
        x = '0'

    print(" ".join(f"{s}|{x}"))