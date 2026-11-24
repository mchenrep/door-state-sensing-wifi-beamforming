# Paper outline (final structure)

Submission source: `paper/arxiv/main.tex` (AAAI two-column, ≤7 pages excluding references; the preview build is 4 pages).

1. **Abstract.** Task, setup, 39/39 different-day result, then the three stress checks (reverse split 70.7%, leave-one-capture-out mean 38.6%) and the single-state confound.
2. **Introduction.** CSI sensing (2FiA) → BFM as a passive sensing signal (BFMSense, BFMScan) → this project's door open/closed task; contributions.
3. **Background and related work.** CSI vs. compressed BFM (φ/ψ Givens angles); the three required papers; why a simple classifier.
4. **Data collection.** AX211 + separate `mon0`; iPhone beamformee, Ruckus AP; channel 44 (23 Nov) and channel 64 (24 Nov), 80 MHz monitor; 10 labeled captures, label sources and assumptions; privacy handling.
5. **Method.** VHT angle decoding; 30 s windows; 8 per-report → 16 window features; standardized nearest centroid; whole-capture splits.
6. **Evaluation.** Different-day holdout and confusion matrix (39/39); failure analysis: reverse direction, leave-one-capture-out, same-AP-radio training; φ heatmaps (descriptive).
7. **Discussion and limitations.** Single-state captures confound label with time; one phone/AP/apartment; channel change between days; training-set sensitivity; next steps (alternating states, more days/radios).
8. **Conclusion.** Pipeline works; result promising but unproven.
9. **Reproducibility.** Scripts → `data/derived/` files → figures.
