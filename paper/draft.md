# Door-State Sensing from Wi-Fi Beamforming Feedback: A Feasibility Study

**Author:** Matthew Chen, Florida State University

> The submission version of this paper is `paper/arxiv/main.tex` (AAAI two-column format, with `main.pdf`). This Markdown file is a readable copy of the same text and the same numbers.

## Abstract

Wi-Fi beamforming feedback (BFM) is the compressed channel report a client sends back to an access point (AP) during ordinary transmit-beamforming sounding. We ask whether the BFM sent by the author's own iPhone can tell an open door from a closed one. Using a laptop with an Intel AX211 adapter in monitor mode, we passively captured VHT compressed beamforming reports addressed to a Ruckus AP, decoded per-tone φ/ψ angles, cut them into 30 s windows, and trained a standardized nearest-centroid classifier. Trained on 75 windows from 23 November and tested on 39 windows from four captures on 24 November, it classified all 39 correctly (20 closed, 19 open). We then show that this result is fragile: training on 24 November and testing on 23 November gives 70.7%, and capture-level leave-one-out averages 38.6%. Every capture holds a single door state, so door state is confounded with capture time. We therefore present the work as a feasibility study with released data and code, not as evidence of robust door sensing.

## 1. Introduction

Wi-Fi sensing infers physical conditions from how the wireless channel changes. CSI-based work shows how much the channel reveals: 2FiA reads a person's breathing and the weaker heartbeat beneath it and uses both to authenticate them (Li et al. 2026). CSI needs support from the receiver's hardware and driver. Beamforming feedback offers a related signal that a passive sniffer can see: a Wi-Fi 5 or Wi-Fi 6 client computes a compressed representation of the channel from the AP's sounding and sends it back as part of normal communication. BFMSense showed that this beamforming feedback matrix is a practical sensing signal and used it to track breathing and walking (Yi et al. 2024). BFMScan then derived the subspace structure of compressed BFM and recovered angle-resolved profiles from a single commodity device pair (Li et al. 2026).

This project takes one modest step along that path: capture BFM from my own phone, label it, and train a model to recognize something physical. The task is binary: is a nearby door open or closed? The hypothesis is that the door changes the multipath between the AP and the phone and so shifts the reported angles. A fair test must separate that effect from phone traffic, device placement, and capture time. Contributions: (i) a working passive capture and decoding setup for VHT BFM on an Intel AX211; (ii) 10 labeled captures and a released derived dataset; (iii) a session-held-out, different-day evaluation with a confusion matrix; (iv) an explicit account of where the result fails.

## 2. Background and Related Work

CSI is estimated by the receiver for every packet and varies with the environment; 2FiA demonstrates its sensitivity to biometric signals. BFM differs in that the beamformee compresses its channel estimate into Givens-rotation angles, φ and ψ, one pair per subcarrier group, and transmits them in an action frame. Because the frame is sent in the clear, a monitor-mode sniffer can capture it without special firmware. BFMSense related BFM to CSI and demonstrated sensing on commodity Wi-Fi, and BFMScan built an angle-resolved reconstruction pipeline and an evaluation methodology for BFM sensing. We use Wireshark's VHT compressed-beamforming dissector to extract per-tone angles and test a deliberately simple classifier so that the evaluation, not the model, is the focus.

## 3. Data Collection

### 3.1 Equipment and setup

The sniffer is an Ubuntu laptop with an Intel AX211 Wi-Fi 6E adapter (`iwlwifi`). Converting the station interface to monitor mode in place did not deliver frames reliably, so we create a separate virtual monitor interface, `mon0`, on the same PHY. The beamformee is the author's own Apple iPhone; the AP is a Ruckus unit in the author's apartment. All reports analyzed here were sent by the author's own device. The 23 November captures used channel 44 (5220 MHz) with an 80 MHz monitor channel centered at 5210 MHz. For the 24 November captures the phone was on channel 64 (5320 MHz), with the 80 MHz monitor channel centered at 5290 MHz. The monitor's tuned width and the bandwidth indicated inside each report are different quantities: nearly all phone reports carry 108 tone entries (40 MHz VHT feedback) and one carried 52, so report width is stored per report. Raw packet captures can contain other residents' traffic and are not released; only the phone's decoded reports are published, without MAC addresses.

### 3.2 Sessions and labels

| Capture | Label | Reports (after 5 s transition margin) |
|---|---|---:|
| 23 Nov, session 2 | closed→open at 65 s | 648 |
| 23 Nov, session 3 | open→closed at 83 s | 1,636 |
| 23 Nov, env1 open / closed | 5 min each | 1,504 / 3,183 |
| 23 Nov, env2 open / closed | 5 min each | 2,303 / 2,090 |
| 24 Nov, pair 1 open / closed (held out) | 5 min each | 2,577 / 3,106 |
| 24 Nov, pair 2 open / closed (held out) | 5 min each | 2,341 / 2,770 |

Labels after each transition in sessions 2 and 3 assume no further unreported change. A third 12-minute session has only a point note ("closed at 45 s") that does not define an interval, so its 916 reports are unlabeled and excluded from every model. Labels come from the author's notes and file names. In the first 23 November pair (env1) the open and closed captures used different AP radios, and in all single-state captures the door state is perfectly correlated with the capture file.

