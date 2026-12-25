# 📚 毎朝のAI論文ダイジェスト（2026-12-26）

- **選定本数**: 15本（候補総数: 高IF査読誌 53件 [RSS 19 / OpenAlex 34] / HF Daily Papers 133件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🔬 ロボティクス・科学AI・実世界応用 | [**RoboSafe: 実行可能な安全ロジックによる身体性エージェントの保護**](https://arxiv.org/pdf/2512.21220)<br>*RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic* | 動的で複雑な環境における身体性エージェントの安全性を確保するため、プラグアンドプレイ型のハイブリッド推論ランタイムセーフガード「RoboSafe」を提案した。バックワード反射推論とフォワード予測推論を統合した安全メモリを用いることで、時間的な安全述語を生成し、違反検知時にプロアクティブな再計画を実現する。実環境での安全なタスク実行において、隠れたリスクや一時的な逸脱を効果的に軽減できることが示された。 | IF相当 29.3 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 機関: Beihang University / 被引用 31 / 統合スコア 66.0 | [本文PDF](https://arxiv.org/pdf/2512.21220)<br>[詳細](https://doi.org/10.1109/tpami.2026.3767485) |
| 2 | 🔬 ロボティクス・科学AI・実世界応用 | [**ロボット工学における進化する壮大な課題**](https://www.science.org/doi/abs/10.1126/scirobotics.aej7050?af=R)<br>*Evolving grand challenges of robotics* | Science Robotics誌におけるロボット工学の将来的な重要課題を概説した論考である。ロボット分野が直面する未解決の問題と今後の発展の方向性を整理している。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.aej7050?af=R) |
| 3 | 🧠 LLM・推論・基盤モデル | [**時間的構造の発見：階層型強化学習の概要**](https://arxiv.org/pdf/2506.14045)<br>*Discovering temporal structure: an overview of hierarchical reinforcement learning* | 複雑な環境におけるエージェントの学習・計画能力を向上させるため、階層型強化学習（HRL）における時間的構造の発見と活用手法を包括的に整理した。オンライン経験、オフラインデータセット、基盤モデルを活用する3つの設定においてHRLがもたらす利点とトレードオフを分析し、残された課題と適用領域について議論している。 | IF相当 121.2 (Foundations and Trends® in Machine Learning) / 機関: Mila - Quebec Artificial Intelligence Institute / 被引用 43 / 統合スコア 56.0 | [本文PDF](https://arxiv.org/pdf/2506.14045)<br>[詳細](https://doi.org/10.1108/ftmal-11-2025-0130) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**時間的構造の発見：階層型強化学習の概要**](https://arxiv.org/pdf/2506.14045)<br>*Discovering temporal structure: an overview of hierarchical reinforcement learning* | 複雑な環境におけるエージェントの学習・計画能力を向上させるため、階層型強化学習（HRL）における時間的構造の発見と活用手法を包括的に整理した。オンライン経験、オフラインデータセット、基盤モデルを活用する3つの設定においてHRLがもたらす利点とトレードオフを分析し、残された課題と適用領域について議論している。 | IF相当 121.2 (Foundations and Trends® in Machine Learning) / 機関: Mila - Quebec Artificial Intelligence Institute / 被引用 43 / 統合スコア 56.0 | 2026-12-22 / Foundations and Trends® in Machine Learning | [本文PDF](https://arxiv.org/pdf/2506.14045)<br>[詳細](https://doi.org/10.1108/ftmal-11-2025-0130) |
| 2 | [**MLIP基盤モデルのファインチューニング：MACEを用いた体系的調査**](https://www.nature.com/articles/s41524-026-02418-x_reference.pdf)<br>*Fine-tuning MLIP foundation models: a systematic study using MACE* | 機械学習原子間ポテンシャル（MLIP）基盤モデルの適応戦略を体系的に比較・評価した。LoRAや擬似ラベル付きリプレイなどの手法を検証し、基盤モデルの選択や原子参照エネルギーの設定が予測精度やシミュレーションの信頼性に与える影響を明らかにした。これにより、目的に応じた最適なモデル選択と検証のための指針を提供する。 | IF相当 15.7 (npj Computational Materials) / 機関: University of Cambridge / 被引用 36 / 統合スコア 50.4 | 2026-12-17 / npj Computational Materials | [本文PDF](https://www.nature.com/articles/s41524-026-02418-x_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41524-026-02418-x) |
| 3 | [**言語モデルベース対話システムの進化に関するサーベイ：データ、タスク、モデル**](https://dl.acm.org/doi/pdf/10.1145/3874851?download=true)<br>*A Survey of the Evolution of Language Model-Based Dialogue Systems: Data, Task and Models* | タスク指向およびオープンエンド型対話システムの発展の歴史を、言語モデル（LM）の進化の観点から体系的に調査した。事前学習済み言語モデル（PLM）や大規模言語モデル（LLM）の登場に伴う学習パラダイムの移行を時系列で整理し、最先端の研究成果や今後のオープンな課題について議論している。 | IF相当 59.4 (ACM Computing Surveys) / 被引用 75 / 統合スコア 50.0 | 2026-12-16 / ACM Computing Surveys | [本文PDF](https://dl.acm.org/doi/pdf/10.1145/3874851?download=true)<br>[詳細](https://doi.org/10.1145/3874851) |
| 4 | [**大規模言語モデルによるシステムログ解析：レビュー**](https://dl.acm.org/doi/pdf/10.1145/3874855?download=true)<br>*System Log Parsing with Large Language Models: A Review* | システムログの自動解析における大規模言語モデル（LLM）の活用手法を体系的にレビューした。29のLLMベースのログ解析手法を分類し、公開データセットを用いたベンチマーク評価を通じて比較可能性や再現性を検証した。これにより、今後の研究に向けた評価指標や用語の統一、データセット選定の指針を提示している。 | IF相当 59.4 (ACM Computing Surveys) / 被引用 21 / 統合スコア 50.0 | 2026-12-16 / ACM Computing Surveys | [本文PDF](https://dl.acm.org/doi/pdf/10.1145/3874855?download=true)<br>[詳細](https://doi.org/10.1145/3874855) |
| 5 | [**ReSink: なぜリカレント状態の保持がハイブリッドLLMのアテンション・シンクを破壊するのか**](https://arxiv.org/pdf/2612.32186)<br>*ReSink: Why Retaining Recurrent State Breaks Attention Sinks in Hybrid LLM* | ハイブリッド言語モデルにおいて、履歴のKVエントリを破棄しつつリカレント状態を保持すると深刻な繰り返しループが発生する原因を解明し、訓練不要の解決策「ReSink」を提案した。境界トークンの処理方法を改善することで、追加のKVスロットや特殊トークンを使用せず、最小限のレイテンシオーバーヘッドで長期コンテキストや推論タスクにおけるモデルの安定性と性能を大幅に向上させた。 | HF Upvotes 72 / 統合スコア 27.9 | 2026-12-19 | [本文PDF](https://arxiv.org/pdf/2612.32186)<br>[詳細](https://arxiv.org/abs/2612.32186) |

### 🤖 AIエージェント・コーディング・ツール活用（4本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**3DGameAgentBench: 変更されるゲーム要件下でのコーディングエージェントの評価**](https://arxiv.org/pdf/2612.41291)<br>*3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements* | 自然言語の記述から3Dゲームを構築するコーディングエージェントを評価するためのベンチマーク「3DGameAgentBench」を提案した。ユーザーの要望の追加・変更・撤回が続く529件の要求履歴に沿って65のゲームを追跡し、過去の要件を満たしつつ新しい要件に適応する能力を検証した。実験の結果、従来のテスト方法では見落とされていた機能の破壊や要件追従性の課題が明らかになった。 | HF Upvotes 95 / GitHub ★16 / 統合スコア 35.9 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41291)<br>[詳細](https://arxiv.org/abs/2612.41291) |
| 2 | [**RSIBench: AIエージェントは自身のハーネスを改善できるか？**](https://arxiv.org/pdf/2612.41450)<br>*RSIBench: Can AI Agents Improve Their Own Harnesses?* | 言語モデルエージェントが自身の評価ハーネス（検証環境）を再帰的に修正できるか、またその改善が未知のタスクに汎化するかを検証するベンチマークを提案した。実験により、モデル依存性や不均一な転移性といった課題が明らかになった。 | HF Upvotes 100 / GitHub ★9 / 統合スコア 35.8 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41450)<br>[詳細](https://arxiv.org/abs/2612.41450) |
| 3 | [**組織的AGI：自律エージェントから自己進化型組織へ**](https://arxiv.org/pdf/2612.31967)<br>*Organizational AGI: From Autonomous Agents to Self-Evolving Organizations* | 汎用人工知能（AGI）を、固定されたパイプラインではなく、役割・通信・共有メモリ・安全ルールを適応させる基盤モデルエージェントの持続的かつ自己進化的な「組織」として再定義した。複雑なタスクにおいて従来の手法を上回る成果と、未解決の課題を示している。 | HF Upvotes 77 / GitHub ★36 / 統合スコア 31.2 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.31967)<br>[詳細](https://arxiv.org/abs/2612.31967) |
| 4 | [**LLaVA-OneVision-2.5: コーデックネイティブなフルフレームレートストリーミング知能に向けて**](https://arxiv.org/pdf/2612.38897)<br>*LLaVA-OneVision-2.5: Towards Codec-Native Full-Frame-Rate Streaming Intelligence* | オフラインとストリーミングの動画理解を統合するため、コーデックベースのトークン化とフォーク・アンド・コミット二重推論アーキテクチャを採用した「LLaVA-OneVision-2.5」を提案した。これにより、効率的なフルフレームレートの知覚と、マルチモーダルベンチマークにおける優れた性能を実現した。 | HF Upvotes 29 / GitHub ★1314 / 統合スコア 27.1 | 2026-12-23 | [本文PDF](https://arxiv.org/pdf/2612.38897)<br>[詳細](https://arxiv.org/abs/2612.38897) |

### 🎨 マルチモーダル・画像・動画・音声（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Drive-JEPA: エンドツーエンド自動運転に向けたビデオJEPAとマルチモーダル軌道蒸留の融合**](https://arxiv.org/pdf/2601.22032)<br>*Drive-JEPA: Video JEPA Meets Multimodal Trajectory Distillation for End-to-End Driving* | エンドツーエンド自動運転の転移可能な計画表現を学習するため、Video JEPAとマルチモーダル軌道蒸留を統合したフレームワーク「Drive-JEPA」を提案した。大規模な運転動画でViTエンコーダを事前学習し、シミュレータ生成の多様な軌道を人間の軌道とともに蒸留する提案中心型プランナーを導入した。NAVSIMベンチマークにおいて、認識・予測性能の指標であるPDMSを向上させ、優れた安全性と安定性を実証した。 | IF相当 8.3 (IEEE Robotics and Automation Letters) / 被引用 74 / 統合スコア 36.2 | 2026-12-17 / IEEE Robotics and Automation Letters | [本文PDF](https://arxiv.org/pdf/2601.22032)<br>[詳細](https://doi.org/10.1109/lra.2026.3764836) |

### ⚡ 推論最適化・ハードウェア・効率計算（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**PixRenderer: VAE不要のストリーミング生成型リファレンスレンダリング**](https://arxiv.org/pdf/2612.41443)<br>*PixRenderer: VAE-Free Streaming Generative Reference Rendering* | 品質を犠牲にすることなく、より高速で低メモリ、かつ制御可能なフォトリアルなレンダリングを実現するため、VAEを使用しない構造条件付けと直接特徴量-画素デコードを用いたストリーミング生成レンダラ「PixRenderer」を提案した。 | HF Upvotes 24 / GitHub ★55 / 統合スコア 28.1 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41443)<br>[詳細](https://arxiv.org/abs/2612.41443) |

### 🔬 ロボティクス・科学AI・実世界応用（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**RoboSafe: 実行可能な安全ロジックによる身体性エージェントの保護**](https://arxiv.org/pdf/2512.21220)<br>*RoboSafe: Safeguarding Embodied Agents via Executable Safety Logic* | 動的で複雑な環境における身体性エージェントの安全性を確保するため、プラグアンドプレイ型のハイブリッド推論ランタイムセーフガード「RoboSafe」を提案した。バックワード反射推論とフォワード予測推論を統合した安全メモリを用いることで、時間的な安全述語を生成し、違反検知時にプロアクティブな再計画を実現する。実環境での安全なタスク実行において、隠れたリスクや一時的な逸脱を効果的に軽減できることが示された。 | IF相当 29.3 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 機関: Beihang University / 被引用 31 / 統合スコア 66.0 | 2026-12-23 / IEEE Transactions on Pattern Analysis and Machine Intelligence | [本文PDF](https://arxiv.org/pdf/2512.21220)<br>[詳細](https://doi.org/10.1109/tpami.2026.3767485) |
| 2 | [**ロボット工学における進化する壮大な課題**](https://www.science.org/doi/abs/10.1126/scirobotics.aej7050?af=R)<br>*Evolving grand challenges of robotics* | Science Robotics誌におけるロボット工学の将来的な重要課題を概説した論考である。ロボット分野が直面する未解決の問題と今後の発展の方向性を整理している。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | 2026-12-02 / Science Robotics | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.aej7050?af=R) |
| 3 | [**Multivac-RSI: 統合ループとゲートによる汎用的な再帰的自己改善の実現**](https://arxiv.org/pdf/2612.39353)<br>*Multivac-RSI: Enabling General Recursive Self-Improvement with a Unified Loop and Gate* | 任意のオブジェクトを多様な目的に向けて進化させるための汎用的な再帰的自己改善プラットフォーム「Multivac-RSI」を提案した。進化アルゴリズムの動的書き換えを支える「統合ループ」と、異種デバイスや環境への安全なアクセスを保証する「統合ゲート」を組み合わせた。科学的発見やコンピュータ操作、身体性操作などの多様なタスクとマルチモーダル環境において、自己適応型アルゴリズムの有効性を実証した。 | HF Upvotes 47 / GitHub ★37 / 統合スコア 28.1 | 2026-12-23 | [本文PDF](https://arxiv.org/pdf/2612.39353)<br>[詳細](https://arxiv.org/abs/2612.39353) |

### 🛡️ 安全性・アライメント・評価・社会影響（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Confucius4-T3PO: パレート方針最適化による同時翻訳**](https://arxiv.org/pdf/2612.36232)<br>*Confucius4-T3PO: simulTaneous Translation via pareTo Policy Optimization* | テキスト対テキストの同時翻訳モデルを訓練するための2段階パイプラインを提案した。セグメント整合されたストリーミング監視の構築と、翻訳品質・レイテンシのバランスを取るパレート認識型軌道最適化を用いることで、効率的な同時翻訳を実現した。 | HF Upvotes 46 / GitHub ★142 / 統合スコア 29.0 | 2026-12-22 | [本文PDF](https://arxiv.org/pdf/2612.36232)<br>[詳細](https://arxiv.org/abs/2612.36232) |
