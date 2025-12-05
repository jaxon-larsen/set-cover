Test multiple runs (at least 5) of each algorithm per data set
Report the average running times and solutions from running your algorithms on each of your data sets

## GREEDY ALGORITHM

### Small dataset

Universe size: 22
Number of subsets: 8

Results:
Run 1: Cover Size = 3, Time = 0.000032s
Run 2: Cover Size = 3, Time = 0.000012s
Run 3: Cover Size = 3, Time = 0.000008s
Run 4: Cover Size = 3, Time = 0.000007s
Run 5: Cover Size = 3, Time = 0.000006s

Summary:
Average cover size: 3.00
Average time: 0.000013 seconds

### Medium dataset

Universe size: 111
Number of subsets: 36

Results:
Run 1: Cover Size = 12, Time = 0.000252s
Run 2: Cover Size = 12, Time = 0.000183s
Run 3: Cover Size = 12, Time = 0.000173s
Run 4: Cover Size = 12, Time = 0.000166s
Run 5: Cover Size = 12, Time = 0.000163s

Summary:
Average cover size: 12.00
Average time: 0.000188 seconds

### Large dataset

Universe size: 503
Number of subsets: 199

Results:
Run 1: Cover Size = 24, Time = 0.005726s
Run 2: Cover Size = 24, Time = 0.005892s
Run 3: Cover Size = 24, Time = 0.006058s
Run 4: Cover Size = 24, Time = 0.005589s
Run 5: Cover Size = 24, Time = 0.006398s

Summary:
Average cover size: 24.00
Average time: 0.005933 seconds

## RECURSIVE BACKTRACKING ALGORITHM

### Small dataset (Universe of 22 items):

['S1', 'S8', 'S2'] (Time: 0.000063s)
['S1', 'S8', 'S2'] (Time: 0.000106s)
['S1', 'S8', 'S2'] (Time: 0.000053s)
['S1', 'S8', 'S2'] (Time: 0.000041s)
['S1', 'S8', 'S2'] (Time: 0.000086s)
Average time over 5 runs: 0.000070s

### Medium dataset (Universe of 111 items):

['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006166s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006427s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006024s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006669s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006118s)
Average time over 5 runs: 0.006281s

The large dataset took to long to record 5 tests in a reasonable time.

## INTEGER LINEAR PROGRAM ALGORITHM