## 4. Method

**Decoding.** The extractor selects VHT compressed beamforming reports by frame type and by locally supplied phone-transmitter and AP-receiver addresses, parses each report's subcarrier indices, φ11 and ψ21 codes, and maps them to angles (φ = 2π(c+½)/64, ψ = (π/2)(c+½)/16). Addresses serve only as local filters.

**Windows and features.** Reports are grouped into non-overlapping 30 s windows within each capture. For each report we compute, separately over the lower and upper half of the tone sequence, the circular mean of φ (mean sin and mean cos) and the mean and standard deviation of ψ. A window's features are the mean and standard deviation of these per-report values (8 per-report quantities → 16 window features, standardized with training statistics only). Windows with fewer than five reports or under 80% label purity are dropped, leaving 114 windows.

**Classifier and splits.** A standardized nearest-centroid classifier: one centroid per class in the standardized feature space, each test window assigned to the nearest. Splits are always by whole capture. The reported evaluation trains on all 75 windows from 23 November and tests on all 39 windows from the four 24 November captures.

## 5. Evaluation

### 5.1 Different-day holdout

The training set has 39 closed and 36 open windows; the test set has 20 closed and 19 open. The classifier made no errors: 39 of 39 windows correct (100.0%). Confusion matrix (rows actual, columns predicted): closed [20, 0], open [0, 19]. With 39 test windows the two-sided 95% Clopper–Pearson lower bound is about 91%, and the windows come from four captures, so they are not independent samples.

![Confusion matrix](arxiv/figures/confusion_holdout.pdf)

### 5.2 Where it fails

- **Reverse direction.** Training on the four 24 November captures (39 windows) and testing on all 23 November windows (75) gives 70.7%: 19 of 39 closed windows correct (20 called open) and 34 of 36 open correct. (`data/derived/reverse_day_holdout.json`)
- **Leave one capture out.** Holding out each of the ten labeled captures in turn gives a mean fold accuracy of 38.6%, ranging from 0% to 100%. Nearly every fold contains one class. The 24 November pair-2 open capture scores 0% even with its closed counterpart and every other capture in training. (`data/derived/final_loso.json`)
- **Same-AP-radio training.** Training only on the two 23 November env2 captures (one AP radio for both states) and testing on the other eight captures gives 54.3%: 18 of 49 closed and 33 of 45 open windows correct. (`data/derived/env2_train_only_diagnostic.json`)

![Leave-one-capture-out accuracy](arxiv/figures/loso_accuracy.pdf)

![Phi heatmaps, 24 Nov pair 2](arxiv/figures/phi_heatmaps.pdf)

The heatmaps are descriptive only; the two states are separate files, so differences cannot be attributed to the door alone.

## 6. Discussion and Limitations

BFM from a commodity phone is clearly capturable and decodable, and a simple model separates open from closed on one different-day split, but the evidence does not yet show a door signature. (1) Every held-out capture contains a single state, so time, traffic intensity, phone placement, and unrecorded changes can all correlate with the label; the only within-capture transitions are in two 23 November sessions, with assumed post-transition labels. (2) One iPhone, one Ruckus AP, one apartment. The 24 November captures also used a different channel (64 versus 44), so the forward result crosses an RF-configuration change that is not controlled for. (3) The reverse-direction and leave-one-capture-out results show high sensitivity to the training set. (4) Report rates vary with traffic and sounding behavior (roughly 1 to 10 reports/s across captures), and the classifier ignores timing. A stronger follow-up would alternate door states within each capture with logged transitions, repeat the protocol over more days and radios, and evaluate on a balanced held-out day with confidence intervals.

## 7. Conclusion

We captured and decoded VHT compressed beamforming feedback from the author's iPhone with an Intel AX211 and used it to classify door state. A nearest-centroid model trained on 23 November and tested on 24 November was perfect on 39 windows, but reversing the split, leaving out single captures, and restricting training to one AP radio all degrade it sharply. The pipeline works and the result is promising but unproven. Code, labeled derived data, scripts, and evaluation outputs are in the project repository.

## References

Li, Bofan, Zhankai Ye, Weikuan Yu, Yongning Tang, and Xin Liu. 2026. "2FiA: Towards WiFi Sensing-Based Authentication with Unique Biometrics." *2026 IEEE Symposium on Security and Privacy (SP)*, 1618–1634. doi:10.1109/SP63933.2026.00087.

Yi, Enze, Dan Wu, Jie Xiong, Fusang Zhang, Kai Niu, Wenwei Li, and Daqing Zhang. 2024. "BFMSense: WiFi Sensing Using Beamforming Feedback Matrix." *NSDI 24*, 1697–1712.

Li, Bofan, Zhuoyuan Liu, Zhankai Ye, Weikuan Yu, and Xin Liu. 2026. "BFMScan: Enabling Explicit Angle-Resolved Sensing via Beamforming Feedback Matrix." *Proc. ACM IMWUT* 10(3), Article 122. doi:10.1145/3832009.
