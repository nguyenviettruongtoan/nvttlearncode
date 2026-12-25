<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="Nguyen Viet Truong Toan — Data Science Engineer" src="./assets/hero-dark.svg" width="100%" />
  </picture>
</div>

<p align="center">
  <a href="mailto:nvtt12092005@gmail.com">
    <img src="https://img.shields.io/badge/Email-nvtt12092005%40gmail.com-0F172A?style=for-the-badge&logo=gmail&logoColor=38BDF8" alt="Email" />
  </a>
  <a href="https://www.kaggle.com/nvttlearncode">
    <img src="https://img.shields.io/badge/Kaggle-nvttlearncode-0F172A?style=for-the-badge&logo=kaggle&logoColor=20BEFF" alt="Kaggle" />
  </a>
  <a href="tel:+84356082189">
    <img src="https://img.shields.io/badge/Phone_%2F_Zalo-%2B84_356_082_189-0F172A?style=for-the-badge&logo=whatsapp&logoColor=2DD4BF" alt="Phone" />
  </a>
  <img src="https://img.shields.io/badge/Location-Ho_Chi_Minh_City%2C_VN-0F172A?style=for-the-badge&logo=googlemaps&logoColor=818CF8" alt="Location" />
  <img src="https://img.shields.io/badge/HUIT-B.S._Completed_%E2%86%92_B.Eng._Data_Science-0F172A?style=for-the-badge&logo=academia&logoColor=38BDF8" alt="HUIT Education" />
</p>

---

### About Me

I am **Nguyễn Viết Trường Toàn**, a **Data Science Engineer** who has completed the **Bachelor of Science in Data Science** and is currently pursuing the **Engineer's Degree (B.Eng.) in Data Science** at **Ho Chi Minh City University of Industry and Trade (HUIT)**.

My work sits at the intersection of **Quantitative Machine Learning**, **Statistical & Causal Inference**, and **High-Performance Systems Engineering (C++17 + PyTorch)**. Rather than stopping at notebook prototypes, I build **end-to-end, leakage-audited, CI-verified systems**—backed by mathematical proofs, reproducible empirical benchmarks, interactive dashboards, and compiled C++17 execution cores.

- **Current Focus:** Quantitative risk & market microstructure modeling, causal & graph machine learning (GNNs), on-chain AML / DeFi security research, and Vietnamese LLM alignment & computer vision.
- **Engineering Standard:** Strict chronological validation (zero data leakage), multi-seed confidence intervals, automated pytest & GitHub Actions CI, Dockerized reproducibility, and honest reporting of trade-offs.
- **Availability:** Open to **Data Scientist**, **Machine Learning Engineer**, **Quantitative Researcher / Developer**, and **AI Research Engineer** roles (Full-time / Internship / Research Collaboration).

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/pillars-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/pillars-light.svg" />
    <img alt="Core Engineering Pillars" src="./assets/pillars-dark.svg" width="100%" />
  </picture>
</div>

---

### Selected Flagship Projects

> Every flagship project below includes a full technical report (`PAPER.md`), automated CI test suite, reproducible pipelines, and verified real/simulated benchmarks.

#### 1. Quantitative Finance, Energy Markets & Risk

