# Part 1

1. Formally state the problem you are working on (the name of the problem, what are the inputs, what are the outputs)
   Problem Name: Set Cover Problem
   Given a universe U of n elements and a collection S = {S1, S2, ..., Sm} of m subsets of U whose union equals U, find the smallest sub collection where C is a subset of S such that the union of all sets in C covers all elements in U.
   Input: A finite set U containing n elements
   U = {1, 2, 3, 4, 5}
   Output:
   A minimum sized sub collection C of sets from S
   The size k of this collection which is the minimum number of subsets needed
   The optimal solution is C = {{1, 2, 3}, {4, 5}} with size k = 2

2. How has it been shown to be a hard problem? Write down a brief description (is there a reduction from a known hard problem, is there other evidence of it not likely to have a polynomial time solution)
   Are there any “hardness” results (i.e. can’t do any better unless P = NP)?
   What is the history of algorithm development for the problem?

NP completeness proof: The decision version of Set Cover was proven to be NP-complete in 1972 as one of Karp's 21 original NP-complete problems. The problem is fundamental to complexity theory and its study has led to the development of fundamental techniques for the entire field of approximation algorithms.

Reduction from known hard problems: The Set Cover problem has been shown to be at least as hard as other known NP-complete problems through polynomial time reductions. The standard approach shows that if we could solve Set Cover in polynomial time, we could also solve other NP-complete problems like Vertex Cover in polynomial time which would imply P = NP.

Hardness results (cannot do better unless P = NP):
Set Cover is proven to be a very hard problem to solve exactly. Over many years, researchers have also shown strong limits on how close we can get to the perfect answer. These results show that even good approximation algorithms cannot beat certain limits unless a major breakthrough happens in computer science.

Early results (1994-1998): Researchers showed you cannot get solutions much better than approximately ln(n) times the optimal solution in polynomial time unless P = NP (where n is the number of elements to cover).
Current best result (2013): Dinur & Steurer proved this is the absolute limit and no polynomial-time algorithm can do better than ln(n) approximation unless P = NP.

History of algorithm development:
1970s - The greedy algorithm: The main algorithm for Set Cover is simple: we repeatedly pick the set that covers the most uncovered elements until everything is covered. This runs in polynomial time and guarantees a solution at most ln(n) + 1 times worse than optimal where ln(n) is the natural logarithm of n.

1990s-2000s - Proving It's optimal: Researchers used linear programming techniques and proved that the greedy algorithm's performance cannot be meaningfully improved. They showed its ln(n) approximation ratio is the best possible.

2013 - Final proof: Dinur & Steurer proved the greedy algorithm is optimal among polynomial-time algorithms, closing the theoretical gap.

3. What is the best "exact" algorithm to solve your problem? Write the algorithm description and analyze its running time.
   In the set cover optimization problem, our inputs are a universe and a family of subsets. We are trying to find the least number of subsets that will cover the universe.
   There is no best exact algorithm. The three main methods are recursive backtracking (best with fewer sets), dynamic programming (best with small universe size), and branch-and-cut (extremely robust and advanced). I will explore the recursive backtracking algorithm as it is often practically the best due to efficient pruning. It is only feasible for small-to-medium size inputs though. There are faster, but inexact greedy algorithms that are often used.
   The algorithm starts with a base case, which checks if it has a valid solution (if the set of uncovered elements in the universe is empty). If it does, it records the solution and sets it as the best solution if it is better than the previous best.
   If it does not have a valid solution yet, it checks the current partial solution to see if it violates a constraint or if it is guaranteed to be worse than the current best solution (if the current number of chosen sets is equal to or greater than the size of the best solution found so far). It will quit and move on to the next one if the partial solution is insufficient. This is called “pruning.”
   Next, it selects an element which is the uncovered element that could be covered by the fewest available subsets. It then iterates only through the subsets that cover the selected element. It selects the subset, and recursively calls itself with the updated set of uncovered elements.
   Once every path that is not pruned has been explored, the correct solution has been found.
   Let’s examine the worst-case running time. Let m be the number of sets used as an input and n be the number of elements in the universe.
   For each set, it can either be included from a cover or excluded. In a situation with no pruning, the algorithm would check whether to include or exclude each subset (two choices for each subset), bringing the running time to 2^m.
   In addition, we need to factor in the work it takes to find the minimum cover. Using an optimized data structure like a hash set or coverage array instead of simply iterating over everything, we can reduce this to O(n+m). First, we find the best element, which takes O(n) time. Then, we iterate through all sets that contain the best element, and for each one, we update the uncovered elements and make the recursive call, which takes O(m) time.
   In total, our worst-case running time is O((2^m)\*(n+m))
4. For the final project you are required to find two other algorithms that solve (not exactly, of course) the problem in polynomial time. At least one should be an approximation algorithm. For each algorithm,
   Write the algorithm description (general idea is fine)
   Analyze its running time
   State any guarantees the algorithm has (approximation ratio, or paper showing that it "works well in practice")
   The first algorithm is the greedy approach, which is pretty simple. All it does is that at each step, it chooses the next set that would cover the most items. So as an example, given an universe of say 10 items, and sets that cover 7 items, 6 items, and 4 items respectively. It would first pick the set that covers 7 items, but then imagine that the set of 6 items shares 4 items with the set of 7, so it only adds 2 more items, versus the set of 4 which only shares 1 item, which would add 3 more items to the set. The greedy algorithm would choose the set of 4 items next, because it covers more items than the other set.

A naive implementation would run in O(n^2) time, since each iteration you would look over all of the remaining sets from n to determine which one would add the most items, add it, then repeat the process until you have covered the set, which could mean iterating until you have used all of the remaining sets. Wikipedia says that it is solvable in linear time using bucket queues, but I’m not sure yet how it handles recalculating the number of items each set would add. Just thought that I would mention that though.

Additionally, the approximation bound for this algorithm has been found to be ln n - ln ln n + Big Theta(1). This ends up being very very close to the theoretical maximum approximation bound for this problem.
The second approximation algorithm for solving this problem is using a relaxed form of the integer linear program to solve it (making it into just a linear program). Instead of restricting it to only choose or not choose sets, by allowing it to make fractional choices and then being careful about how you round those fractional choices, you can approximate the optimal answer. And then once we have the resulting linear program, we can solve that using one of the linear program solving methods like simplex or the ellipsoid algorithm.

So the resulting running time for this algorithm depends on which linear program solving algorithm you decide to use. Simplex has an exponential worst case, but in practice is usually quite fast, simplex only hits those exponential cases in carefully constructed circumstances as I understand it. It can be solved in polynomial time using the ellipsoid algorithm, or similar algorithms, but in practice they tend to perform much worse than simplex.

The approximation bound for this algorithm has apparently also been found to be around the same as the theoretical maximum, so there’s not much difference between the two algorithms from that perspective.
