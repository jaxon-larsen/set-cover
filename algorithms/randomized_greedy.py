import os
import time
import random
from math import inf


def read_dataset(filename: str):
    U, S = set(), {}
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            name, elems = line.split(":", 1)
            elems = elems.strip()
            elements = set()
            if elems:
                for x in elems.split(","):
                    x = x.strip()
                    if x:
                        elements.add(int(x))
            if name.strip() == "U":
                U = elements
            else:
                S[name.strip()] = elements
    return U, S


def weighted_pick(available, weights):
    total_w = 0
    for sid in available:
        if weights[sid] > 0:
            total_w += weights[sid]

    if total_w == 0:
        return None

    r = random.uniform(0, total_w)
    cumulative = 0
    for sid in available:
        w = weights[sid]
        if w <= 0:
            continue
        cumulative += w
        if r <= cumulative:
            return sid

    return None


def random_greedy(U, S):
    # Preprocess: element -> subsets containing it
    element_to_sets = {}
    for e in U:
        element_to_sets[e] = []
    for sid, subset in S.items():
        for e in subset:
            if e in element_to_sets:
                element_to_sets[e].append(sid)

    uncovered = set(U)
    selected = []
    available = set(S.keys())
    weights = {}
    for sid, subset in S.items():
        weights[sid] = len(subset & uncovered)

    while uncovered and available:
        picked_sid = weighted_pick(available, weights)
        if picked_sid is None:
            break

        picked_set = S[picked_sid]
        newly_covered = uncovered & picked_set

        # Update state
        selected.append(picked_sid)
        uncovered -= picked_set
        available.discard(picked_sid)
        del weights[picked_sid]

        # Decrement weights of other sets sharing newly covered elements
        for e in newly_covered:
            for sid in element_to_sets[e]:
                if sid in weights:
                    weights[sid] -= 1

    return selected


def run_experiment(universe, subsets, num_runs=5):
    best_cover = None
    best_size = inf
    times = []
    cover_sizes = []
    covers = []

    for _ in range(num_runs):
        start = time.perf_counter()
        cover = random_greedy(universe, subsets)
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        cover_sizes.append(len(cover))
        covers.append(cover)

        if cover and len(cover) < best_size:
            best_size = len(cover)
            best_cover = cover

    avg_time = sum(times) / len(times) if times else 0.0
    avg_size = sum(cover_sizes) / len(cover_sizes) if cover_sizes else 0.0

    return {
        "avg_time": avg_time,
        "avg_size": avg_size,
        "best_size": best_size if best_cover is not None else 0,
        "best_cover": best_cover or [],
        "times": times,
        "cover_sizes": cover_sizes,
        "covers": covers,
    }


def run_algorithm(dataset_path, num_runs=5):
    U, S = read_dataset(dataset_path)
    results = run_experiment(U, S, num_runs=num_runs)
    results.update(
        {
            "dataset": os.path.basename(dataset_path),
            "algorithm": "randomized_greedy",
            "universe_size": len(U),
            "subset_count": len(S),
            "runs": num_runs,
        }
    )
    return results


def print_results(result):
    print(
        f"RAND-GREEDY | {result['dataset']} | |U|={result['universe_size']}, |S|={result['subset_count']}"
    )
    print(
        f"  runs={result['runs']}, avg_time={result['avg_time']:.6f}s, avg_size={result['avg_size']:.2f}, best_size={result['best_size']}"
    )
    print(f"  best_cover: {result['best_cover']}")


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(script_dir), "data-sets")
    datasets = ["small.txt", "medium.txt", "large.txt", "xlarge.txt", "xxlarge.txt"]

    for dataset_name in datasets:
        path = os.path.join(data_dir, dataset_name)
        if not os.path.exists(path):
            continue
        result = run_algorithm(path, num_runs=5)
        print_results(result)
        print()


if __name__ == "__main__":
    main()
