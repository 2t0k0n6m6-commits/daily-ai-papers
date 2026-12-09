# 📚 毎朝のAI論文ダイジェスト（2026-12-10）

- **選定本数**: 15本（候補総数: OpenAlex 0件 / HF Daily Papers 103件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（OpenAlex ジャーナルIF相当値 `2yr_mean_citedness` ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）
- **要約言語**: 原文アブストラクト抜粋（APIキー未設定時はスキル出力時に日本語化）

## 🏆 総合インパクト TOP 3 ハイライト

### 1. Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming
- **分野**: 🎨 マルチモーダル・画像・動画・音声
- **インパクト根拠**: HF Upvotes 193 / GitHub ★905 / 機関: Tsinghua University / 統合スコア 41.0
- **要点**: Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.
- **リンク**: https://arxiv.org/abs/2612.05429

### 2. HarnessTax: How Much Does the Harness Matter for Coding Agents?
- **分野**: 🤖 AIエージェント・コーディング・ツール活用
- **インパクト根拠**: HF Upvotes 63 / GitHub ★2 / 機関: University of California, Berkeley / 統合スコア 33.9
- **要点**: Every coding agent runs a model inside a harness, yet we lack a principled understanding of what the harness adds and which of its components matter. We present the first systematic study of how production coding-agent harnesses and their individual components affect cost and...
- **リンク**: https://arxiv.org/abs/2612.05657

### 3. Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds
- **分野**: 🎨 マルチモーダル・画像・動画・音声
- **インパクト根拠**: HF Upvotes 114 / GitHub ★48 / 統合スコア 33.1
- **要点**: A programmable driving world model couples city-scale traffic simulation with video generation to ground both streets and traffic, enabling what-if questions about real cities.
- **リンク**: https://arxiv.org/abs/2612.11222

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（1本）

#### 1. OSCP: Ordered State-Change Prediction for Reinforcement Learning of Agents
- **要点**: As agents built on foundation models take on complex interactive tasks, getting more supervision out of a limited number of environment interactions has become important for reinforcement learning (RL) of such agents. Auxiliary environment-prediction methods often train the ag...
- **インパクト根拠**: HF Upvotes 20 / GitHub ★5 / 統合スコア 25.2
- **メタ情報**: 公開日: 2026-12-08
- **リンク**: https://arxiv.org/abs/2612.13675

### 🤖 AIエージェント・コーディング・ツール活用（3本）

#### 1. HarnessTax: How Much Does the Harness Matter for Coding Agents?
- **要点**: Every coding agent runs a model inside a harness, yet we lack a principled understanding of what the harness adds and which of its components matter. We present the first systematic study of how production coding-agent harnesses and their individual components affect cost and...
- **インパクト根拠**: HF Upvotes 63 / GitHub ★2 / 機関: University of California, Berkeley / 統合スコア 33.9
- **メタ情報**: 公開日: 2026-12-03
- **リンク**: https://arxiv.org/abs/2612.05657

#### 2. Nanolize Code with Agents
- **要点**: Modern open-source libraries accumulate years of optional features, compatibility layers and scattered abstractions, and agent-written code accelerates this growth. This bloat raises cognitive load, leading directly to higher token costs for coding agents to understand, modify...
- **インパクト根拠**: HF Upvotes 19 / GitHub ★551 / 機関: NVIDIA / 統合スコア 30.5
- **メタ情報**: 公開日: 2026-12-07
- **リンク**: https://arxiv.org/abs/2612.10354

#### 3. Decide Motion Before Pixels: Planning Object Motion for Image-to-Video Generation
- **要点**: Image-to-video (I2V) generation predicts how a scene evolves from an image and a text prompt. Current I2V models often generate incorrect motion despite realistic frames.
- **インパクト根拠**: HF Upvotes 20 / GitHub ★23 / 機関: Princeton University / 統合スコア 28.3
- **メタ情報**: 公開日: 2026-12-07
- **リンク**: https://arxiv.org/abs/2612.10531

### 🎨 マルチモーダル・画像・動画・音声（3本）

#### 1. Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming
- **要点**: Vidu S3 is a family of real-time 1080p video models for character interaction, video editing, and code-driven gaming, built on mixture-of-experts backbones and supporting synchronized stereo views for spatial interaction.
- **インパクト根拠**: HF Upvotes 193 / GitHub ★905 / 機関: Tsinghua University / 統合スコア 41.0
- **メタ情報**: 公開日: 2026-12-03
- **リンク**: https://arxiv.org/abs/2612.05429

#### 2. Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds
- **要点**: A programmable driving world model couples city-scale traffic simulation with video generation to ground both streets and traffic, enabling what-if questions about real cities.
- **インパクト根拠**: HF Upvotes 114 / GitHub ★48 / 統合スコア 33.1
- **メタ情報**: 公開日: 2026-12-07
- **リンク**: https://arxiv.org/abs/2612.11222

