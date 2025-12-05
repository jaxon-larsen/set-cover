# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "scipy",
# ]
# ///
import copy
import math
import random as rand

from scipy.optimize import linprog


def linear_program(universe: set[int], subsets: list[tuple[str, set[int]]]):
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

    result = linprog(c, A_ub=A, b_ub=b, bounds=bounds)

    subsets_map = dict(subsets)

    chosen_sets = []
    probability_mult = math.log(2 * len(universe))

    probabilities = dict(
        (subset_id, min(probability_of_set_choice * probability_mult, 1))
        for probability_of_set_choice, (subset_id, _) in zip(result.x, subsets)
    )

    remaining_subsets = set(map(lambda x: x[0], subsets))
    remaining_elements = set(universe)
    for i, (subset_id, subset) in enumerate(subsets):
        remaining_subsets.remove(subset_id)
        val = 1 / (2 * probability_mult * sum(c) * result.fun)

        elements_this_set_would_cover = subset.intersection(remaining_elements)

        other_val = 0
        for element in elements_this_set_would_cover:
            subsets_that_contain_this_element = [
                subset for subset in remaining_subsets if element in subsets_map[subset]
            ]
            mult = 1
            for subset in subsets_that_contain_this_element:
                mult *= 1 - probabilities[subset]

            other_val += mult

        if val <= other_val:
            chosen_sets.append(subset_id)
            remaining_elements = remaining_elements.difference(subset)

    return chosen_sets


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

            result = linear_program(universe, subsets)

            print(len(result))

            # # Running it 5 times
            # results = run_experiment(universe, subsets, num_runs=5)

            # # Displaying each run results
            # print("Results:")
            # for i, (cover_size, elapsed, selected) in enumerate(
            #     zip(results["cover_sizes"], results["times"], results["selected_sets"]),
            #     1,
            # ):
            #     print(f"Run {i}: Cover Size = {cover_size}, Time = {elapsed:.6f}s")
            #     print(f"Selected subsets: {selected}")

            # print()
            # print("Summary:")
            # print(f"Average cover size: {results['average_size']:.2f}")
            # print(f"Average time: {results['average_time']:.6f} seconds")
            # print()
            # print()

        except FileNotFoundError:
            print(f"Error: Could not find {filepath}")
            print()


if __name__ == "__main__":
    main()
