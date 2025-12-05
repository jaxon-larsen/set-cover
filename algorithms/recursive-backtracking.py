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


if __name__ == "__main__":
    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(os.path.dirname(script_dir), "data-sets")
    small = os.path.join(data_dir, "small.txt")
    medium = os.path.join(data_dir, "medium.txt")

    sU, sS = read_dataset(small)
    mU, mS = read_dataset(medium)

    small_times = []
    print(f"Small solution (Universe of {len(sU)} items):")
    for _ in range(5):
        start = time.time()
        solution = rsc(sU, sS)
        elapsed = time.time() - start
        small_times.append(elapsed)
        print(f"{solution} (Time: {elapsed:.6f}s)")
    print(f"Average time over 5 runs: {sum(small_times)/5:.6f}s")

    medium_times = []
    print(f"\nMedium solution (Universe of {len(mU)} items): ")
    for _ in range(5):
        start = time.time()
        solution = rsc(mU, mS)
        elapsed = time.time() - start
        medium_times.append(elapsed)
        print(f"{solution} (Time: {elapsed:.6f}s)")
    print(f"Average time over 5 runs: {sum(medium_times)/5:.6f}s")
