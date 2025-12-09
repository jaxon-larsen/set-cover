import time


def read_dataset(filename):
    universe = set()
    subsets = []
    
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            if line.startswith('U:'):
                elements = line.split(':', 1)[1].strip()
                universe = set(map(int, elements.split(',')))
            elif line.startswith('S'):
                parts = line.split(':', 1)
                set_id = parts[0].strip()
                elements = parts[1].strip()
                subset = set(map(int, elements.split(',')))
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


def main():
    datasets = ['small.txt', 'medium.txt', 'large.txt']
    
    for dataset_name in datasets:
        filepath = f'data-sets/{dataset_name}'
        
        try:
            universe, subsets = read_dataset(filepath)
            
            print(f"Dataset: {dataset_name}")
            print(f"Universe size: {len(universe)}, Number of subsets: {len(subsets)}")
            print()
            
            # Run 5 times
            times = []
            for run in range(5):
                start = time.perf_counter()
                solution = frequency_greedy_lookahead(universe, subsets)
                elapsed = time.perf_counter() - start
                times.append(elapsed)
                
                print(f"Run {run+1}: Size = {len(solution)}, Time = {elapsed:.6f}s")
                print(f"  Sets: {solution}")
            
            print(f"Average: {sum(times)/5:.6f}s, Size: {len(solution)}")
            print()
            
        except FileNotFoundError:
            print(f"Error: Could not find {filepath}\n")


if __name__ == "__main__":
    main()