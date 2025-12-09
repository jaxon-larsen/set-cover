import os
import time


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


def frequency_greedy_lookahead(universe, subsets):
    # Count how many times each element appears
    elem_count = {}
    for elem in universe:
        elem_count[elem] = 0
        for _, subset in subsets:
            if elem in subset:
                elem_count[elem] += 1

    uncovered = universe.copy()
    selected = []
    available = list(range(len(subsets)))

    while uncovered and available:
        best_idx = None
        best_score = -1

        for idx in available:
            _, curr_set = subsets[idx]
            new_covered = curr_set & uncovered

            if not new_covered:
                continue

            score = len(new_covered)
            for elem in new_covered:
                score += 1.0 / elem_count[elem]  # rare elements get higher score

            if len(available) > 1:
                remaining = uncovered - curr_set
                best_next = 0
                for idx2 in available:
                    if idx2 != idx:
                        _, next_set = subsets[idx2]
                        next_covered = next_set & remaining
                        best_next = max(best_next, len(next_covered))

                score += best_next * 0.3

            if score > best_score:
                best_score = score
                best_idx = idx

        if best_idx is None:
            break

        # Add the best set to solution
        set_id, subset = subsets[best_idx]
        selected.append(set_id)
        uncovered -= subset
        available.remove(best_idx)

    return selected


def run_experiment(universe, subsets, num_runs=5):
    times = []
    solutions = []
    sizes = []

    for _ in range(num_runs):
        start = time.perf_counter()
        solution = frequency_greedy_lookahead(universe, subsets)
        elapsed = time.perf_counter() - start

        times.append(elapsed)
        solutions.append(solution)
        sizes.append(len(solution))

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


def run_algorithm(dataset_path, num_runs=5):
    universe, subsets = read_dataset(dataset_path)
    results = run_experiment(universe, subsets, num_runs=num_runs)
    results.update(
        {
            "dataset": os.path.basename(dataset_path),
            "algorithm": "optimized_greedy",
            "universe_size": len(universe),
            "subset_count": len(subsets),
            "runs": num_runs,
        }
    )
    return results


def print_results(result):
    print(
        f"OPT-GREEDY | {result['dataset']} | |U|={result['universe_size']}, |S|={result['subset_count']}"
    )
    print(
        f"  runs={result['runs']}, avg_time={result['avg_time']:.6f}s, avg_size={result['avg_size']:.2f}, best_size={result['best_size']}"
    )
    print(f"  best_solution: {result['best_solution']}")


def main():
    datasets = ["small.txt", "medium.txt", "large.txt"]

    for dataset_name in datasets:
        filepath = f"data-sets/{dataset_name}"

        try:
            result = run_algorithm(filepath, num_runs=5)
            print_results(result)
            print()

        except FileNotFoundError:
            print(f"Error: Could not find {filepath}")
            print()


if __name__ == "__main__":
    main()