#### 3. WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling
- **要点**: Recent advances in LLM-based 3D modeling have made it possible to pair agent-built coarse proxies with video diffusion renderers, enabling a hybrid generation paradigm for interactive video world models. Scaling this paradigm requires models to handle diverse proxy types and v...
- **インパクト根拠**: HF Upvotes 78 / GitHub ★85 / 統合スコア 32.0
- **メタ情報**: 公開日: 2026-12-07
- **リンク**: https://arxiv.org/abs/2612.11702

### ⚡ 推論最適化・ハードウェア・効率計算（5本）

#### 1. WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On
- **要点**: WearAct is a streaming, high-quality, interactive virtual try-on framework that combines multi-task training with event-guided streaming reinforcement learning to model user-garment interactions and is evaluated by a new benchmark.
- **インパクト根拠**: HF Upvotes 23 / GitHub ★5 / 機関: alibaba / 統合スコア 32.1
- **メタ情報**: 公開日: 2026-12-08
- **リンク**: https://arxiv.org/abs/2612.13700

#### 2. ECOS: Exploration-Calibrated On-Policy Self-Distillation
- **要点**: ECOS stabilizes on-policy self-distillation by calibrating extrapolated targets to control generation entropy, improving task performance and cross-seed stability.
- **インパクト根拠**: HF Upvotes 76 / GitHub ★25 / 統合スコア 30.8
- **メタ情報**: 公開日: 2026-12-06
- **リンク**: https://arxiv.org/abs/2612.09310

#### 3. LoopMax: Aggressive Speculative Decoding for Looped Transformers
- **要点**: LoopMax is a speculative decoding framework for looped Transformers that reuses pretrained weights and final-loop prefix KV cache to draft tokens in parallel at shallow depth and verifies across recurrent depths, yielding large decoding speedups and longer acceptance lengths.
- **インパクト根拠**: HF Upvotes 68 / GitHub ★43 / 統合スコア 30.5
- **メタ情報**: 公開日: 2026-12-07
- **リンク**: https://arxiv.org/abs/2612.11533

#### 4. ZGCM-1.5-27B: A Fully Open Study of the Gains and Limits of Benchmaxxing in Post-Training
- **要点**: A fully open 27B model is post-trained through benchmark-driven task construction and environment-task recursive self-improvement, achieving strong benchmark performance and faster training and inference while revealing trade-offs in reasoning length and tool use.
- **インパクト根拠**: HF Upvotes 71 / GitHub ★8 / 統合スコア 29.6
- **メタ情報**: 公開日: 2026-12-06
- **リンク**: https://arxiv.org/abs/2612.09708

#### 5. Armil: Verifiable Recursive Self-Improvement of AI Infrastructure
- **要点**: A system that independently verifies and automatically promotes a language model's self-optimizations of its own execution stack prevents silent numerical faults and safely compounds speed improvements across generations.
- **インパクト根拠**: HF Upvotes 67 / GitHub ★2 / 統合スコア 28.3
- **メタ情報**: 公開日: 2026-12-07
- **リンク**: https://arxiv.org/abs/2612.11567

### 🔬 ロボティクス・科学AI・実世界応用（1本）

#### 1. Levels of Embodied Intelligence: A Vision and Roadmap toward Self-Evolving Robots
- **要点**: A six-level framework for embodied intelligence evaluates how deployed systems retain and improve capabilities, and an audit of 24 systems finds no public evidence meeting full criteria for sustained autonomous improvement due to short physical runs and missing matched controls.
- **インパクト根拠**: HF Upvotes 153 / GitHub ★13 / 統合スコア 32.1
- **メタ情報**: 公開日: 2026-12-03
- **リンク**: https://arxiv.org/abs/2612.05701

### 🛡️ 安全性・アライメント・評価・社会影響（2本）

#### 1. Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model
- **要点**: A full-duplex audio-language model that reasons privately while speaking clause-by-clause improves spoken question answering accuracy and reduces retractions with minimal added latency.
- **インパクト根拠**: HF Upvotes 50 / GitHub ★757 / 統合スコア 30.6
- **メタ情報**: 公開日: 2026-12-08
- **リンク**: https://arxiv.org/abs/2612.12517

#### 2. RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research
- **要点**: A benchmark evaluates whether large language model agents can improve working methods so that gains generalize to hidden inputs, revealing that current systems still fall short.
- **インパクト根拠**: HF Upvotes 51 / GitHub ★217 / 統合スコア 30.0
- **メタ情報**: 公開日: 2026-12-08
- **リンク**: https://arxiv.org/abs/2612.12838
