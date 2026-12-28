# 📚 毎朝のAI論文ダイジェスト（2026-12-29）

- **選定本数**: 15本（候補総数: 高IF査読誌 54件 [RSS 19 / OpenAlex 35] / HF Daily Papers 50件 / arXiv 0件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）
- **要約言語**: 原文アブストラクト抜粋（APIキー未設定時はスキル出力時に日本語化）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🧠 LLM・推論・基盤モデル | [**Certified Monotone Set Learning via Order-Reflecting Invariant Representations**](http://jmlr.org/papers/v27/26-1461.html) | We study predictors on multisets of at most n points in [0, 1]ᵈ, ordered by injective coordinatewise matching. We ask when a fixed continuous invariant encoder guarantees that every coordinatewise nondecreasing readout respects matching and that continuous nondecreasing readou... | IF相当 5.1 (JMLR) / 統合スコア 34.3 | [本文](http://jmlr.org/papers/v27/26-1461.html) |
| 2 | 🧠 LLM・推論・基盤モデル | [**Towards a Unified Analysis of Neural Networks in Nonparametric Instrumental Variable Regression: Optimization and Generalization**](http://jmlr.org/papers/v27/25-2830.html) | We establish the first global convergence result of neural networks for two stage least squares (2SLS) approach in nonparametric instrumental variable regression (NPIV). This is achieved by adopting a lifted perspective through mean-field Langevin dynamics (MFLD), unlike stand... | IF相当 5.1 (JMLR) / 統合スコア 34.3 | [本文](http://jmlr.org/papers/v27/25-2830.html) |
| 3 | 🧠 LLM・推論・基盤モデル | [**Spectral Representation-based Reinforcement Learning**](http://jmlr.org/papers/v27/25-3174.html) | In real-world applications with large state and action spaces, reinforcement learning (RL) typically employs function approximation to represent core components like the policies, value functions, and dynamics models. Although powerful approximations such as neural networks of... | IF相当 5.1 (JMLR) / 統合スコア 34.3 | [本文](http://jmlr.org/papers/v27/25-3174.html) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Certified Monotone Set Learning via Order-Reflecting Invariant Representations**](http://jmlr.org/papers/v27/26-1461.html) | We study predictors on multisets of at most n points in [0, 1]ᵈ, ordered by injective coordinatewise matching. We ask when a fixed continuous invariant encoder guarantees that every coordinatewise nondecreasing readout respects matching and that continuous nondecreasing readou... | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-29 / JMLR | [本文](http://jmlr.org/papers/v27/26-1461.html) |
| 2 | [**Towards a Unified Analysis of Neural Networks in Nonparametric Instrumental Variable Regression: Optimization and Generalization**](http://jmlr.org/papers/v27/25-2830.html) | We establish the first global convergence result of neural networks for two stage least squares (2SLS) approach in nonparametric instrumental variable regression (NPIV). This is achieved by adopting a lifted perspective through mean-field Langevin dynamics (MFLD), unlike stand... | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-29 / JMLR | [本文](http://jmlr.org/papers/v27/25-2830.html) |
| 3 | [**Spectral Representation-based Reinforcement Learning**](http://jmlr.org/papers/v27/25-3174.html) | In real-world applications with large state and action spaces, reinforcement learning (RL) typically employs function approximation to represent core components like the policies, value functions, and dynamics models. Although powerful approximations such as neural networks of... | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-29 / JMLR | [本文](http://jmlr.org/papers/v27/25-3174.html) |
| 4 | [**One Native MLLM to Unify Streaming Spatial Reasoning and Reconstruction**](https://arxiv.org/pdf/2612.41456) | Uspace is a native multimodal large language model that unifies streaming spatial reasoning and 3D reconstruction by decoding per-frame depth and camera pose from hidden states while answering spatial questions and deciding when to respond, aided by a temporal vision encoder c... | HF Upvotes 84 / GitHub ★73 / 統合スコア 32.3 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41456)<br>[詳細](https://arxiv.org/abs/2612.41456) |
| 5 | [**Towards Knowledge Guided Pretraining Approaches for Multimodal Foundation Models: Applications in Remote Sensing**](https://dl.acm.org/doi/10.1145/3806229) | Self-supervised learning has emerged as a powerful paradigm for pretraining foundation models using large-scale data. Existing pretraining approaches predominantly rely on masked reconstruction or next-token prediction strategies, demonstrating strong performance across variou... | IF相当 5.8 (ACM Transactions on Spatial Algorithms and Systems) / 被引用 23 / 統合スコア 31.7 | 2026-12-22 / ACM Transactions on Spatial Algorithms and Systems | [本文](https://dl.acm.org/doi/10.1145/3806229)<br>[詳細](https://doi.org/10.1145/3806229) |

### 🤖 AIエージェント・コーディング・ツール活用（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Speak, Plan, Switch: A Benchmark and Interactive Agent Harness for Acting on Evolving User Intent**](https://arxiv.org/pdf/2612.37610) | Talk2Switch and SHINE let robots respond to spoken task revisions without resetting the environment, using shared scene memory and self-improvement to raise instruction and interaction success. | HF Upvotes 30 / 機関: Tsinghua-IVG / 統合スコア 28.3 | 2026-12-23 | [本文PDF](https://arxiv.org/pdf/2612.37610)<br>[詳細](https://arxiv.org/abs/2612.37610) |
| 2 | [**State in Plain Words: How Language Reshapes Work Across LLM Agent Handoffs**](https://arxiv.org/pdf/2612.40097) | LLM agents that pass work through natural-language handoffs can filter noise but also discard critical context, causing unwarranted shifts in claim status and reversals of decisions, with presentation and highlighting affecting subsequent action. | HF Upvotes 13 / 統合スコア 17.2 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.40097)<br>[詳細](https://arxiv.org/abs/2612.40097) |

### 🎨 マルチモーダル・画像・動画・音声（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Skydive Duo: Bridge, Don't Swallow -- Differentiable Latent Bridging for Drift-Free Multimodality and Full-Duplex Speech**](https://arxiv.org/pdf/2612.27098) | Bridging modalities matters. It determines how a large language model (LLM) perceives, reasons over, and acts upon continuous sensory streams without sacrificing post-trained intelligence. | HF Upvotes 13 / GitHub ★10 / 統合スコア 19.1 | 2026-12-21 | [本文PDF](https://arxiv.org/pdf/2612.27098)<br>[詳細](https://arxiv.org/abs/2612.27098) |

### ⚡ 推論最適化・ハードウェア・効率計算（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**SpikeFI: A Fault Injection Framework for Spiking Neural Networks**](https://doi.org/10.1145/3875648) | Neuromorphic computing and Spiking Neural Networks (SNNs) are gaining momentum across a range of Artificial Intelligence (AI) applications, owing to their potential for energy-efficient and high-speed computation. This advantage stems from their bio-inspired design, which emul... | IF相当 4.6 (ACM Transactions on Design Automation of Electronic Systems) / 被引用 20 / 統合スコア 29.2 | 2026-12-26 / ACM Transactions on Design Automation of Electronic Systems | [本文](https://doi.org/10.1145/3875648) |
| 2 | [**SafeJev: Toward Scalable Monitoring through Question-Conditioned Activation Monitoring**](https://arxiv.org/pdf/2612.37326) | A shared activation-based reader can score multiple safety behaviours from a frozen language model’s activations, improving knowledge-denial detection while adding modest latency and reducing off-target alarms. | HF Upvotes 8 / 機関: University of Oxford / 統合スコア 20.3 | 2026-12-22 | [本文PDF](https://arxiv.org/pdf/2612.37326)<br>[詳細](https://arxiv.org/abs/2612.37326) |
| 3 | [**NumericBridge: Mitigating Numerical Discrepancies in Existing GPU and NPU Stacks at Scale**](https://arxiv.org/pdf/2612.41334) | Moving large language models between existing GPU and NPU stacks can change their predictions and parameter updates. For AI infrastructure engineers, reproducing, diagnosing, and fixing these discrepancies across software versions can be time-consuming. | HF Upvotes 14 / GitHub ★26 / 統合スコア 20.2 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41334)<br>[詳細](https://arxiv.org/abs/2612.41334) |

### 🔬 ロボティクス・科学AI・実世界応用（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**BambooSR: Super-Resolving Dark Matter Detection with Physics-Aware Implicit Neural Representation**](https://arxiv.org/pdf/2612.31909) | Dark matter direct-detection experiments reconstruct rare particle interactions from faint optical signals. In the PandaX-4T detector, the transverse position of an interaction is encoded in a secondary-scintillation (S2) light pattern that is sparsely and irregularly sampled... | HF Upvotes 9 / GitHub ★2 / 統合スコア 15.8 | 2026-12-19 | [本文PDF](https://arxiv.org/pdf/2612.31909)<br>[詳細](https://arxiv.org/abs/2612.31909) |

### 🛡️ 安全性・アライメント・評価・社会影響（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Angle-Scheduled Muon: Replacing Implicit Step Decay with an Explicit Schedule**](https://arxiv.org/pdf/2612.34357) | Angle-Scheduled Muon replaces Muon's implicit step decay with an explicit angular-step schedule that scales updates relative to current weight norms, improving language modeling and image classification with minimal overhead. | HF Upvotes 52 / GitHub ★60 / 統合スコア 29.1 | 2026-12-21 | [本文PDF](https://arxiv.org/pdf/2612.34357)<br>[詳細](https://arxiv.org/abs/2612.34357) |
| 2 | [**Don't Just Flag Errors, Show Models a Way Forward - SteerGen: Steering LLM agents with data-temporal policies**](https://arxiv.org/pdf/2612.39241) | A declarative temporal policy language with precomputed checks and corrective feedback steers LLM agents toward policy-compliant task completion, improving accuracy on benchmarks. | HF Upvotes 15 / GitHub ★5 / 統合スコア 19.5 | 2026-12-23 | [本文PDF](https://arxiv.org/pdf/2612.39241)<br>[詳細](https://arxiv.org/abs/2612.39241) |
| 3 | [**Adaptive Gradient Descent Breaks the Silver Rate**](https://arxiv.org/pdf/2612.38130) | Determining the optimal convergence rate of adaptive gradient descent is a fundamental problem in first-order optimization. For smooth convex minimization, the Silver Stepsize Schedule attains the optimal worst-case rate Θ(T^{-s}) among deterministic schedules fixed in advance... | HF Upvotes 10 / GitHub ★2 / 統合スコア 16.5 | 2026-12-23 | [本文PDF](https://arxiv.org/pdf/2612.38130)<br>[詳細](https://arxiv.org/abs/2612.38130) |
