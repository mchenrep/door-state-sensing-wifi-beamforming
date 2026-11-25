# Data

Raw `.pcapng` files are intentionally excluded from Git. They contain unrelated apartment Wi-Fi traffic and must remain local. Derived CSVs contain only the author's iPhone BFM reports, with no MAC addresses.

## Labels

`labels/session_intervals.csv` records the door-state intervals for every capture. Rows marked `assumed_until_end` use the last reported state through the end of the 12-minute capture. `day1-session1` has only a point note ("closed at 45 s"), which does not define an interval.

## Derived reports (`derived/`)

Files named `day1-*` were captured on 23 November 2026 (channel 44) and `day3-*` on 24 November 2026 (channel 64). The `day1`/`day3` names are file labels only.

| file | contents |
|---|---|
| `day1-session1-unlabeled.csv` | 916 reports, unlabeled, excluded from all models |
| `day1-session2.csv`, `day1-session3.csv` | 12-minute sessions with one door transition each: 648 reports (4 closed, 644 open) and 1,636 reports (76 open, 1,560 closed) after a 5 s transition margin |
| `day1-env1-open/closed.csv` | 5-minute single-state captures: 1,504 / 3,183 reports. The two states used different AP radios. |
| `day1-env2-open/closed.csv` | 5-minute single-state captures: 2,303 / 2,090 reports, same AP radio for both states |
| `day3-pair1-open/closed.csv`, `day3-pair2-open/closed.csv` | the 24 November held-out set, 5 minutes each: 2,577 / 3,106 and 2,341 / 2,770 reports |

Each report row has the per-tone SCIDX, phi/psi codes, decoded angles, report width code, and a timestamp-derived door label.

## Windows and results

- `windows-30s-final.csv`: the 114 labeled 30-second windows used for all reported results (75 from 23 November, 39 from 24 November).
- `final_day3_holdout.json`: **the reportable result.** Train on 23 November, test on 24 November: 39/39 correct (closed [20, 0], open [0, 19]).
- `reverse_day_holdout.json`: train on 24 November, test on 23 November: 70.7%.
- `env2_train_only_diagnostic.json`: train only on the env2 captures, test on the other eight: 54.3%.
- `final_loso.json`: leave-one-capture-out, mean fold accuracy 38.6% (most folds contain one class).
- `windows-30s.csv`, `windows-30s-current.csv`, `exploratory_*.json`: earlier same-day exploratory outputs, kept for comparison only. Do not cite them as results.

Every capture holds a single door state (apart from sessions 2 and 3, whose later labels are assumed), so door state is confounded with capture time. See the paper's limitations section.
