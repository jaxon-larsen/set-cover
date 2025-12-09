# Part 3

Include the results of your new algorithms tested on the data sets submitted for Part 2

Because our datasets were randomized, we thought it would be better to generate several sets of datasets (3) and find the average running time and accuracy of each one. In this docs folder, I have also included two graphs so you can see the information visually.

Our new algorithms are optimized greedy, random greedy, and better-selection linear program. If you want to test our algorithms yourself, you can run generate_datasets.py for unique datasets and then test_all.py to run all of them at once.

| Dataset     | Algorithm   | Avg Time (s) | Avg Gap (%) |
| ----------- | ----------- | ------------ | ----------- |
| small.txt   | GREEDY      | 0.000019     | 0.00%       |
|             | BACKTRACK   | 0.000102     | 0.00%       |
|             | OPT-GREEDY  | 0.000301     | 0.00%       |
|             | LP-BETTER   | 0.001905     | 0.00%       |
|             | LP          | 0.002447     | 0.00%       |
|             | RAND-GREEDY | 0.000057     | 16.67%      |
| ---         | ---         | ---          | ---         |
| medium.txt  | BACKTRACK   | 15.371182    | 0.00%       |
|             | OPT-GREEDY  | 0.014387     | 4.76%       |
|             | LP-BETTER   | 0.00451      | 8.10%       |
|             | GREEDY      | 0.000243     | 12.26%      |
|             | LP          | 0.004926     | 26.45%      |
|             | RAND-GREEDY | 0.000453     | 90.02%      |
| ---         | ---         | ---          | ---         |
| large.txt   | OPT-GREEDY  | 0.545692     | 0.00%       |
|             | GREEDY      | 0.003109     | 3.03%       |
|             | LP-BETTER   | 0.024602     | 3.03%       |
|             | LP          | 0.032696     | 57.88%      |
|             | RAND-GREEDY | 0.004638     | 79.09%      |
| ---         | ---         | ---          | ---         |
| xlarge.txt  | GREEDY      | 0.062945     | 0.00%       |
|             | LP-BETTER   | 0.636474     | 3.33%       |
|             | LP          | 0.611538     | 60.74%      |
|             | RAND-GREEDY | 0.080087     | 99.98%      |
| ---         | ---         | ---          | ---         |
| xxlarge.txt | GREEDY      | 1.271113     | 0.00%       |
|             | LP-BETTER   | 23.483686    | 0.00%       |
|             | LP          | 21.552747    | 26.26%      |
|             | RAND-GREEDY | 1.164803     | 112.22%     |
