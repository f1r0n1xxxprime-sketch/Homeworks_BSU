Mass_file = r"C:\Users\User\Downloads\rosalind_prtm.txt"

with open(Mass_file, "r", encoding="utf-8") as file:
    MassAA = list(map(float, file))

MassDict = {"A": 71.03711, "C": 103.00919, "D": 115.02694, "E": 129.04259, "F": 147.06841, "G": 57.02146, "H": 137.05891, "I": 113.08406, "K": 128.09496,
            "L": 113.08406, "M": 131.04049, "N": 114.04293, "P": 97.05276, "Q": 128.05858, "R": 156.10111, "S": 87.03203, "T": 101.04768, "V": 99.06841,
            "W": 186.07931, "Y": 163.06333}

d = 0.01
protein = []

for i in range(len(MassAA) - 1):
    diff = MassAA[i + 1] - MassAA[i]
    min_err = min(abs(m - diff) for m in MassDict.values())

    if min_err > d:
        print("Соответствие не найдено")
        break

    matched = [aa for aa, m in MassDict.items() if abs(abs(m - diff) - min_err) < 1e-6]

    if len(matched) > 1:
        protein.append(f"[{'/'.join(matched)}]")
    else:
        protein.append(matched[0])
else:
    print("".join(protein))