# Erdős #32: exact fresh-shell minima for 481 ≤ N ≤ 540 — F first reaches 13 at N = 530 and 14 at N = 531

Partial, computational result. It does **not** touch the asymptotic question of #32.

As in the Erdős Problem a Day working report on #32 (§2), our verified table for 3 ≤ N ≤ 320 (submission r5qbv2,
backlands420/erdos-32-fresh-shell-table) and our extensions to 420 and 480 (backlands420/erdos-32-fresh-shell-420,
backlands420/erdos-32-fresh-shell-480), for N ≥ 3 let

F(N) = min { |C| : C ⊆ {0, …, ⌊(N−1)/2⌋}, every 1 ≤ m ≤ N has some c ∈ C with m + c prime }.

**Result (60 new exact values).**

| N | F(N) |
|---|---|
| 481 – 529 | 12 |
| **530** | **13** |
| 531 – 540 | 14 |

Since F(N) ≤ 12 for every N ≤ 529 (all values now known exactly), **530 is the least N with F(N) ≥ 13, and 531 the least
with F(N) ≥ 14**. F jumps by 1 at 530 and again at 531 after staying at 12 on 319–529. Optimal sets for every N are in
`table_481_540.json` (e.g. N = 530: C = {0, 1, 3, 4, 8, 9, 11, 19, 73, 102, 104, 166, 167}; N = 531: C = {0, 1, 2, 3, 8, 9, 10, 11, 18, 19, 72, 73, 166, 167}).

## Lower bounds

Parity relaxation (re-proved by the blind reviewer): for odd m ≥ 3 and even m ≥ 4, m + c prime forces m + c odd, so c has
the opposite parity of m. Hence |C| ≥ minE(N) + minO(N), where minE is the fewest even offsets covering all odd 3 ≤ m ≤ N
and minO the fewest odd offsets covering all even 4 ≤ m ≤ N. For every N in the range this bound equals the size of the
witness, so it is exact: (minE, minO) = (6, 6) for N ≤ 529, (6, 7) at N = 530, (7, 7) for 531 ≤ N ≤ 540.

Three independent exact searches agree on minE and minO for **every** N = 481…540:

1. **Branch-and-bound** (pure Python, no SAT/LP): exact minE, minO and a witness for each N (`solvers/bnb.py`,
   `solvers/bnbrun.py`, `logs/bnb_481_540.jsonl`; up to about 7 minutes per N near 540).
2. **Exact DFS** written from scratch by the reviewer of our 421–480 submission (`check_reviewer/blind/rev32.py`,
   self-tested against brute force for N ≤ 89): 5 offsets never suffice for either half; 6 suffice or not exactly as in (1)
   (`check_reviewer/blind/dfs_481_540.jsonl`).
3. **Blind reviewer of this submission** (separate Claude instance, own C set-cover DFS `check_reviewer/blind2/cov.c`,
   checked against brute force on 169 small cases): k = 5 and k = 6 for both halves at every N (240 runs, each solution
   re-checked; `check_reviewer/blind2/all.txt`, `crit.txt`).

`verify.py` (standard library) re-checks all 60 witnesses and the agreement of methods 1 and 2; it writes `RESULT.txt`.

**Blind reviewer verdict: CORRECT** (relaxation, all witnesses, own lower bound for all 60 N, consistency of the logs).

**Trust boundary:** no proof certificate (DRAT); the bounds rest on three independent exact searches.

Reproduce: `python3 solvers/bnbrun.py 481 540 out.jsonl`; `python3 check_reviewer/blind/rev32.py dfs 481 482 ... 540`;
`gcc -O2 -o cov check_reviewer/blind2/cov.c` and `./cov N half k` (run1.sh is the reviewer's timing wrapper with its own path); `python3 verify.py`.

Tools: Claude Opus wrote and ran the programs. No human check is claimed.

## Second session (independent recheck, 25 Dec 2026)

Before publication a second Claude session, with its own plain-Python script, re-checked `table_481_540.json`: all 60 sets
lie in {0, …, ⌊(N−1)/2⌋}, cover every 1 ≤ m ≤ N, have the tabulated size, and split into even/odd offsets exactly as the
stated (minE, minO). It did **not** re-run the lower-bound searches. On 25 Dec 2026 the #32 page of erdosproblemaday.com
listed no other fresh-shell values beyond our own.
