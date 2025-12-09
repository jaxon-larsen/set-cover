# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "scipy",
# ]
# ///

import time

from scipy.optimize import OptimizeResult, linprog

# def greedy(universe: set[int], subsets: list[tuple[str, set[int]]]) -> list[str]:
#     remaining_elements = universe.copy()
#     remaining_subsets = dict(subsets)

#     for i in range(len(subsets)):
#         for j in range(i + 1, len(subsets)):
#             if len(subsets[i][1] | subsets[j][1]) == max(
#                 len(subsets[i][1]), len(subsets[j][1])
#             ):
#                 print("dominated")

#     chosen = []

#     while len(remaining_elements) > 0:
#         subset_id, subset = max(
#             [
#                 (subset_id, subset & remaining_elements)
#                 for subset_id, subset in remaining_subsets.items()
#             ],
#             key=lambda subset: len(subset[1]),
#         )

#         chosen.append(subset_id)
#         remaining_subsets.pop(subset_id, None)
#         remaining_elements -= subset

#     return chosen


def choose_sets(
    result: OptimizeResult, universe: set[int], subsets: list[tuple[str, set[int]]]
):
    results = sorted(zip(result.x, subsets), key=lambda x: x[0], reverse=True)

    # print(list(map(lambda x: x[0], results)))

    # remove the zeros
    results = [result for result in results if result[0] > 0]

    remaining = universe.copy()
    chosen = []

    for current in results:
        if len(remaining) == 0:
            break

        best_id, best_subset = max(
            [(subset[1][0], remaining & subset[1][1]) for subset in results],
            key=lambda x: len(x[1]),
        )

        # best_id = current[1][0]
        # best_subset = current[1][1] & remaining

        chosen.append(best_id)
        remaining -= best_subset

    subsets_dict = dict(subsets)

    sets = [subsets_dict[result] for result in chosen]
    combined = set()
    for subset in sets:
        combined |= subset

    # print(len(universe), len(combined))
    # print(len(chosen))

    return chosen


def linear_program(
    universe: set[int], subsets: list[tuple[str, set[int]]]
) -> OptimizeResult:
    c = [1 for _ in range(len(subsets))]
    A = []
    b = []
    bounds = []

    # I negate this stuff because scipy expects an upper bound, not a lower bound
    for element in universe:
        A.append([-1 if element in subset[1] else 0 for subset in subsets])

    for element in universe:
        b.append(-1)

    for _ in subsets:
        bounds.append((0, 1))

    return linprog(c, A_ub=A, b_ub=b, bounds=bounds)


def read_dataset(filename):
    universe = set()
    subsets = []

    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            if line.startswith("U:"):
                elements = line.split(":", 1)[1].strip()
                universe = set(map(int, elements.split(",")))
            elif line.startswith("S"):
                parts = line.split(":", 1)
                set_id = parts[0].strip()
                elements = parts[1].strip()
                subset = set(map(int, elements.split(",")))
                subsets.append((set_id, subset))

    return universe, subsets


def main():
    datasets = ["small.txt", "medium.txt", "large.txt"]

    for dataset_name in datasets:
        filepath = f"data-sets/{dataset_name}"

        try:
            universe, subsets = read_dataset(filepath)

            print("Linear Program Algorithm")
            print(f"{dataset_name}")
            print(f"Universe size: {len(universe)}")
            print(f"Number of subsets: {len(subsets)}")
            print()

            times = []
            sizes = []
            runs = 5
            for i in range(runs):
                start = time.perf_counter()
                result = choose_sets(
                    linear_program(universe, subsets), universe, subsets
                )
                # result = greedy(universe, subsets)
                elapsed = time.perf_counter() - start

                times.append(elapsed)
                sizes.append(len(result))

                print(f"Run {i}: Cover Size = {len(result)}, Time = {elapsed:.6f}s")
                print(f"Selected subsets: {result}")
                print()

            print(f"Summary (over {runs} runs):")
            print(f"Average Time: {sum(times) / len(times):.6f}s")
            print(f"Average cover size: {sum(sizes) / len(sizes):.2f}")
            print()
            print()

        except FileNotFoundError:
            print(f"Error: Could not find {filepath}")
            print()


if __name__ == "__main__":
    main()
