import os
import time


def greedy_set_cover(universe, subsets):
    universe = set(universe)
    uncovered = universe.copy()
    selected = []

    available_subsets = [(sid, set(s)) for sid, s in subsets]

    while uncovered and available_subsets:
        best_set_id = None
        max_coverage = 0
        best_index = -1

        for i, (set_id, current_set) in enumerate(available_subsets):
            coverage = len(current_set & uncovered)

            if coverage > max_coverage:
                max_coverage = coverage
                best_set_id = set_id
                best_index = i

        if max_coverage == 0:
            break

        selected.append(best_set_id)
        uncovered -= available_subsets[best_index][1]

        available_subsets.pop(best_index)

    return selected, len(selected), universe - uncovered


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


def run_experiment(universe, subsets, num_runs=5):
    times = []
    cover_sizes = []
    selected_setlists = []

    for _ in range(num_runs):
        start_time = time.perf_counter()
        selected, cover_size, _ = greedy_set_cover(universe, subsets)
        elapsed = time.perf_counter() - start_time

        times.append(elapsed)
        cover_sizes.append(cover_size)
        selected_setlists.append(selected)

    avg_time = sum(times) / len(times) if times else 0.0
    avg_size = sum(cover_sizes) / len(cover_sizes) if cover_sizes else 0.0
    best_index = (
        min(range(len(cover_sizes)), key=lambda i: cover_sizes[i])
        if cover_sizes
        else None
    )

    best_size = cover_sizes[best_index] if best_index is not None else 0
    best_cover = selected_setlists[best_index] if best_index is not None else []

    return {
        "avg_time": avg_time,
        "avg_size": avg_size,
        "times": times,
        "cover_sizes": cover_sizes,
        "selected_sets": selected_setlists,
        "best_size": best_size,
        "best_cover": best_cover,
    }


def run_algorithm(dataset_path, num_runs=5):
    universe, subsets = read_dataset(dataset_path)
    results = run_experiment(universe, subsets, num_runs=num_runs)
    results.update(
        {
            "dataset": os.path.basename(dataset_path),
            "algorithm": "greedy",
            "universe_size": len(universe),
            "subset_count": len(subsets),
            "runs": num_runs,
        }
    )
    return results


def print_results(result):
    print(
        f"GREEDY | {result['dataset']} | |U|={result['universe_size']}, |S|={result['subset_count']}"
    )
    print(
        f"  runs={result['runs']}, avg_time={result['avg_time']:.6f}s, avg_size={result['avg_size']:.2f}, best_size={result['best_size']}"
    )
    print(f"  best_cover: {result['best_cover']}")


def main():
    datasets = ["small.txt", "medium.txt", "large.txt", "xlarge.txt", "xxlarge.txt"]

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
