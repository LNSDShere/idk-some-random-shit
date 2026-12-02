# Stage 2.5.1 — corrected three-system comparison (measured)

All values from per-run JSONs in `download/stage251_runs/` (source sha recorded in
every file). Systems share the architecture (115,907 parameters), init seeds, streams,
budgets and evaluation. Validation: held-out by construction (Shakespeare = final
4,000 characters, disjoint from training). Rows marked *(diag)* are declared
diagnostics (extended budget, lr, or the separate chain-clip variant).

## ntp

Baselines: uniform20_bpb=4.322; uniform65_bpb=6.022; empirical_transition_bpb=3.170

| system | n | final (mean±sd over seeds) | curve@~25% | curve@~50% | scored targets/run |
|---|---|---|---|---|---|
| BPTT-EGC (T_w=64) | 3 | 4.306±0.009 | 4.333 | 4.325 | 3999 |
| EGC-A | 3 | 4.341±0.002 | 4.392 | 4.354 | 3999 |
| EGC-VP | 3 | 4.336±0.002 | 4.386 | 4.353 | 3999 |

| system | seed | mm-MACs/tok | r1 mul+add/tok | ew mul+add/tok | div/tok | nonlin/tok | ctl/tok | traffic KB/tok | flops/tok | train s | eval s | tok/s | peak RSS MB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPTT-EGC (T_w=64) | 1 | 213,247 | 189,691 | 40,082 | 0 | 2,200 | 66 | 1,915 | 845,957 | 16 | 1.4 | 6,278 | 57 |
| BPTT-EGC (T_w=64) | 2 | 213,247 | 189,691 | 40,082 | 0 | 2,200 | 66 | 1,915 | 845,957 | 16 | 1.4 | 6,198 | 57 |
| BPTT-EGC (T_w=64) | 3 | 213,247 | 189,691 | 40,082 | 0 | 2,200 | 66 | 1,915 | 845,957 | 16 | 1.4 | 6,228 | 57 |
| EGC-A | 1 | 110,470 | 24,125 | 2,996 | 5 | 393 | 177 | 553 | 272,191 | 9 | 1.9 | 10,767 | 57 |
| EGC-A | 2 | 110,439 | 23,689 | 2,984 | 5 | 393 | 177 | 551 | 271,245 | 9 | 2.0 | 10,826 | 57 |
| EGC-A | 3 | 110,395 | 23,490 | 2,980 | 5 | 393 | 176 | 550 | 270,756 | 9 | 1.9 | 10,954 | 57 |
| EGC-VP | 1 | 110,429 | 24,003 | 2,991 | 5 | 393 | 177 | 552 | 271,860 | 10 | 1.9 | 9,690 | 57 |
| EGC-VP | 2 | 110,402 | 23,447 | 2,984 | 5 | 393 | 177 | 550 | 270,689 | 10 | 1.9 | 9,855 | 57 |
| EGC-VP | 3 | 110,459 | 23,788 | 2,992 | 5 | 393 | 177 | 551 | 271,490 | 10 | 1.9 | 9,819 | 57 |

EGC internals (ledger closes exactly: fired = applied + discarded + pending):

- EGC-A s1: fired=31546 applied=31540 discarded=0 {} pending=6 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=2.25 p99=7.96 max=25.96 nonfinite=0; pinned peak=0B copies=0
- EGC-A s2: fired=30947 applied=30940 discarded=0 {} pending=7 dup=0 dviol=0 premature=0 maxlat=45; V2 chain |δ| mean=3.81 p99=41.39 max=393.17 nonfinite=0; pinned peak=0B copies=0
- EGC-A s3: fired=30737 applied=30731 discarded=0 {} pending=6 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=2.25 p99=6.92 max=40.50 nonfinite=0; pinned peak=0B copies=0
- EGC-VP s1: fired=31305 applied=31292 discarded=0 {} pending=13 dup=0 dviol=0 premature=0 maxlat=44; V2 chain |δ| mean=2.23 p99=7.43 max=25.97 nonfinite=0; pinned peak=296448B copies=11885
- EGC-VP s2: fired=30939 applied=30931 discarded=0 {} pending=8 dup=0 dviol=0 premature=0 maxlat=46; V2 chain |δ| mean=4.28 p99=76.70 max=416.61 nonfinite=0; pinned peak=296448B copies=12450
- EGC-VP s3: fired=31306 applied=31297 discarded=0 {} pending=9 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=2.11 p99=5.21 max=10.39 nonfinite=0; pinned peak=296448B copies=12769

## copy64

