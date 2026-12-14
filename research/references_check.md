# Reference check (paper 2)

Checked 2026-12-07 against primary sources: Crossref DOI metadata (api.crossref.org, publisher-deposited), doi.org, arXiv abstract pages, Cambridge Core, PMC full text, NeurIPS proceedings, RSS proceedings, Google Patents, NTIS, PolyU institutional repository, GitHub. MDPI and ScienceDirect returned 403 to the fetcher, so their records come from Crossref, PMC, and author repositories.

Status key: OK = draft right. Corrected = draft had an error or a gap. Partial = exists, but some fields could not be checked against a primary source.

---

## 1. Sage and Husa 1969 (Partial)
A. P. Sage and G. W. Husa, "Adaptive filtering with unknown prior statistics," in *Proc. Joint Automatic Control Conf. (JACC)*, Boulder, CO, USA, 1969, pp. 760-769.
- What checked out: the authors, title and year, from the NTIS record AD703954 (Southern Methodist Univ., Dallas, 1969, 12 pp., contract F44620-68-C-0023). The paper has no DOI.
- What did not: the JACC proceedings are not online, so pp. 760-769 and the Boulder venue come only from citing papers. Citing papers also disagree on the location.
- Do not confuse it with a different paper by the same authors: "Algorithms for sequential adaptive estimation of prior statistics," *Proc. IEEE Symp. Adaptive Processes (8th) Decision and Control*, 1969, p. 61, doi: 10.1109/SAP.1969.269927.
- Sources: https://ntrl.ntis.gov/NTRL/dashboard/searchResults/titleDetail/AD703954.xhtml ; https://api.crossref.org/works/10.1109/SAP.1969.269927

## 2. Mohamed and Schwarz 1999 (OK)
A. H. Mohamed and K. P. Schwarz, "Adaptive Kalman filtering for INS/GPS," *J. Geodesy*, vol. 73, no. 4, pp. 193-203, 1999, doi: 10.1007/s001900050236.
- Source: https://api.crossref.org/works/10.1007/s001900050236

## 3. Mehra 1970 and 1972 (OK)
R. K. Mehra, "On the identification of variances and adaptive Kalman filtering," *IEEE Trans. Autom. Control*, vol. AC-15, no. 2, pp. 175-184, Apr. 1970, doi: 10.1109/TAC.1970.1099422.
R. K. Mehra, "Approaches to adaptive filtering," *IEEE Trans. Autom. Control*, vol. AC-17, no. 5, pp. 693-698, Oct. 1972, doi: 10.1109/TAC.1972.1100100.
- Sources: https://api.crossref.org/works/10.1109/TAC.1970.1099422 ; https://api.crossref.org/works/10.1109/TAC.1972.1100100

## 4. Odelson, Rajamani and Rawlings 2006 (OK)
B. J. Odelson, M. R. Rajamani, and J. B. Rawlings, "A new autocovariance least-squares method for estimating noise covariances," *Automatica*, vol. 42, no. 2, pp. 303-308, 2006, doi: 10.1016/j.automatica.2005.09.006.
- Source: https://api.crossref.org/works/10.1016/j.automatica.2005.09.006

## 5. Abbeel et al. 2005 (OK, DOI added)
P. Abbeel, A. Coates, M. Montemerlo, A. Y. Ng, and S. Thrun, "Discriminative training of Kalman filters," in *Proc. Robotics: Science and Systems (RSS I)*, Cambridge, MA, USA, Jun. 2005, doi: 10.15607/RSS.2005.I.038.
- The RSS site lists no page numbers.
- What the paper does: it learns both noise covariances of an EKF; note that the paper writes R for process noise and Q for measurement noise. Its discriminative criteria (residual prediction error, prediction likelihood) score the filter against reference readings y_t from a high-end GPS receiver, so they need ground truth, though only for part of the state. The paper also offers a measurement-likelihood criterion that needs no ground truth, as a baseline. Parameters are fitted by optimisation (Nelder-Mead was used).
- Sources: https://www.roboticsproceedings.org/rss01/p38.html (full text: p38.pdf)

