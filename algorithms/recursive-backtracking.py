def read_set_cover_file(filename: str):
    U = set()
    S = {}

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split(":", 1)
            if len(parts) != 2:
                continue

            name = parts[0].strip()
            elements_str = parts[1].strip()

            if elements_str:
                elements = set(int(x.strip()) for x in elements_str.split(","))
            else:
                elements = set()

            if name == "U":
                U = elements
            else:
                S[name] = elements

    return U, S


if __name__ == "__main__":
    import os

    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(script_dir), "data-sets")
    filename = os.path.join(data_dir, "small.txt")

    U, S = read_set_cover_file(filename)

    print(f"Universe U: {sorted(U)}")
    print(f"Number of subsets: {len(S)}")
    for name, elements in S.items():
        print(f"{name}: {sorted(elements)}")
