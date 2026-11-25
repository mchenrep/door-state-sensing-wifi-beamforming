# Code

Python standard library plus `tshark` for capture extraction. Only `make_paper_figures.py` needs `matplotlib` and `numpy`.

- `extract_bfm.py`: selects VHT compressed beamforming reports for one phone/AP pair from a local capture, parses per-tone SCIDX/phi/psi values, assigns interval labels, records label certainty and report-width code, and excludes a transition margin.
- `make_windows.py`: forms 30-second windows and compact tone-angle summary features (8 per-report quantities, 16 window features); drops sparse or mixed-label windows.
- `evaluate_group_holdout.py`: standardized nearest-centroid classifier trained on all windows outside the chosen test captures. Used for the reported 24 November holdout and for the reverse-direction and env2-only diagnostics.
- `evaluate_loso.py`: the same classifier with leave-one-capture-out splits; writes per-fold confusion matrices.
- `plot_confusion_matrix.py`: SVG confusion matrix from a holdout JSON.
- `make_paper_figures.py`: the paper's PDF figures (confusion matrix, leave-one-capture-out accuracy, phi heatmaps).
- `plot_bfm_heatmaps.py`: exploratory SVG phi heatmaps of the derived data.
- `analyze_capture_hw4.py` and `analyze_part3_hw4_reference.py`: supplied HW4 examples, kept for reference. The Part 3 script expects HE 2x2, 40 MHz, 122-tone feedback; the captures here are VHT and should not be passed through it unchanged.

The exact command sequence is in the top-level `README.md`.
