Node limit 200000. Python 3.14.3. Node counts of cpsat are solver branches, not comparable with the others.

| set | method | solved | mean nodes | median ms |
|---|---|---|---|---|
| easy | naive | 20/20 | 64 | 0.70 |
| easy | csp | 20/20 | 36 | 0.91 |
| easy | bestfirst | 20/20 | 36 | 7.57 |
| easy | cpsat | 20/20 | 0 | 6.33 |
| medium | naive | 20/20 | 460 | 2.41 |
| medium | csp | 20/20 | 48 | 1.44 |
| medium | bestfirst | 20/20 | 50 | 18.19 |
| medium | cpsat | 20/20 | 0 | 7.29 |
| hard | naive | 19/20 | 22195 | 25.84 |
| hard | csp | 20/20 | 128 | 1.40 |
| hard | bestfirst | 20/20 | 112 | 24.36 |
| hard | cpsat | 20/20 | 0 | 5.72 |
| very_hard | naive | 1/1 | 49558 | 243.21 |
| very_hard | csp | 1/1 | 13354 | 222.60 |
| very_hard | bestfirst | 1/1 | 9736 | 2456.67 |
| very_hard | cpsat | 1/1 | 2422 | 42.62 |

| set | solved by logic rules alone |
|---|---|
| easy | 20/20 |
| medium | 19/20 |
| hard | 15/20 |
| very_hard | 0/1 |
