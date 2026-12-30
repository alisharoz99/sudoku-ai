Node limit 200000. Python 3.13.5. Node counts of cpsat are solver branches, not comparable with the others.

| set | method | solved | mean nodes | median ms |
|---|---|---|---|---|
| easy | naive | 20/20 | 64 | 0.24 |
| easy | csp | 20/20 | 36 | 0.34 |
| easy | bestfirst | 20/20 | 36 | 2.49 |
| easy | cpsat | 20/20 | 0 | 3.24 |
| medium | naive | 20/20 | 460 | 0.67 |
| medium | csp | 20/20 | 48 | 0.43 |
| medium | bestfirst | 20/20 | 50 | 4.08 |
| medium | cpsat | 20/20 | 0 | 3.48 |
| hard | naive | 19/20 | 22195 | 9.75 |
| hard | csp | 20/20 | 128 | 0.73 |
| hard | bestfirst | 20/20 | 112 | 16.02 |
| hard | cpsat | 20/20 | 0 | 4.30 |
| very_hard | naive | 3/3 | 22845 | 30.22 |
| very_hard | csp | 3/3 | 4677 | 6.73 |
| very_hard | bestfirst | 3/3 | 3787 | 136.24 |
| very_hard | cpsat | 3/3 | 1994 | 30.11 |

| set | solved by logic rules alone |
|---|---|
| easy | 20/20 |
| medium | 19/20 |
| hard | 15/20 |
| very_hard | 0/3 |
