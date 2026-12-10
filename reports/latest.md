# 📚 毎朝のAI論文ダイジェスト（2026-12-10）

- **選定本数**: 15本（候補総数: 高IF査読誌 61件 [RSS 35 / OpenAlex 26] / HF Daily Papers 106件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（日本語 / 原題） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🛡️ 安全性・アライメント・評価・社会影響 | **パッチワークAGI：安全性フレームワーク**<br>*Patchwork AGI: a safety framework* | 単一の強化学習システムに依存せず、マルチエージェントシステムの協調から創発される「パッチワークAGI」という仮説の安全性を議論する。個々のエージェント評価を超え、頑健なメカニズムや検出インフラを通じたエージェントエコシステムのガバナンス手法を提案している。 | IF相当 20.7 (Nature Communications) / 機関: Google DeepMind (United Kingdom) / 被引用 44 / 統合スコア 66.1 | [論文](https://doi.org/10.1038/s41467-026-79141-0) |
| 2 | 🔬 ロボティクス・科学AI・実世界応用 | **強化学習を伴う生成拡散モデルを用いた逆材料設計の加速**<br>*Accelerating inverse materials design using generative diffusion models with reinforcement learning* | 高価なラベル付きデータを大量に必要とする従来の条件付き生成の課題を解決するため、クリスタル生成を最適化する強化学習ワークフロー「MatInvent」を提案する。拡散モデルの多段階意思決定問題への定式化により、少数の評価で目的の物性に急速に収束し、複数の相反する物性を持つ設計でも優れた生成性能を発揮することを示した。 | IF相当 36.2 (Nature Machine Intelligence) / 被引用 28 / 統合スコア 62.0 | [論文](https://doi.org/10.1038/s42256-026-01334-5) |
| 3 | 🧠 LLM・推論・基盤モデル | **「恐怖が多い」：コンピュータサイエンス教育のAIによる変革の裏側**<br>*‘There’s a lot of fear’: inside the AI shake-up of computer-science education* | 急速なAI技術の発展が就職市場や教育現場に与える影響と、それに伴い教育者たちが学生のスキルアップのために試行錯誤している現状について報じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | [論文](https://www.nature.com/articles/d41586-026-03956-6) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（2本）

| # | タイトル（日本語 / 原題） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **「恐怖が多い」：コンピュータサイエンス教育のAIによる変革の裏側**<br>*‘There’s a lot of fear’: inside the AI shake-up of computer-science education* | 急速なAI技術の発展が就職市場や教育現場に与える影響と、それに伴い教育者たちが学生のスキルアップのために試行錯誤している現状について報じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-09 / Nature | [論文](https://www.nature.com/articles/d41586-026-03956-6) |
| 2 | **AIの水消費量は莫大である — 科学者たちがその実態を明らかに**<br>*AI’s water use is colossal — scientists are now revealing just how big* | AIデータセンターがすでに大量の水を消費している実態を取り上げ、正確な消費量は未解明な部分が多いものの、今後さらに増加の一途をたどることを科学者が指摘している。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-09 / Nature | [論文](https://www.nature.com/articles/d41586-026-04017-8) |

### 🤖 AIエージェント・コーディング・ツール活用（2本）

| # | タイトル（日本語 / 原題） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **医療AIにおける記憶の持続性**<br>*The persistence of memory in health AI* | 医療分野におけるAIシステムが過去のデータや文脈をどのように保持し続けるか、その記憶の持続性と臨床応用への影響について論じている。 | IF相当 44.7 (Science) / 統合スコア 57.0 | 2026-12-03 / Science | [論文](https://www.science.org/doi/abs/10.1126/science.aeh7972?af=R) |
| 2 | **ハーネス税：コーディングエージェントにとってハーネスはどれほど重要か？**<br>*HarnessTax: How Much Does the Harness Matter for Coding Agents?* | コーディングエージェントを包む「ハーネス（枠組み）」の構成要素がコストや成功率に与える影響を系統的に分析した。モデル自体の成功率はハーネスによってほとんど変わらない一方で、システムプロンプトや文脈の重複送信などにより大きなコスト差（ハーネス税）が生じることを明らかにした。 | HF Upvotes 65 / GitHub ★8 / 機関: University of California, Berkeley / 統合スコア 35.0 | 2026-12-03 | [論文](https://arxiv.org/abs/2612.05657) |

### 🎨 マルチモーダル・画像・動画・音声（4本）

| # | タイトル（日本語 / 原題） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **AdaptFM：3D生物学的画像セグメンテーションのための基盤モデル・深層学習モデルの評価およびファインチューニング用インタラクティブフレームワーク**<br>*AdaptFM: an interactive framework for empirical evaluation and fine-tuning of foundation and deep learning models for 3D biological image segmentation* | 3D生物学的画像のセグメンテーションにおいて、基盤モデルや深層学習モデルの性能評価とファインチューニングを効率的に行うためのインタラクティブなフレームワーク「AdaptFM」を提案している。 | IF相当 36.1 (Nature Methods) / 統合スコア 57.0 | 2026-12-09 / Nature Methods | [論文](https://www.nature.com/articles/s41592-026-03417-y) |
| 2 | **Vidu S3：リアルタイム相互作用、編集、およびコード駆動型ゲーミング**<br>*Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming* | 混合専門家（MoE）アーキテクチャを基盤とし、キャラクターとのインタラクション、動画編集、コード駆動型ゲーミングを実現するリアルタイム1080p動画生成モデル群「Vidu S3」を提案する。空間的相互作用のための同期ステレオビューもサポートしている。 | HF Upvotes 212 / GitHub ★1083 / 機関: Tsinghua University / 統合スコア 41.0 | 2026-12-03 | [論文](https://arxiv.org/abs/2612.05429) |
| 3 | **ソウル・ドライブ・モデル：現実世界の街路をプログラム可能な運転環境に変換する**<br>*Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds* | 都市規模の交通シミュレーションと動画生成を結合し、道路と交通の両方をモデル化したプログラム可能な運転ワールドモデルを構築することで、現実都市に対する「もしも」のシミュレーションを可能にした。 | HF Upvotes 115 / GitHub ★52 / 統合スコア 33.2 | 2026-12-07 | [論文](https://arxiv.org/abs/2612.11222) |
| 4 | **WorldRender：プロキシ条件付きワールドモデリングのためのマルチモーダル・マルチフィデリティデータセット**<br>*WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling* | インタラクティブな動画ワールドモデルの学習データ不足を解消するため、RGB動画に多様な詳細度のプロキシを対応付けた包括的なデータセット「WorldRender」を構築した。幾何学誘導型メモリメカニズムを導入することで、長期間の軌道や再訪時の一貫性を向上させたモデルを実現している。 | HF Upvotes 79 / GitHub ★109 / 統合スコア 32.2 | 2026-12-07 | [論文](https://arxiv.org/abs/2612.11702) |

### ⚡ 推論最適化・ハードウェア・効率計算（3本）

| # | タイトル（日本語 / 原題） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **エッジSLMとクラウドLLMの協調推論と学習：アルゴリズム、実行、およびオープンな課題のサーベイ**<br>*Collaborative Inference and Learning between Edge SLMs and Cloud LLMs: A Survey of Algorithms, Execution, and Open Challenges* | クラウドのLLMとエッジ側の小型言語モデル（SLM）を協調させることで、レイテンシやプライバシー、コストの課題を解決するアプローチを包括的に調査した。推論および学習における協調戦略の分類体系を提示し、効率的でスケーラブルなエッジ・クラウド間のインテグレーションの基盤を整理している。 | IF相当 57.9 (ACM Computing Surveys) / 被引用 66 / 統合スコア 50.0 | 2026-11-28 / ACM Computing Surveys | [論文](https://doi.org/10.1145/3838593) |
| 2 | **WearAct：ストリーミング対応の高品質かつインタラクティブな動画バーチャル試着**<br>*WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On* | ユーザーと衣服のインタラクションをモデル化するため、マルチタスク学習とイベント誘導型ストリーミング強化学習を組み合わせた、ストリーミング対応の高画質なインタラクティブバーチャル試着フレームワーク「WearAct」を提案し、新たなベンチマークで評価した。 | HF Upvotes 24 / GitHub ★49 / 機関: alibaba / 統合スコア 34.1 | 2026-12-08 | [論文](https://arxiv.org/abs/2612.13700) |
| 3 | **ECOS：探索校正型オンポリシー自己蒸留**<br>*ECOS: Exploration-Calibrated On-Policy Self-Distillation* | 外挿されたターゲットを校正して生成エントロピーを制御することにより、オンポリシーの自己蒸留を安定化させる手法「ECOS」を提案し、タスク性能とシード間の安定性を向上させた。 | HF Upvotes 79 / GitHub ★73 / 統合スコア 31.9 | 2026-12-06 | [論文](https://arxiv.org/abs/2612.09310) |

### 🔬 ロボティクス・科学AI・実世界応用（2本）

| # | タイトル（日本語 / 原題） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **強化学習を伴う生成拡散モデルを用いた逆材料設計の加速**<br>*Accelerating inverse materials design using generative diffusion models with reinforcement learning* | 高価なラベル付きデータを大量に必要とする従来の条件付き生成の課題を解決するため、クリスタル生成を最適化する強化学習ワークフロー「MatInvent」を提案する。拡散モデルの多段階意思決定問題への定式化により、少数の評価で目的の物性に急速に収束し、複数の相反する物性を持つ設計でも優れた生成性能を発揮することを示した。 | IF相当 36.2 (Nature Machine Intelligence) / 被引用 28 / 統合スコア 62.0 | 2026-11-26 / Nature Machine Intelligence | [論文](https://doi.org/10.1038/s42256-026-01334-5) |
| 2 | **身体性知能のレベル：自己進化型ロボットに向けたビジョンとロードマップ**<br>*Levels of Embodied Intelligence: A Vision and Roadmap toward Self-Evolving Robots* | 配備されたシステムがどのように能力を維持・向上させるかを評価するための6段階のフレームワークを提示した。24のシステムを監査した結果、物理的稼働時間の短縮や対照実験の欠如により、持続的な自律的改善の基準を満たす公開証拠は存在しないことを明らかにした。 | HF Upvotes 153 / GitHub ★15 / 統合スコア 32.2 | 2026-12-03 | [論文](https://arxiv.org/abs/2612.05701) |

### 🛡️ 安全性・アライメント・評価・社会影響（2本）

| # | タイトル（日本語 / 原題） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **パッチワークAGI：安全性フレームワーク**<br>*Patchwork AGI: a safety framework* | 単一の強化学習システムに依存せず、マルチエージェントシステムの協調から創発される「パッチワークAGI」という仮説の安全性を議論する。個々のエージェント評価を超え、頑健なメカニズムや検出インフラを通じたエージェントエコシステムのガバナンス手法を提案している。 | IF相当 20.7 (Nature Communications) / 機関: Google DeepMind (United Kingdom) / 被引用 44 / 統合スコア 66.1 | 2026-11-30 / Nature Communications | [論文](https://doi.org/10.1038/s41467-026-79141-0) |
| 2 | **RSI-Exam 1.0：実行可能な研究を通じた再帰的自己改善のベンチマーク**<br>*RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research* | 大規模言語モデルエージェントが作業手法を自律的に改善し、その成果が未知の入力に対しても汎用的に発揮されるかを評価するベンチマークを提案し、現在のシステムがまだその基準に達していないことを明らかにした。 | HF Upvotes 70 / GitHub ★240 / 統合スコア 32.1 | 2026-12-08 | [論文](https://arxiv.org/abs/2612.12838) |
