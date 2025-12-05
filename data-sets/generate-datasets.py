import random
import os


def generate_and_export_set_cover_data(dataset_id: str):
    """
    Generates a Set Cover problem instance and exports it to a text file.

    N: number of elements in universe U
    M: number of subsets, although a patch subset may be applied to add one more

    The format is:
    U: element1, element2, ..., elementN
    S1: element_a, element_b, ...
    S2: element_c, element_d, ...
    ...

    Args:
        dataset_id: 'small', 'medium', or 'large'.
    """

    params = {
        "small": {
            "N_RANGE": (16, 32),
            "M_RANGE": (8, 16),
            "MIN_SIZE": 2,
            "MAX_SIZE": 16,
        },
        "medium": {
            "N_RANGE": (64, 128),
            "M_RANGE": (32, 64),
            "MIN_SIZE": 4,
            "MAX_SIZE": 32,
        },
        "large": {
            "N_RANGE": (256, 512),
            "M_RANGE": (128, 256),
            "MIN_SIZE": 8,
            "MAX_SIZE": 64,
        },
    }
    p = params[dataset_id]

    # Randomly determine N and M within their ranges
    N = random.randint(*p["N_RANGE"])
    M = random.randint(*p["M_RANGE"])

    # Generate universe and random subsets
    U = set(range(1, N + 1))
    all_elements = list(U)
    S = {}

    for i in range(1, M + 1):
        subset_size = random.randint(p["MIN_SIZE"], p["MAX_SIZE"])
        subset_size = min(subset_size, N)
        S[f"S{i}"] = set(random.sample(all_elements, subset_size))

    # Ensure all elements are covered
    covered_elements = set().union(*S.values()) if S else set()
    uncovered = U - covered_elements

    # Add a "set patch"
    if uncovered:
        S[f"S{M + 1}"] = uncovered

    script_dir = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(script_dir, f"{dataset_id}.txt")
    print(f"Generated {dataset_id.upper()} dataset (|U|={len(U)}, |S|={len(S)}).")

    with open(filename, "w") as f:
        # Write Universe U
        f.write(f"U: {', '.join(map(str, sorted(list(U))))}\n")

        # Write Subsets S
        for name, elements in S.items():
            f.write(f"{name}: {', '.join(map(str, sorted(list(elements))))}\n")

    print(f"Data successfully saved to {os.path.abspath(filename)}")


if __name__ == "__main__":
    generate_and_export_set_cover_data("small")
    generate_and_export_set_cover_data("medium")
    generate_and_export_set_cover_data("large")