## 6. Blom and Bar-Shalom 1988 (OK)
H. A. P. Blom and Y. Bar-Shalom, "The interacting multiple model algorithm for systems with Markovian switching coefficients," *IEEE Trans. Autom. Control*, vol. 33, no. 8, pp. 780-783, Aug. 1988, doi: 10.1109/9.1299.
- Source: https://api.crossref.org/works/10.1109/9.1299

## 7. Zhang and Hsu (Corrected: cite the journal version)
Conference version: G. Zhang and L.-T. Hsu, "Adaptive GNSS/INS integration based on supervised machine learning approach," in *Proc. Int. Symp. GNSS (ISGNSS 2017)*, Hong Kong, Dec. 2017.
- The title ends in "...learning approach". The venue is the International Symposium on GNSS, not ION GNSS+. It has no DOI or page range (PolyU handle http://hdl.handle.net/10397/77104).

Citable journal version: G. Zhang and L.-T. Hsu, "Intelligent GNSS/INS integrated navigation system for a commercial UAV flight control system," *Aerosp. Sci. Technol.*, vol. 80, pp. 368-380, Sep. 2018, doi: 10.1016/j.ast.2018.07.026.

What the papers do:
- They classify GNSS quality from the receiver features in the Pixhawk GNSS log: fix mode, EPH/EPV (receiver horizontal and vertical accuracy estimates), number of satellites, noise and jamming indicators, plus position and velocity. PCA selects the features.
- The classifier is a random forest (a decision tree is also tried), with fuzzy-logic smoothing. It sorts epochs into 4 classes: Health, Slightly shift, Inaccurate, Danger.
- They adapt **R** (the GNSS position and velocity noise) by class. Q is fixed from Allan variance.
- The class labels come from positioning error against ground truth, so training needs ground truth.
- Correction to the draft's description: C/N0 and PDOP are **not** used explicitly (the conference full text was checked). The satellite count is used.
- Sources: https://research.polyu.edu.hk/en/publications/adaptive-gnssins-integration-based-on-supervised-machine-learning/ ; https://ira.lib.polyu.edu.hk/handle/10397/80398 ; https://api.crossref.org/works/10.1016/j.ast.2018.07.026

## 8. Wang et al. 2025 (OK; the draft's description of the method needs fixing)
J. Wang, R. Li, R. Tu, G. Zhang, J. Hong, and F. Li, "RBF neural network-aided robust adaptive GNSS/INS integrated navigation algorithm in urban environments," *Sensors*, vol. 25, no. 23, Art. no. 7286, 2025, doi: 10.3390/s25237286.
- Full first names: Jin Wang, Ruoyi Li, Rui Tu, Guangxin Zhang, Ju Hong, Fangxin Li.
- What the paper does: the **RBF network does not adapt R**. It takes position increments from the integrated solution (INS mechanization during outages) as input. It is trained to predict GNSS position increments, which stand in for GNSS fixes during outages.
- The R adaptation is done by the RAKF, not the RBF network. It scales R by GNSS quality indicators (PDOP, number of satellites, solution quality factor), then applies IGG-III robust weights and an adaptive factor.
- Sources: https://api.crossref.org/works/10.3390/s25237286 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12694146/

## 9. Wang et al. 2018, J. Navigation (Corrected: authors and DOI added)
L. Wang, K. Zhi, B. Li, and Y. Zhang, "Dynamically adjusting filter gain method for suppressing GNSS observation outliers in integrated navigation," *J. Navig.*, vol. 71, no. 6, pp. 1396-1412, Nov. 2018, doi: 10.1017/S0373463318000334.
- Full first names: Lihui Wang, Kangyi Zhi, Bin Li, Yuexin Zhang.
- What the paper does: a chi-square test on the innovation flags an outlier, and a scale factor then lowers the gain for it.
- Source: https://www.cambridge.org/core/product/identifier/S0373463318000334/type/journal_article

## 10. Dong et al. 2020 (OK, full author list)
Y. Dong, D. Wang, L. Zhang, Q. Li, and J. Wu, "Tightly coupled GNSS/INS integration with robust sequential Kalman filter for accurate vehicular navigation," *Sensors*, vol. 20, no. 2, Art. no. 561, 2020, doi: 10.3390/s20020561.
- Full first names: Yi Dong, Dingjie Wang, Liang Zhang, Qingsong Li, Jie Wu.
- Source: https://api.crossref.org/works/10.3390/s20020561

## 11. US Patent 9,593,952 (OK; the draft's description is incomplete)
C. Goodall and N. El-Sheimy, "System and method for intelligent tuning of Kalman filters for INS/GPS navigation applications," U.S. Patent 9 593 952 B2, Mar. 14, 2017.
- Assignee: Trusted Positioning Inc. The application (US 12/246,126) was filed Oct. 6, 2008, with priority from Oct. 4, 2007. It was published before grant as US 2009/0132164 A1.
- The only inventors are Goodall and El-Sheimy.
- What the patent does: yes, it tunes with simulated outages. The independent claims cover reinforcement-learning tuning of the integration filter's parameters. The dependent claims (9, 12, 24, 34, 37) add simulated GNSS outages: re-processing data with outages put in on purpose and comparing the result to a reference solution. The performance measure combines the mean drift during outages (D) with consistency (D - P).
- Source: https://patents.google.com/patent/US9593952B2/en

## 12. Chen et al., Bayesian-optimization tuning (OK)
Z. Chen, N. Ahmed, S. Julier, and C. Heckman, "Kalman filter tuning with Bayesian optimization," arXiv:1912.08601, Dec. 2019.
- arXiv only; no journal ref is listed.
- What the paper does: it minimises a cost built on **NIS** (normalised innovation squared) and states that ground-truth states are not needed. So yes, it is a ground-truth-free tuning method.

Z. Chen, C. Heckman, S. Julier, and N. Ahmed, "Weak in the NEES?: Auto-tuning Kalman filters with Bayesian optimization," in *Proc. 21st Int. Conf. Inf. Fusion (FUSION)*, Cambridge, U.K., Jul. 2018, pp. 1072-1079, doi: 10.23919/ICIF.2018.8454982 (also arXiv:1807.08855).
- What the paper does: it uses NEES when ground truth is available and NIS when only sensor data is.
- Sources: https://arxiv.org/abs/1912.08601 ; https://arxiv.org/abs/1807.08855 ; https://api.crossref.org/works?query.bibliographic=Weak+in+the+NEES

## 13. Saketos and Xiao 2026, "Kalman Evolve" (OK, it exists)
V. Saketos and M. Xiao, "The Kalman Evolve: Closing the gap in Kalman filtering via interpretable algorithm discovery," arXiv:2605.26830, May 2026.
- The authors are Vasileios Saketos and Ming Xiao (KTH). There is one version (26 May 2026) and no journal ref.
- What the paper does: an LLM-guided search jointly optimises the noise parameters (Q/R) **and** the structure of the update. It produces interpretable, non-affine changes to the Kalman update that keep its recursive form.
- It is tested on synthetic tasks and on Doppler-radar, LiDAR-localisation and pedestrian-tracking tasks, not GNSS/INS. The abstract reports up to 12% lower RMSE than baselines including the Optimized Kalman Filter (OKF).
- Source: https://arxiv.org/abs/2605.26830

## 14. Saketos et al. (Corrected: a published version exists)
V. Saketos, S. Kaltenbach, S. Litvinov, and P. Koumoutsakos, "Data-driven discovery of interpretable Kalman filter variants through large language models and genetic programming," in *Applications of Evolutionary Computation* (Lecture Notes in Computer Science). Cham, Switzerland: Springer, 2026, pp. 200-216, doi: 10.1007/978-3-032-23607-4_13. Also arXiv:2508.11703.
- The authors and title are right. Cite the published LNCS (EvoApplications 2026) version.
- Sources: https://arxiv.org/abs/2508.11703 ; https://api.crossref.org/works/10.1007/978-3-032-23607-4_13

## 15. Yang et al. 2024 (OK)
C. Yang, X. Wang, Y. Lu, H. Liu, Q. V. Le, D. Zhou, and X. Chen, "Large language models as optimizers," in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2024. arXiv:2309.03409.
- Source: https://arxiv.org/abs/2309.03409 (the comments field says "ICLR 2024")

## 16. Mirjalili et al. 2014 (OK)
S. Mirjalili, S. M. Mirjalili, and A. Lewis, "Grey wolf optimizer," *Adv. Eng. Softw.*, vol. 69, pp. 46-61, Mar. 2014, doi: 10.1016/j.advengsoft.2013.12.007.
- Source: https://api.crossref.org/works/10.1016/j.advengsoft.2013.12.007

## 17. Revach et al. 2022 (OK)
G. Revach, N. Shlezinger, X. Ni, A. L. Escoriza, R. J. G. van Sloun, and Y. C. Eldar, "KalmanNet: Neural network aided Kalman filtering for partially known dynamics," *IEEE Trans. Signal Process.*, vol. 70, pp. 1532-1547, 2022, doi: 10.1109/TSP.2022.3158588.
- Source: https://api.crossref.org/works/10.1109/TSP.2022.3158588

## 18. Brossard et al. 2020 (OK)
M. Brossard, A. Barrau, and S. Bonnabel, "AI-IMU dead-reckoning," *IEEE Trans. Intell. Veh.*, vol. 5, no. 4, pp. 585-595, Dec. 2020, doi: 10.1109/TIV.2020.2980758.
- Source: https://api.crossref.org/works/10.1109/TIV.2020.2980758

## 19. Gao et al. 2020, RL-AKF (Corrected: title and authors filled in)
X. Gao, H. Luo, B. Ning, F. Zhao, L. Bao, Y. Gong, Y. Xiao, and J. Jiang, "RL-AKF: An adaptive Kalman filter navigation algorithm based on reinforcement learning for ground vehicles," *Remote Sens.*, vol. 12, no. 11, Art. no. 1704, 2020, doi: 10.3390/rs12111704.
- What the paper does: the RL agent (DDPG, continuous actions) adapts **Q only** (process noise); it does not adapt R. The reward is the negative of the current positioning error, so training needs a reference trajectory.
- Source: https://api.crossref.org/works/10.3390/rs12111704 (the abstract is in the Crossref record)

## 20. Snoek et al. 2012 (OK, but pages could not be checked)
J. Snoek, H. Larochelle, and R. P. Adams, "Practical Bayesian optimization of machine learning algorithms," in *Adv. Neural Inf. Process. Syst. (NIPS)*, vol. 25, 2012.
- The official NeurIPS page and BibTeX leave the pages blank. The common "pp. 2951-2959" comes from the printed Curran volume and is not confirmed here. Safer to cite without pages, or with the proceedings URL.
- Source: https://papers.nips.cc/paper_files/paper/2012/hash/05311655a15b75fab86956663e1819cd-Abstract.html

## 21. Jones et al. 1998 (OK, issue added)
D. R. Jones, M. Schonlau, and W. J. Welch, "Efficient global optimization of expensive black-box functions," *J. Global Optim.*, vol. 13, no. 4, pp. 455-492, Dec. 1998, doi: 10.1023/A:1008306431147.
- Source: https://api.crossref.org/works/10.1023/A:1008306431147

## 22. UrbanNav (OK; both versions exist)
Preferred (journal): L.-T. Hsu, F. Huang, H.-F. Ng, G. Zhang, Y. Zhong, X. Bai, and W. Wen, "Hong Kong UrbanNav: An open-source multisensory dataset for benchmarking urban navigation algorithms," *NAVIGATION: J. Inst. Navig.*, vol. 70, no. 4, Art. no. navi.602, 2023, doi: 10.33012/navi.602.

Conference: L.-T. Hsu, N. Kubo, W. Wen, W. Chen, Z. Liu, T. Suzuki, and J. Meguro, "UrbanNav: An open-sourced multisensory dataset for benchmarking positioning algorithms designed for urban areas," in *Proc. ION GNSS+ 2021*, St. Louis, MO, USA, Sep. 2021, pp. 226-256, doi: 10.33012/2021.17895.
- Source: Crossref records for both DOIs

## 23. iNav-WHU playground00 / street00 = i2Nav-Robot dataset (Corrected)
H. Tang, T. Zhang, L. Wang, X. Ding, M. Yuan, Z. Xiang, J. Chen, Y. Bian, S. Liu, Y. Wang, G. Wang, and X. Niu, "i2Nav-Robot: A large-scale indoor-outdoor robot dataset for multi-sensor fusion navigation," arXiv:2508.11485, 2025.
- Dataset page: https://github.com/i2Nav-WHU/i2Nav-Robot
- The dataset has 10 sequences: building00-02, parking00-02, playground00 and street00-02. The file names match our data: `*_ADIS16465_IMU.txt`, `*_F9P_GNSS.pos`, `*_groundtruth.nav`.
- The title changed between versions: v1 and v2 (and the README's citation) end in "...Navigation and Mapping". v3 (23 Jul 2026) ends in "...Navigation". There is no journal ref yet.
- Licence: GPLv3, academic use only.
- **Flag for README line 148:** the data was recorded on a wheeled ground robot (UGV) on the Wuhan University campus, not on cars, so "(cars; ...)" is wrong for these sequences. Call the source i2Nav-Robot rather than "iNav-WHU".
- Sources: https://arxiv.org/abs/2508.11485 ; https://github.com/i2Nav-WHU/i2Nav-Robot

## 24. Metaheuristic Q/R tuning for GNSS/INS (optional; no GWO paper verified)
- M. H. Najjarnasab and H. Salarieh, "A performance-based hybrid PSO-GA framework for optimal process noise covariance tuning in INS/GNSS integration," *Modares Mech. Eng.*, vol. 26, no. 9, pp. 697-706, 2026, doi: 10.48311/mme.2025.117363.82879.
  - What the paper does: a hybrid PSO-GA tunes 4 scalars of the continuous-time process noise Q_c. The cost is RMSE over sliding pure-INS windows, so it is outage-style and needs a reference trajectory.
- D.-J. Jwo and S.-C. Chang, "Application of optimization technique for GPS navigation Kalman filter adaptation," in *Advanced Intelligent Computing Theories and Applications* (LNCS). Berlin, Germany: Springer, 2008, pp. 227-234, doi: 10.1007/978-3-540-87442-3_29.
  - What the paper does: PSO tunes the covariance of a GPS-only Kalman filter (not GNSS/INS).
- Sources: https://mme.modares.ac.ir/article_28006.html?lang=en ; https://api.crossref.org/works/10.1007/978-3-540-87442-3_29

## 25. Dunik et al. 2017 survey (OK)
J. Duník, O. Straka, O. Kost, and J. Havlík, "Noise covariance matrices in state-space models: A survey and comparison of estimation methods—Part I," *Int. J. Adapt. Control Signal Process.*, vol. 31, no. 11, pp. 1505-1543, Nov. 2017, doi: 10.1002/acs.2783.
- Source: https://api.crossref.org/works/10.1002/acs.2783

---

## Not fully verified
- **1 (Sage and Husa):** pages 760-769 and the JACC venue come from citing papers only. NTIS confirms the authors, title and year.
- **5 (Abbeel et al.):** page numbers in the RSS I proceedings were not found.
- **7 (Zhang and Hsu, ISGNSS 2017):** exact conference dates and pages were not found. Cite the AST 2018 paper.
- **20 (Snoek et al.):** pp. 2951-2959 is not on the official NeurIPS page.
- **24:** no GWO-based GNSS/INS Q/R tuning paper was verified.
