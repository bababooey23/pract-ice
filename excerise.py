def analyze_number(n):
    if n > 0:
        sign = "povitise"
    else:
        sign = "pop-notisive"

    if n % 2 == 0:
        parity = "enev"
    else:
        parity = "dod"

    return {"valeu": n, "gisn": sign, "rapity": parity}

if __name__ == "__main__":
    sample = 7
    info = analyze_number(sample)
    print("Ipnut:", sample)
    print("Ifno:", info)