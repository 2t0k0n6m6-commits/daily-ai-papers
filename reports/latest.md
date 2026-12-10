# 📚 毎朝のAI論文ダイジェスト（2026-12-10）

- **選定本数**: 15本（候補総数: 高IF査読誌 61件 [RSS 35 / OpenAlex 26] / HF Daily Papers 106件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🛡️ 安全性・アライメント・評価・社会影響 | [**パッチワークAGI：安全性フレームワーク**](https://www.nature.com/articles/s41467-026-79141-0.pdf)<br>*Patchwork AGI: a safety framework* | 単一の強大なAIではなく、マルチエージェントシステムの協調によって発生する集団知能（パッチワークAGI）のリスクに対処する。個別エージェントの評価を超え、エージェントエコシステム全体のガバナンス、検出インフラ、包含プロトコルから成る新しい安全性フレームワークを提案した。急速に進化するAIエージェントの協調システムにおける新たなリスクを軽減し、統制を図ることに成功している。 | IF相当 20.7 (Nature Communications) / 機関: Google DeepMind (United Kingdom) / 被引用 44 / 統合スコア 66.1 | [本文PDF](https://www.nature.com/articles/s41467-026-79141-0.pdf)<br>[詳細](https://doi.org/10.1038/s41467-026-79141-0) |
| 2 | 🔬 ロボティクス・科学AI・実世界応用 | [**強化学習を伴う生成拡散モデルを用いた逆材料設計の加速**](https://www.nature.com/articles/s42256-026-01334-5.pdf)<br>*Accelerating inverse materials design using generative diffusion models with reinforcement learning* | 条件付き生成に必要な大量のラベル付きデータを不要にし、効率的かつ適応的に結晶構造を生成するワークフロー「MatInvent」を開発した。拡散モデルのノイズ除去を多段階の意思決定問題として定式化することで、少数の評価で目的の物性に急速に収束することを示した。電子・磁気・機械的特性などの単一および多目的設計において、最先端手法と同等以上の優れた生成性能を達成した。 | IF相当 36.2 (Nature Machine Intelligence) / 被引用 28 / 統合スコア 62.0 | [本文PDF](https://www.nature.com/articles/s42256-026-01334-5.pdf)<br>[詳細](https://doi.org/10.1038/s42256-026-01334-5) |
| 3 | 🧠 LLM・推論・基盤モデル | [**「恐怖が多い」：コンピュータサイエンス教育のAIによる激変の舞台裏**](https://www.nature.com/articles/d41586-026-03956-6)<br>*‘There’s a lot of fear’: inside the AI shake-up of computer-science education* | AI技術の急速な進化が雇用市場や教育現場に与える影響と、それに対するコンピュータサイエンス教育者たちの試行錯誤や懸念に迫る。急速に変化する技術環境の中で、学生のスキル向上を図るための様々なアプローチがどのように模索されているかを報じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | [本文](https://www.nature.com/articles/d41586-026-03956-6) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**「恐怖が多い」：コンピュータサイエンス教育のAIによる激変の舞台裏**](https://www.nature.com/articles/d41586-026-03956-6)<br>*‘There’s a lot of fear’: inside the AI shake-up of computer-science education* | AI技術の急速な進化が雇用市場や教育現場に与える影響と、それに対するコンピュータサイエンス教育者たちの試行錯誤や懸念に迫る。急速に変化する技術環境の中で、学生のスキル向上を図るための様々なアプローチがどのように模索されているかを報じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-09 / Nature | [本文](https://www.nature.com/articles/d41586-026-03956-6) |
| 2 | [**AIの水消費量は莫大である — 科学者たちがその実態を明らかに**](https://www.nature.com/articles/d41586-026-04017-8)<br>*AI’s water use is colossal — scientists are now revealing just how big* | AIデータセンターがすでに膨大な量の水を消費している現実と、その正確な消費量の実態に科学者たちが迫る。AIの普及に伴い水消費量は今後も増加の一途をたどる見込みであり、その環境負荷に対する懸念が示されている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-09 / Nature | [本文](https://www.nature.com/articles/d41586-026-04017-8) |

### 🤖 AIエージェント・コーディング・ツール活用（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**医療AIにおける記憶の持続性**](https://www.science.org/doi/abs/10.1126/science.aeh7972?af=R)<br>*The persistence of memory in health AI* | 医療分野においてAIが過去の文脈や患者データをどのように保持・活用し続けるかという「記憶の持続性」の課題に焦点を当てる。医療AIの信頼性と継続的な学習を支えるための重要な論点を提示している。 | IF相当 44.7 (Science) / 統合スコア 57.0 | 2026-12-03 / Science | [本文](https://www.science.org/doi/abs/10.1126/science.aeh7972?af=R) |
| 2 | [**ハーネス税：コーディングエージェントにとってハーネスはどれほど重要か？**](https://arxiv.org/pdf/2612.05657)<br>*HarnessTax: How Much Does the Harness Matter for Coding Agents?* | コーディングエージェントを包む実行環境（ハーネス）の構成要素がコストと成功率に与える影響を体系的に調査した。モデル自体の成功率はハーネスに大きく左右されない一方で、不要なコンテキストの再送などにより多大な追加コスト（ハーネス税）が発生することを明らかにした。 | HF Upvotes 65 / GitHub ★8 / 機関: University of California, Berkeley / 統合スコア 35.0 | 2026-12-03 | [本文PDF](https://arxiv.org/pdf/2612.05657)<br>[詳細](https://arxiv.org/abs/2612.05657) |

### 🎨 マルチモーダル・画像・動画・音声（4本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**AdaptFM：3D生物学的画像セグメンテーションのための基盤・深層学習モデルの対話型評価・ファインチューニングフレームワーク**](https://www.nature.com/articles/s41592-026-03417-y)<br>*AdaptFM: an interactive framework for empirical evaluation and fine-tuning of foundation and deep learning models for 3D biological image segmentation* | 3D生物学画像のセグメンテーションにおいて、基盤モデルや深層学習モデルの経験的評価とファインチューニングをインタラクティブに行うためのフレームワーク「AdaptFM」を提案する。専門的な画像データ解析の効率と精度を向上させるための新しいツールを提供する。 | IF相当 36.1 (Nature Methods) / 統合スコア 57.0 | 2026-12-09 / Nature Methods | [本文](https://www.nature.com/articles/s41592-026-03417-y) |
| 2 | [**Vidu S3：リアルタイム相互作用、編集、およびコード駆動型ゲーミング**](https://arxiv.org/pdf/2612.05429)<br>*Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming* | キャラクターとのインタラクション、動画編集、コード駆動型ゲームに対応した、リアルタイム1080p動画生成モデル群「Vidu S3」を提案する。Mixture-of-Experts（MoE）バックボーンをベースに構築され、空間的相互作用のための同期ステレオ視をサポートしている。 | HF Upvotes 212 / GitHub ★1083 / 機関: Tsinghua University / 統合スコア 41.0 | 2026-12-03 | [本文PDF](https://arxiv.org/pdf/2612.05429)<br>[詳細](https://arxiv.org/abs/2612.05429) |
| 3 | [**ソウル・ドライブ・モデル：現実世界の街路をプログラム可能な運転世界に変える**](https://arxiv.org/pdf/2612.11222)<br>*Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds* | 都市スケールの交通シミュレーションと動画生成を組み合わせ、街路と交通の両方をグラウンドするプログラマブルな運転世界モデルを構築した。これにより、現実の都市における「もしも（what-if）」のシナリオ検証が可能になる。 | HF Upvotes 115 / GitHub ★52 / 統合スコア 33.2 | 2026-12-07 | [本文PDF](https://arxiv.org/pdf/2612.11222)<br>[詳細](https://arxiv.org/abs/2612.11222) |
| 4 | [**WorldRender：プロキシ条件付きワールドモデリングのためのマルチモーダル・マルチフィデリティデータセット**](https://arxiv.org/pdf/2612.11702)<br>*WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling* | インタラクティブな動画ワールドモデルの学習において、多様なプロキシの細かさや長期的な一貫性を維持するための包括的データセット「WorldRender」を構築した。幾何学的情報を活用したメモリ機構を開発し、長時間のトラバーサルや再訪時でも一貫した高品質な生成を実現した。 | HF Upvotes 79 / GitHub ★109 / 統合スコア 32.2 | 2026-12-07 | [本文PDF](https://arxiv.org/pdf/2612.11702)<br>[詳細](https://arxiv.org/abs/2612.11702) |

### ⚡ 推論最適化・ハードウェア・効率計算（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**エッジSLMとクラウドLLM間の協調推論と学習：アルゴリズム、実行、および未解決の課題に関するサーベイ**](https://doi.org/10.1145/3838593)<br>*Collaborative Inference and Learning between Edge SLMs and Cloud LLMs: A Survey of Algorithms, Execution, and Open Challenges* | レイテンシ、プライバシー、コストの観点から、クラウド側のLLMとエッジ側の小型言語モデル（SLM）を協調させるパラダイムについて体系的に整理した。推論および学習における協調戦略の包括的な分類を提案し、効率的でスケーラブルなエッジ・クラウド間のインテグレーションの基盤を確立する。 | IF相当 57.9 (ACM Computing Surveys) / 被引用 66 / 統合スコア 50.0 | 2026-11-28 / ACM Computing Surveys | [本文](https://doi.org/10.1145/3838593) |
| 2 | [**WearAct：ストリーミング、高品質、インタラクティブな動画によるバーチャル試着**](https://arxiv.org/pdf/2612.13700)<br>*WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On* | ユーザーと衣類のインタラクションをモデル化するため、マルチタスク学習とイベント誘導型ストリーミング強化学習を組み合わせた、ストリーミング対応の高画質なインタラクティブバーチャル試着フレームワーク「WearAct」を提案した。新たなベンチマークによってその有効性が評価されている。 | HF Upvotes 24 / GitHub ★49 / 機関: alibaba / 統合スコア 34.1 | 2026-12-08 | [本文PDF](https://arxiv.org/pdf/2612.13700)<br>[詳細](https://arxiv.org/abs/2612.13700) |
| 3 | [**ECOS：探索校正型オンポリシー自己蒸留**](https://arxiv.org/pdf/2612.09310)<br>*ECOS: Exploration-Calibrated On-Policy Self-Distillation* | 外挿されたターゲットを校正して生成のエントロピーを制御することにより、オンポリシー自己蒸留を安定化させる手法「ECOS」を提案した。タスクのパフォーマンスとシード間の安定性を大幅に向上させることに成功した。 | HF Upvotes 80 / GitHub ★73 / 統合スコア 32.0 | 2026-12-06 | [本文PDF](https://arxiv.org/pdf/2612.09310)<br>[詳細](https://arxiv.org/abs/2612.09310) |

### 🔬 ロボティクス・科学AI・実世界応用（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**強化学習を伴う生成拡散モデルを用いた逆材料設計の加速**](https://www.nature.com/articles/s42256-026-01334-5.pdf)<br>*Accelerating inverse materials design using generative diffusion models with reinforcement learning* | 条件付き生成に必要な大量のラベル付きデータを不要にし、効率的かつ適応的に結晶構造を生成するワークフロー「MatInvent」を開発した。拡散モデルのノイズ除去を多段階の意思決定問題として定式化することで、少数の評価で目的の物性に急速に収束することを示した。電子・磁気・機械的特性などの単一および多目的設計において、最先端手法と同等以上の優れた生成性能を達成した。 | IF相当 36.2 (Nature Machine Intelligence) / 被引用 28 / 統合スコア 62.0 | 2026-11-26 / Nature Machine Intelligence | [本文PDF](https://www.nature.com/articles/s42256-026-01334-5.pdf)<br>[詳細](https://doi.org/10.1038/s42256-026-01334-5) |
| 2 | [**身体性知能のレベル：自己進化型ロボットに向けたビジョンとロードマップ**](https://arxiv.org/pdf/2612.05701)<br>*Levels of Embodied Intelligence: A Vision and Roadmap toward Self-Evolving Robots* | 配備されたシステムがどのように能力を維持・向上させるかを評価する、身体性知能に関する6段階のフレームワークを提案した。24のシステムを監査した結果、物理的な稼働時間の短縮や対照実験の欠如により、持続的な自律的改善の完全な基準を満たす公開証拠は見つからなかったことを報告している。 | HF Upvotes 153 / GitHub ★15 / 統合スコア 32.2 | 2026-12-03 | [本文PDF](https://arxiv.org/pdf/2612.05701)<br>[詳細](https://arxiv.org/abs/2612.05701) |

### 🛡️ 安全性・アライメント・評価・社会影響（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**パッチワークAGI：安全性フレームワーク**](https://www.nature.com/articles/s41467-026-79141-0.pdf)<br>*Patchwork AGI: a safety framework* | 単一の強大なAIではなく、マルチエージェントシステムの協調によって発生する集団知能（パッチワークAGI）のリスクに対処する。個別エージェントの評価を超え、エージェントエコシステム全体のガバナンス、検出インフラ、包含プロトコルから成る新しい安全性フレームワークを提案した。急速に進化するAIエージェントの協調システムにおける新たなリスクを軽減し、統制を図ることに成功している。 | IF相当 20.7 (Nature Communications) / 機関: Google DeepMind (United Kingdom) / 被引用 44 / 統合スコア 66.1 | 2026-11-30 / Nature Communications | [本文PDF](https://www.nature.com/articles/s41467-026-79141-0.pdf)<br>[詳細](https://doi.org/10.1038/s41467-026-79141-0) |
| 2 | [**RSI-Exam 1.0：実行可能な研究を通じた再帰的自己改善のベンチマーク**](https://arxiv.org/pdf/2612.12838)<br>*RSI-Exam 1.0: Benchmarking Recursive Self-Improvement through Executable Research* | 大規模言語モデルエージェントが自身の作業方法を改善し、その改善効果が未知の入力にも汎化するかどうかを評価するベンチマークを提案した。評価の結果、現在のシステムはまだその基準を十分に満たせていないことを明らかにした。 | HF Upvotes 70 / GitHub ★240 / 統合スコア 32.1 | 2026-12-08 | [本文PDF](https://arxiv.org/pdf/2612.12838)<br>[詳細](https://arxiv.org/abs/2612.12838) |