Baselines (declared): uniform65_acc65=0.0154; uniform65_acc8=0.0154; uniform65_pvalid=0.1231; uniform8_acc8=0.1250; uniform8_acc65=0.1250; constant_valid_acc8=0.1250; constant_valid_acc65=0.1250; constant_valid_pvalid=1.0000

| system | n | final (mean±sd over seeds) | curve@~25% | curve@~50% | scored targets/run |
|---|---|---|---|---|---|
| BPTT-EGC (T_w=64) | 3 | 0.127±0.006 | 0.121 | 0.123 | 2560 |
| EGC-A | 3 | 0.015±0.005 | 0.017 | 0.016 | 2560 |
| EGC-VP | 3 | 0.015±0.005 | 0.017 | 0.017 | 2560 |

Copy metrics (per final eval):

| system | acc65 (65-class) | acc8 (valid-restricted) | pvalid (mass on valid) |
|---|---|---|---|
| BPTT-EGC (T_w=64) | 0.1180 | 0.1180 | 0.9987 |
| BPTT-EGC (T_w=64) | 0.1297 | 0.1297 | 0.9981 |
| BPTT-EGC (T_w=64) | 0.1328 | 0.1328 | 0.9994 |
| EGC-A | 0.0098 | 0.1289 | 0.1230 |
| EGC-A | 0.0148 | 0.1254 | 0.1228 |
| EGC-A | 0.0219 | 0.1227 | 0.1244 |
| EGC-VP | 0.0090 | 0.1293 | 0.1238 |
| EGC-VP | 0.0145 | 0.1238 | 0.1229 |
| EGC-VP | 0.0223 | 0.1191 | 0.1240 |

| system | seed | mm-MACs/tok | r1 mul+add/tok | ew mul+add/tok | div/tok | nonlin/tok | ctl/tok | traffic KB/tok | flops/tok | train s | eval s | tok/s | peak RSS MB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPTT-EGC (T_w=64) | 1 | 209,054 | 180,787 | 39,999 | 0 | 2,199 | 66 | 1,863 | 819,681 | 19 | 1.3 | 6,465 | 57 |
| BPTT-EGC (T_w=64) | 2 | 209,054 | 180,787 | 39,999 | 0 | 2,199 | 66 | 1,863 | 819,681 | 18 | 1.4 | 6,504 | 57 |
| BPTT-EGC (T_w=64) | 3 | 209,054 | 180,787 | 39,999 | 0 | 2,199 | 66 | 1,863 | 819,681 | 19 | 1.4 | 6,398 | 57 |
| EGC-A | 1 | 109,949 | 18,340 | 2,788 | 5 | 392 | 168 | 527 | 259,370 | 10 | 1.9 | 11,860 | 57 |
| EGC-A | 2 | 109,894 | 18,016 | 2,778 | 5 | 392 | 168 | 525 | 258,604 | 10 | 1.9 | 11,680 | 57 |
| EGC-A | 3 | 109,921 | 18,173 | 2,785 | 5 | 392 | 168 | 526 | 258,978 | 10 | 1.9 | 11,811 | 57 |
| EGC-VP | 1 | 109,994 | 18,605 | 2,795 | 5 | 392 | 168 | 528 | 259,997 | 11 | 1.9 | 10,684 | 57 |
| EGC-VP | 2 | 109,903 | 18,063 | 2,781 | 5 | 392 | 168 | 525 | 258,717 | 11 | 1.9 | 10,802 | 57 |
| EGC-VP | 3 | 109,937 | 18,258 | 2,788 | 5 | 392 | 168 | 526 | 259,182 | 11 | 1.9 | 10,690 | 57 |

EGC internals (ledger closes exactly: fired = applied + discarded + pending):

- EGC-A s1: fired=30372 applied=30364 discarded=0 {} pending=8 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=2.25 p99=6.69 max=44.38 nonfinite=0; pinned peak=0B copies=0
- EGC-A s2: fired=29820 applied=29819 discarded=0 {} pending=1 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=1.93 p99=4.10 max=6.33 nonfinite=0; pinned peak=0B copies=0
- EGC-A s3: fired=30224 applied=30219 discarded=0 {} pending=5 dup=0 dviol=0 premature=0 maxlat=45; V2 chain |δ| mean=2.37 p99=7.75 max=37.04 nonfinite=0; pinned peak=0B copies=0
- EGC-VP s1: fired=30766 applied=30750 discarded=0 {} pending=16 dup=0 dviol=0 premature=0 maxlat=45; V2 chain |δ| mean=2.22 p99=6.61 max=44.38 nonfinite=0; pinned peak=296448B copies=15003
- EGC-VP s2: fired=30007 applied=30001 discarded=0 {} pending=6 dup=0 dviol=0 premature=0 maxlat=44; V2 chain |δ| mean=1.98 p99=4.46 max=11.89 nonfinite=0; pinned peak=296448B copies=14141
- EGC-VP s3: fired=30400 applied=30372 discarded=0 {} pending=28 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=2.36 p99=7.43 max=41.98 nonfinite=0; pinned peak=296448B copies=14528

