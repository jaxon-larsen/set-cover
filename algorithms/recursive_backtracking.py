import os
import time


def read_dataset(filename: str):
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


def rsc(U, S):
    best_solution = None

    # Create inverted index to speed up finding the minimum uncovered element
    element_to_subsets = {}
    for element in U:
        element_to_subsets[element] = []
        for name, subset in S.items():
            if element in subset:
                element_to_subsets[element].append(name)

    def recursor(uncovered_elements, cur_solution, available_subsets):
        nonlocal best_solution
        if not uncovered_elements:
            # Base case
            if best_solution is None or len(cur_solution) < len(best_solution):
                best_solution = cur_solution.copy()
            return

        if best_solution is not None and len(cur_solution) >= len(best_solution):
            # Pruning
            return

        # Find the element in the fewest available subsets
        min_count = float("inf")
        selected_element = None

        for element in uncovered_elements:
            # Count how many available subsets contain this element
            count = sum(
                1 for name in element_to_subsets[element] if name in available_subsets
            )

            if count < min_count:
                min_count = count
                selected_element = element

        if min_count == 0:
            # Invalid path
            return

        # Iterate only through subsets that cover the selected element
        for subset_name in element_to_subsets[selected_element]:
            if subset_name in available_subsets:
                new_uncovered = uncovered_elements - available_subsets[subset_name]
                new_solution = cur_solution + [subset_name]
                new_available = available_subsets.copy()
                del new_available[subset_name]
                # Recurse with the selected subset added to the solution
                recursor(new_uncovered, new_solution, new_available)

    recursor(U, [], S)
    return best_solution


def run_experiment(universe, subsets, num_runs=3):
    times = []
    solutions = []
    sizes = []

    for _ in range(num_runs):
        start = time.perf_counter()
        solution = rsc(universe, subsets)
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        solutions.append(solution or [])
        sizes.append(len(solution) if solution else 0)

    avg_time = sum(times) / len(times) if times else 0.0
    avg_size = sum(sizes) / len(sizes) if sizes else 0.0
    best_index = min(range(len(sizes)), key=lambda i: sizes[i]) if sizes else None
    best_size = sizes[best_index] if best_index is not None else 0
    best_solution = solutions[best_index] if best_index is not None else []

    return {
        "avg_time": avg_time,
        "avg_size": avg_size,
        "times": times,
        "solutions": solutions,
        "sizes": sizes,
        "best_size": best_size,
        "best_solution": best_solution,
    }


def run_algorithm(dataset_path, num_runs=3):
    universe, subsets = read_dataset(dataset_path)
    results = run_experiment(universe, subsets, num_runs=num_runs)
    results.update(
        {
            "dataset": os.path.basename(dataset_path),
            "algorithm": "recursive_backtracking",
            "universe_size": len(universe),
            "subset_count": len(subsets),
            "runs": num_runs,
        }
    )
    return results


def print_results(result):
    print(
        f"BACKTRACK | {result['dataset']} | |U|={result['universe_size']}, |S|={result['subset_count']}"
    )
    print(
        f"  runs={result['runs']}, avg_time={result['avg_time']:.6f}s, avg_size={result['avg_size']:.2f}, best_size={result['best_size']}"
    )
    print(f"  best_solution: {result['best_solution']}")


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(script_dir), "data-sets")
    datasets = ["small.txt", "medium.txt"]

    for dataset_name in datasets:
        path = os.path.join(data_dir, dataset_name)
        if not os.path.exists(path):
            continue
        result = run_algorithm(path, num_runs=3)
        print_results(result)
        print()


if __name__ == "__main__":
    main()