| Project | Core Engineering & Verified Empirical Highlights | Stack |
|---|---|---|
| [**nodal-grid-scopf-lmp**](https://github.com/nvttlearncode/nodal-grid-scopf-lmp) | Two-settlement **Stochastic N-1 CVaR SC-OPF** on IEEE 30–300 bus grids with **C++17 PTDF/LODF/ADMM** (`1.41B checks/s`, `91.4×` speedup), nodal LMP decomposition, BESS arbitrage, and **0.0% FTR revenue inadequacy**. | `C++17` `pybind11` `CVaR SC-OPF` `Energy Markets` `OR` |
| [**conformal-risk-credit-engine**](https://github.com/nvttlearncode/conformal-risk-credit-engine) | Distribution-free **Conformal Risk Control** for credit stress testing under **delayed default labels**, **Fairness-constrained RAROC optimization**, and **Basel III IRB** capital allocation. | `Python` `Conformal ML` `Basel III` `SciPy` `Plotly` |
| [**mev-defi-amm-simulator**](https://github.com/nvttlearncode/mev-defi-amm-simulator) | Concentrated-liquidity **Uniswap v3 AMM**, cross-protocol liquidation cascades, and **MEV dynamic fee mechanism design** with reproducible Python simulation and interactive analytics. | `Python` `DeFi/AMM` `Mechanism Design` `Plotly` `CI` |
| [**neural-sde-rough-vol-derivatives-engine**](https://github.com/nvttlearncode/neural-sde-rough-vol-derivatives-engine) | **C++17 + PyTorch** derivatives lab covering rough volatility (**rBergomi**), **COS Fourier pricing**, **Neural SDE** surface calibration, and **Deep Hedging** under transaction costs. | `C++17` `pybind11` `PyTorch` `Neural SDE` `Quant` |
| [**lob-hawkes-rl-marketmaker**](https://github.com/nvttlearncode/lob-hawkes-rl-marketmaker) | **C++17 L3 Limit Order Book** (`3.47M events/s`, Fenwick Tree queue tracking), 6-channel **Hawkes MLE** calibration, and **CVaR-constrained Safe-PPO** vs Avellaneda-Stoikov / GLT across latency regimes (`0–50 ms`). | `C++17` `pybind11` `PyTorch` `Safe-RL` `Hawkes` |
| [**federated-dp-financial-fraud-system**](https://github.com/nvttlearncode/federated-dp-financial-fraud-system) | Cross-bank anti-money laundering with **Federated GraphSAGE**, **Differential Privacy (DP-SGD)**, **Secure Aggregation**, and **Byzantine-resilient** robust aggregators. | `PyTorch` `GNN` `Federated Learning` `DP` `AML` |

#### 2. Causal ML, Mechanism Design, Vietnamese NLP & Computer Vision

| Project | Core Engineering & Verified Empirical Highlights | Stack |
|---|---|---|
| [**combinatorial-spectrum-auction-marl**](https://github.com/nvttlearncode/combinatorial-spectrum-auction-marl) | **Equivariant PyTorch RegretNet** (`0.0` IR violation, `+2.8–3.8%` revenue over VCG/Core), 3-stage **CCA**, exact Cutting-Plane **Core-Selecting** (`0.0%` shill gain across 450 runs), and **PPO/EXP3 MARL** strategic bidders. | `PyTorch` `RegretNet` `MARL` `Mechanism Design` `MILP` |
| [**causal-macro-abm-lab**](https://github.com/nvttlearncode/causal-macro-abm-lab) | Stock-Flow Consistent **Macroeconomic ABM** (2,000 households, 200 firms, interbank contagion) benchmarking **6 Causal ML families** (Linear/Nonlinear DML, SDID, Honest Causal Forest, DR-Learner, LP-IV, PCMCI) over 72 Monte Carlo panels. | `Python` `Causal ML` `ABM` `Econometrics` `SLSQP` |
| [**supplychain-gnn-stochastic-opt**](https://github.com/nvttlearncode/supplychain-gnn-stochastic-opt) | Four-echelon supply chain digital twin combining **PyTorch spatio-temporal GNN** demand forecasting with exact **Benders decomposition** and two-stage **Wasserstein DRO**. | `PyTorch` `GNN` `Benders` `DRO` `OR` |
| [**ViPROBE-Vietnamese-LLM-Stereotype**](https://github.com/nvttlearncode/ViPROBE-Vietnamese-LLM-Stereotype) | Research benchmark (*"Profile or Prior?"*) for **measuring and mitigating stereotype reliance** in personalized Vietnamese Large Language Models. | `LLM` `NLP` `Bias Mitigation` `Benchmark` |
| [**Vietnamese-Medical-FakeNews-LLM**](https://github.com/nvttlearncode/Vietnamese-Medical-FakeNews-LLM) | Vietnamese healthcare misinformation detection: rigorous **10-model benchmark** and parameter-efficient **QLoRA fine-tuning of Qwen**. | `Qwen` `QLoRA` `Transformers` `PyTorch` |
| [**UMKV-S-v4-LandCover-Segmentation**](https://github.com/nvttlearncode/UMKV-S-v4-LandCover-Segmentation) | Agricultural remote-sensing semantic segmentation fusing **U-Net**, **Kolmogorov-Arnold Networks (KAN)**, and **Mamba** state-space blocks. | `PyTorch` `KAN` `Mamba` `Computer Vision` |
| [**KLTN-StudentLife-Stress**](https://github.com/nvttlearncode/KLTN-StudentLife-Stress) | **Bachelor's Graduation Thesis (HUIT):** Long-horizon student stress forecasting from passive smartphone sensor streams (StudentLife dataset) with ML baselines & metaheuristic optimization. | `Python` `Time Series` `Sensors` `ML` |

#### 3. High-Performance C++17 Core Systems & Applied Data Products

| Project | Core Engineering & Verified Empirical Highlights | Stack |
|---|---|---|
| [**combinatorial-core-auction-engine**](https://github.com/nvttlearncode/combinatorial-core-auction-engine) | **1,100-line C++17 Branch-and-Bound WDP solver** (`639.9×` vs HiGHS, `629.6×` vs Python BnB, Sinha–Zoltners MCKP LP bounds), **Core-Selecting** constraint generation, and exact DSIC **Roberts Learned AMA** (`0.000%` regret). | `C++17` `pybind11` `Branch-and-Bound` `Game Theory` `OR` |
| [**vector-sql-hybrid-olap-engine**](https://github.com/nvttlearncode/vector-sql-hybrid-olap-engine) | From-scratch **C++17 vectorized columnar SQL/OLAP engine** (`25× faster than SQLite` on analytical scans) with **Learned Indexes** and **autoregressive cardinality estimation**. | `C++17` `pybind11` `OLAP` `Learned Index` `SQL` |
| [**dengue-triage-vn**](https://github.com/nvttlearncode/dengue-triage-vn) | Provincial dengue outbreak forecasting & constrained resource prioritization across Vietnam using OpenDengue data with an interactive **Streamlit** triage interface. | `Python` `Forecasting` `OpenDengue` `Streamlit` |
| [**safe-longtail**](https://github.com/nvttlearncode/safe-longtail) | Long-tail book recommender (`goodbooks-10k`) enforcing **subgroup quality-degradation guarantees** via a production-ready **FastAPI** service. | `Python` `RecSys` `FastAPI` `Fairness` |
| [**ViCaptioner-Vietnamese-Image-Captioning**](https://github.com/nvttlearncode/ViCaptioner-Vietnamese-Image-Captioning) | End-to-end Vietnamese image captioning combining **ViT-B/16** and **BARTpho-word** with training/evaluation notebooks and a **Streamlit** demo. | `ViT` `BARTpho` `PyTorch` `Streamlit` |
| [**dia-chi-34**](https://github.com/nvttlearncode/dia-chi-34) | Typo-tolerant Vietnamese administrative address resolver mapping legacy 63-province records to the updated **34-province** schema with ambiguity diagnostics. | `Python` `NLP` `Entity Resolution` `CLI` |

---

### Technical Stack

| Domain | Technologies & Methods |
|---|---|
| **Languages & Core** | ![Python](https://img.shields.io/badge/Python-1E293B?style=flat-square&logo=python&logoColor=38BDF8) ![C++17](https://img.shields.io/badge/C%2B%2B17-1E293B?style=flat-square&logo=cplusplus&logoColor=38BDF8) ![SQL](https://img.shields.io/badge/SQL-1E293B?style=flat-square&logo=postgresql&logoColor=2DD4BF) ![JavaScript](https://img.shields.io/badge/JavaScript-1E293B?style=flat-square&logo=javascript&logoColor=FACC15) ![Java](https://img.shields.io/badge/Java_11-1E293B?style=flat-square&logo=openjdk&logoColor=F97316) ![Solidity](https://img.shields.io/badge/Solidity-1E293B?style=flat-square&logo=solidity&logoColor=CBD5E1) |
| **Deep Learning & Graph AI** | ![PyTorch](https://img.shields.io/badge/PyTorch-1E293B?style=flat-square&logo=pytorch&logoColor=F97316) ![PyG](https://img.shields.io/badge/PyTorch_Geometric-1E293B?style=flat-square&logo=pyg&logoColor=38BDF8) ![HuggingFace](https://img.shields.io/badge/Hugging_Face_/_QLoRA-1E293B?style=flat-square&logo=huggingface&logoColor=FACC15) ![XGBoost](https://img.shields.io/badge/XGBoost_/_LightGBM-1E293B?style=flat-square&logo=scikitlearn&logoColor=2DD4BF) ![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-1E293B?style=flat-square&logo=scikitlearn&logoColor=38BDF8) |
| **Quant, Causal & Optimization** | ![Conformal](https://img.shields.io/badge/Conformal_Prediction-0F172A?style=flat-square&color=0F172A) ![CausalML](https://img.shields.io/badge/Causal_ML_(DML_/_SDID_/_Forest)-0F172A?style=flat-square&color=0F172A) ![DRO](https://img.shields.io/badge/Benders_&_Wasserstein_DRO-0F172A?style=flat-square&color=0F172A) ![Stochastic](https://img.shields.io/badge/Neural_SDE_/_Hawkes_/_Safe--RL-0F172A?style=flat-square&color=0F172A) |
| **Data, Serving & MLOps** | ![DuckDB](https://img.shields.io/badge/DuckDB-1E293B?style=flat-square&logo=duckdb&logoColor=FACC15) ![FastAPI](https://img.shields.io/badge/FastAPI-1E293B?style=flat-square&logo=fastapi&logoColor=2DD4BF) ![Streamlit](https://img.shields.io/badge/Streamlit_/_Gradio-1E293B?style=flat-square&logo=streamlit&logoColor=F43F5E) ![Docker](https://img.shields.io/badge/Docker-1E293B?style=flat-square&logo=docker&logoColor=38BDF8) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions_CI-1E293B?style=flat-square&logo=githubactions&logoColor=818CF8) ![Plotly](https://img.shields.io/badge/Plotly-1E293B?style=flat-square&logo=plotly&logoColor=818CF8) |

---

### Education & Academic Trajectory

- **Ho Chi Minh City University of Industry and Trade (HUIT)** — *Ho Chi Minh City, Vietnam*
  - **Engineer's Degree (B.Eng.) in Data Science** *(In Progress)* — Advanced focus on Deep Learning, Graph Neural Networks, Blockchain & On-Chain Financial Risk Analytics, and Production ML Systems.
  - **Bachelor of Science (B.S.) in Data Science** *(Completed)* — Graduation Thesis: [*Long-term Stress Prediction from StudentLife Passive Sensor Data*](https://github.com/nvttlearncode/KLTN-StudentLife-Stress).

---

### Live Portfolio Analytics

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/metrics-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/metrics-light.svg" />
    <img alt="GitHub Portfolio Analytics" src="./assets/metrics-dark.svg" width="100%" />
  </picture>
</div>

---

### Contact & Collaboration

- **Email:** [nvtt12092005@gmail.com](mailto:nvtt12092005@gmail.com)
- **Phone / Zalo:** `(+84) 356 082 189`
- **GitHub:** [github.com/nvttlearncode](https://github.com/nvttlearncode)
- **Kaggle:** [kaggle.com/nvttlearncode](https://www.kaggle.com/nvttlearncode)
- **Location:** Ho Chi Minh City, Vietnam *(Open to On-site, Hybrid, and Remote opportunities)*

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
    <img alt="Footer" src="./assets/footer-dark.svg" width="100%" />
  </picture>
</div>
