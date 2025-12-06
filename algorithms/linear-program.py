# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "scipy",
# ]
# ///
import random as rand
import time

from scipy.optimize import OptimizeResult, linprog


def calc_universe_coverage(
    solution: list[str], universe: set[int], subsets: list[tuple[str, set[int]]]
):
    subsets_map = dict(subsets)
    covered = set.union(*(subsets_map[subset] for subset in solution))

    return len(covered) / len(universe)


def find_good_linear_program(universe: set[int], subsets: list[tuple[str, set[int]]]):
    solved_program = linear_program(universe, subsets)

    best_solution = []
    best_solution_coverage = 0
    for i in range(10):
        for _ in range(5):
            solution = choose_sets(solved_program, subsets, 1 + (0.25 * i))
            coverage = calc_universe_coverage(solution, universe, subsets)

            if (coverage > best_solution_coverage) or (
                coverage == best_solution_coverage
                and len(solution) < len(best_solution)
            ):
                best_solution = solution
                best_solution_coverage = coverage

    return best_solution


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

    return linprog(c, A_ub=A, b_ub=b, bounds=bounds)


def choose_sets(
    result: OptimizeResult, subsets: list[tuple[str, set[int]]], prob_mult=1.0
):
    chosen_subsets = []
    for probability, (subset_id, _) in zip(result.x, subsets):
        choice = rand.random()
        modified_prob = probability * prob_mult
        if choice < modified_prob:
            chosen_subsets.append(subset_id)

    return chosen_subsets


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
                start = time.time()
                result = find_good_linear_program(universe, subsets)
                elapsed = time.time() - start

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