## shakespeare

Baselines: uniform65_bpb=6.022; unigram_bpb=5.005

| system | n | final (mean±sd over seeds) | curve@~25% | curve@~50% | scored targets/run |
|---|---|---|---|---|---|
| BPTT-EGC (T_w=64) | 2 | 4.040±0.010 | 4.003 | 3.843 | 3935 |
| EGC-A | 2 | 4.826±0.044 | 5.071 | 4.873 | 3935 |
| EGC-VP | 2 | 4.814±0.040 | 5.077 | 4.908 | 3935 |

| system | seed | mm-MACs/tok | r1 mul+add/tok | ew mul+add/tok | div/tok | nonlin/tok | ctl/tok | traffic KB/tok | flops/tok | train s | eval s | tok/s | peak RSS MB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BPTT-EGC (T_w=64) | 1 | 213,247 | 189,691 | 40,075 | 0 | 2,199 | 66 | 1,915 | 845,952 | 24 | 1.2 | 6,250 | 57 |
| BPTT-EGC (T_w=64) | 2 | 213,247 | 189,691 | 40,075 | 0 | 2,199 | 66 | 1,915 | 845,952 | 24 | 1.2 | 6,158 | 57 |
| EGC-A | 1 | 110,545 | 25,045 | 3,018 | 5 | 393 | 178 | 557 | 274,204 | 14 | 1.7 | 10,653 | 57 |
| EGC-A | 2 | 110,534 | 24,832 | 3,012 | 5 | 393 | 178 | 556 | 273,750 | 14 | 1.7 | 10,650 | 57 |
| EGC-VP | 1 | 110,432 | 24,255 | 2,997 | 5 | 393 | 177 | 553 | 272,376 | 15 | 1.7 | 9,794 | 57 |
| EGC-VP | 2 | 110,504 | 24,674 | 3,014 | 5 | 393 | 178 | 555 | 273,375 | 16 | 1.7 | 9,608 | 57 |

EGC internals (ledger closes exactly: fired = applied + discarded + pending):

- EGC-A s1: fired=48904 applied=48901 discarded=0 {} pending=3 dup=0 dviol=0 premature=0 maxlat=50; V2 chain |δ| mean=2.08 p99=5.95 max=26.57 nonfinite=0; pinned peak=0B copies=0
- EGC-A s2: fired=48499 applied=48483 discarded=0 {} pending=16 dup=0 dviol=0 premature=0 maxlat=50; V2 chain |δ| mean=2.26 p99=9.48 max=76.70 nonfinite=0; pinned peak=0B copies=0
- EGC-VP s1: fired=47442 applied=47438 discarded=0 {} pending=4 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=2.01 p99=5.51 max=21.58 nonfinite=0; pinned peak=296448B copies=18504
- EGC-VP s2: fired=48655 applied=48649 discarded=0 {} pending=6 dup=0 dviol=0 premature=0 maxlat=47; V2 chain |δ| mean=2.25 p99=11.52 max=76.58 nonfinite=0; pinned peak=296448B copies=19353

## Diagnostics (declared; not part of the equal-budget comparison)

| run | config | final acc65 | acc8 | pvalid | tokens |
|---|---|---|---|---|---|
| BPTT-EGC (T_w=1024) | copy-64, 600,000 tokens, lr=0.01 | 0.1145 | 0.1145 | 0.9984 | 600,000 |
| EGC-A, clip=10.0 | copy-64, 600,000 tokens | 0.0516 | 0.1199 | 0.1238 | 600,000 |
| EGC-A | copy-64, 600,000 tokens | 0.0137 | 0.1242 | 0.1231 | 600,000 |
| EGC-VP | copy-64, 600,000 tokens | 0.0055 | 0.1324 | 0.1233 | 600,000 |

Chance levels: acc65 = 1/65 = 0.0154; acc8 and constant-valid/uniform-valid = 0.125;
uniform-65 probability mass on valid symbols = 8/65 = 0.1231.

Raw JSONs: `download/stage251_runs/`; baselines: `baselines.json`;
driver `scripts/run_stage251.py`; library `scripts/egc_nn251.py` (sha in every JSON).
