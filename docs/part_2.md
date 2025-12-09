# Part 2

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

### Small dataset (Universe of 22 items)

['S1', 'S8', 'S2'] (Time: 0.000063s)
['S1', 'S8', 'S2'] (Time: 0.000106s)
['S1', 'S8', 'S2'] (Time: 0.000053s)
['S1', 'S8', 'S2'] (Time: 0.000041s)
['S1', 'S8', 'S2'] (Time: 0.000086s)
Average time over 5 runs: 0.000070s

### Medium dataset (Universe of 111 items)

['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006166s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006427s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006024s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006669s)
['S2', 'S31', 'S26', 'S16', 'S15', 'S23', 'S22', 'S1', 'S27', 'S36', 'S13'] (Time: 0.006118s)
Average time over 5 runs: 0.006281s

The large dataset took to long to record 5 tests in a reasonable time.

## LINEAR PROGRAM ALGORITHM

### Small Dataset

Universe size: 22
Number of subsets: 8

Run 0: Cover Size = 3, Time = 0.008932s
Selected subsets: ['S1', 'S2', 'S8']

Run 1: Cover Size = 3, Time = 0.000000s
Selected subsets: ['S1', 'S7', 'S8']

Run 2: Cover Size = 3, Time = 0.009368s
Selected subsets: ['S1', 'S2', 'S8']

Run 3: Cover Size = 3, Time = 0.004297s
Selected subsets: ['S1', 'S2', 'S8']

Run 4: Cover Size = 3, Time = 0.004117s
Selected subsets: ['S1', 'S2', 'S8']

Summary (over 5 runs):
Average Time: 0.005343s
Average cover size: 3.00

## Medium Dataset

Universe size: 111
Number of subsets: 36

Run 0: Cover Size = 14, Time = 0.006369s
Selected subsets: ['S1', 'S2', 'S5', 'S9', 'S15', 'S16', 'S17', 'S19', 'S22', 'S23', 'S26', 'S27', 'S31', 'S35']

Run 1: Cover Size = 15, Time = 0.004152s
Selected subsets: ['S2', 'S5', 'S9', 'S10', 'S13', 'S16', 'S17', 'S19', 'S22', 'S23', 'S26', 'S27', 'S31', 'S35', 'S36']

Run 2: Cover Size = 12, Time = 0.007860s
Selected subsets: ['S2', 'S13', 'S16', 'S17', 'S19', 'S22', 'S23', 'S26', 'S27', 'S30', 'S31', 'S36']

Run 3: Cover Size = 12, Time = 0.007677s
Selected subsets: ['S2', 'S13', 'S16', 'S17', 'S19', 'S22', 'S23', 'S26', 'S27', 'S30', 'S31', 'S36']

Run 4: Cover Size = 13, Time = 0.005583s
Selected subsets: ['S1', 'S2', 'S10', 'S15', 'S16', 'S17', 'S20', 'S22', 'S23', 'S26', 'S27', 'S30', 'S31']

Summary (over 5 runs):
Average Time: 0.006328s
Average cover size: 13.20

## Large Dataset

Universe size: 503
Number of subsets: 199

Run 0: Cover Size = 44, Time = 0.083606s
Selected subsets: ['S2', 'S5', 'S6', 'S11', 'S16', 'S18', 'S19', 'S21', 'S26', 'S31', 'S32', 'S35', 'S43', 'S49', 'S58', 'S65', 'S66', 'S67', 'S70', 'S75', 'S78', 'S79', 'S80', 'S88', 'S94', 'S96', 'S105', 'S132', 'S135', 'S138', 'S139', 'S141', 'S142', 'S145', 'S149', 'S151', 'S155', 'S161', 'S165', 'S166', 'S168', 'S178', 'S193', 'S196']

Run 1: Cover Size = 42, Time = 0.082318s
Selected subsets: ['S10', 'S11', 'S19', 'S21', 'S26', 'S27', 'S32', 'S35', 'S43', 'S49', 'S50', 'S58', 'S66', 'S67', 'S70', 'S75', 'S78', 'S79', 'S84', 'S94', 'S96', 'S97', 'S110', 'S117', 'S121', 'S134', 'S139', 'S142', 'S145', 'S149', 'S150', 'S152', 'S157', 'S165', 'S166', 'S168', 'S169', 'S180', 'S183', 'S188', 'S193', 'S196']

Run 2: Cover Size = 40, Time = 0.089939s
Selected subsets: ['S11', 'S13', 'S15', 'S19', 'S21', 'S26', 'S31', 'S32', 'S35', 'S41', 'S49', 'S55', 'S59', 'S63', 'S65', 'S66', 'S67', 'S70', 'S79', 'S88', 'S94', 'S97', 'S105', 'S107', 'S115', 'S121', 'S127', 'S130', 'S135', 'S139', 'S142', 'S161', 'S166', 'S167', 'S170', 'S177', 'S179', 'S180', 'S193', 'S196']

Run 3: Cover Size = 44, Time = 0.092177s
Selected subsets: ['S2', 'S11', 'S18', 'S19', 'S21', 'S26', 'S32', 'S35', 'S43', 'S44', 'S50', 'S52', 'S55', 'S58', 'S70', 'S75', 'S79', 'S80', 'S88', 'S94', 'S96', 'S97', 'S107', 'S110', 'S117', 'S127', 'S130', 'S132', 'S134', 'S135', 'S139', 'S141', 'S142', 'S145', 'S150', 'S152', 'S157', 'S165', 'S166', 'S178', 'S180', 'S183', 'S193', 'S196']

Run 4: Cover Size = 47, Time = 0.090205s
Selected subsets: ['S2', 'S5', 'S9', 'S11', 'S12', 'S19', 'S21', 'S25', 'S26', 'S27', 'S32', 'S35', 'S40', 'S41', 'S49', 'S52', 'S63', 'S65', 'S70', 'S75', 'S78', 'S79', 'S88', 'S94', 'S96', 'S97', 'S107', 'S110', 'S117', 'S127', 'S132', 'S134', 'S135', 'S137', 'S138', 'S139', 'S141', 'S142', 'S145', 'S152', 'S155', 'S157', 'S166', 'S168', 'S180', 'S193', 'S196']

Summary (over 5 runs):
Average Time: 0.087649s
Average cover size: 43.40
