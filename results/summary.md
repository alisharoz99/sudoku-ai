Node limit 200000. Python 3.14.3. Node counts of cpsat are solver branches, not comparable with the others.

| set | method | solved | mean nodes | median ms |
|---|---|---|---|---|
| easy | naive | 20/20 | 64 | 0.87 |
| easy | csp | 20/20 | 36 | 0.98 |
| easy | bestfirst | 20/20 | 36 | 8.70 |
| easy | cpsat | 20/20 | 0 | 6.50 |
| medium | naive | 20/20 | 460 | 1.58 |
| medium | csp | 20/20 | 48 | 1.05 |
| medium | bestfirst | 20/20 | 50 | 13.48 |
| medium | cpsat | 20/20 | 0 | 4.28 |
| hard | naive | 19/20 | 22195 | 26.40 |
| hard | csp | 20/20 | 128 | 2.20 |
| hard | bestfirst | 20/20 | 112 | 23.94 |
| hard | cpsat | 20/20 | 0 | 4.70 |
| very_hard | naive | 1/1 | 49558 | 303.12 |
| very_hard | csp | 1/1 | 13354 | 172.11 |
| very_hard | bestfirst | 1/1 | 9736 | 2457.15 |
| very_hard | cpsat | 1/1 | 2422 | 30.17 |

| set | solved by logic rules alone |
|---|---|
| easy | 20/20 |
| medium | 19/20 |
| hard | 14/20 |
| very_hard | 0/1 |
