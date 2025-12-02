import time

def greedy_set_cover(universe, subsets):
    # Convert universe to set if it isn't already
    universe = set(universe)
    uncovered = universe.copy()
    selected = []
    
    # Keep track of available subsets
    available_subsets = [(sid, set(s)) for sid, s in subsets]
    
    while uncovered and available_subsets:
        # Find the set that covers the most uncovered elements
        best_set_id = None
        max_coverage = 0
        best_index = -1
        
        for i, (set_id, current_set) in enumerate(available_subsets):
            # Count how many uncovered elements this set would cover
            coverage = len(current_set & uncovered)
            
            if coverage > max_coverage:
                max_coverage = coverage
                best_set_id = set_id
                best_index = i
        
        # If no set covers any uncovered elements then break
        if max_coverage == 0:
            break
        
        # Add the best set to the solution
        selected.append(best_set_id)
        uncovered -= available_subsets[best_index][1]
        
        # Remove the selected set from available subsets
        available_subsets.pop(best_index)
    
    return selected, len(selected), universe - uncovered


def read_dataset(filename):
    universe = set()
    subsets = []
    
    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            
            if line.startswith('U:'):
                # Parse universe
                elements = line.split(':', 1)[1].strip()
                universe = set(map(int, elements.split(',')))
            elif line.startswith('S'):
                # Parse subset
                parts = line.split(':', 1)
                set_id = parts[0].strip()
                elements = parts[1].strip()
                subset = set(map(int, elements.split(',')))
                subsets.append((set_id, subset))
    
    return universe, subsets


def run_experiment(universe, subsets, num_runs=5):
    times = []
    cover_sizes = []
    
    for run in range(num_runs):
        start_time = time.perf_counter()
        selected, cover_size, covered = greedy_set_cover(universe, subsets)
        end_time = time.perf_counter()
        
        elapsed = end_time - start_time
        times.append(elapsed)
        cover_sizes.append(cover_size)
    
    avg_time = sum(times) / len(times)
    avg_size = sum(cover_sizes) / len(cover_sizes)
    
    return {
        'average_time': avg_time,
        'average_size': avg_size,
        'times': times,
        'cover_sizes': cover_sizes
    }


def main():
    # Testing all three datasets
    datasets = ['small.txt', 'medium.txt', 'large.txt']
    
    for dataset_name in datasets:
        filepath = f'data-sets/{dataset_name}'
        
        try:
            universe, subsets = read_dataset(filepath)
            
            print()
            print(f"GREEDY SET COVER ALGORITHM - {dataset_name.upper()}")
            print(f"Universe size: {len(universe)}")
            print(f"Number of subsets: {len(subsets)}")
            print()
            
            # Running it 5 times
            results = run_experiment(universe, subsets, num_runs=5)
            
            # Displaying each run results
            print("Results:")
            for i, (cover_size, elapsed) in enumerate(zip(results['cover_sizes'], results['times']), 1):
                print(f"Run {i}: Cover Size = {cover_size}, Time = {elapsed:.6f}s")
            
            print()
            print("Summary:")
            print(f"Average cover size: {results['average_size']:.2f}")
            print(f"Average time: {results['average_time']:.6f} seconds")
            print()
            print()
            
        except FileNotFoundError:
            print(f"Error: Could not find {filepath}")
            print()


if __name__ == "__main__":
    main()