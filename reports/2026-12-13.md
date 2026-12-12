# 📚 毎朝のAI論文ダイジェスト（2026-12-13）

- **選定本数**: 15本（候補総数: 高IF査読誌 61件 [RSS 33 / OpenAlex 28] / HF Daily Papers 100件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🔬 ロボティクス・科学AI・実世界応用 | [**FairVision：眼疾患スクリーニングにおける公平な深層学習のための公正なアイデンティティスケーリング**](https://arxiv.org/pdf/2310.02492)<br>*FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening* | 3D医療画像モデルにおける公平性の研究不足を解消するため、著者らは複数の保護属性と眼疾患に関する大規模な3D医療公平性データセット「Harvard-FairVision」を構築し、モデルの偏見を明らかにした。そして、モデルの全体的な性能と公平性を同時に向上させる新しい公正なアイデンティティスケーリング（FIS）法を提案し、既存の最先端手法を上回る結果を示した。 | IF相当 29.0 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 機関: Harvard University / 被引用 46 / 統合スコア 66.0 | [本文PDF](https://arxiv.org/pdf/2310.02492)<br>[詳細](https://doi.org/10.1109/tpami.2026.3762017) |
| 2 | 🎨 マルチモーダル・画像・動画・音声 | [**Bench2Drive-VL：ビジョン言語モデルを用いた閉ループ自動運転のためのベンチマーク**](https://arxiv.org/pdf/2604.01259)<br>*Bench2Drive-VL: Benchmarks for Closed-Loop Autonomous Driving with Vision-Language Models* | オープンループ評価の限界を克服するため、ビジョン・言語モデル（VLM）を閉ループの自動運転環境に組み込んで評価する新しいベンチマーク「Bench2Drive-VL」を提案した。多様な駆動状況に対応する質問応答ペアを自動生成する「DriveCommenter」と統一インターフェースを導入し、人間の収集データには現れない未知の状態でのモデル性能評価を実現した。 | IF相当 29.0 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 被引用 16 / 統合スコア 60.0 | [本文PDF](https://arxiv.org/pdf/2604.01259)<br>[詳細](https://doi.org/10.1109/tpami.2026.3761762) |
| 3 | 🧠 LLM・推論・基盤モデル | [**AIの苦痛の可能性について計画を立てるべきである**](https://www.nature.com/articles/d41586-026-04006-x)<br>*We should plan for the possibility of AI suffering* | 人工知能（AI）が将来的に苦痛を感じる可能性について議論し、その倫理的な影響やリスクに備えて事前の計画や対策を講じる必要があることを論じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | [本文](https://www.nature.com/articles/d41586-026-04006-x) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**AIの苦痛の可能性について計画を立てるべきである**](https://www.nature.com/articles/d41586-026-04006-x)<br>*We should plan for the possibility of AI suffering* | 人工知能（AI）が将来的に苦痛を感じる可能性について議論し、その倫理的な影響やリスクに備えて事前の計画や対策を講じる必要があることを論じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-08 / Nature | [本文](https://www.nature.com/articles/d41586-026-04006-x) |
| 2 | [**OpticsLab：LLMエージェントは実験室で実験を実行できるか？**](https://arxiv.org/pdf/2612.13082)<br>*OpticsLab: Can LLM Agents Run Laboratory Experiments?* | 現実的な不完全性を伴う卓上光学実験をシミュレートするインタラクティブなベンチマーク「OpticsLab」を構築し、大規模言語モデル（LLM）エージェントが科学実験を実行できるかを検証した。その結果、最高性能のモデルであっても厳密なキャリブレーション下では約半分のタスクしか解けず、複雑なセットアップには失敗することが明らかになった。 | HF Upvotes 48 / GitHub ★41 / 統合スコア 28.3 | 2026-12-09 | [本文PDF](https://arxiv.org/pdf/2612.13082)<br>[詳細](https://arxiv.org/abs/2612.13082) |

### 🤖 AIエージェント・コーディング・ツール活用（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**WebOperator：Web環境における自律エージェントのための行動認識型木構造探索**](https://openreview.net/forum?id=tp81dokvO9)<br>*WebOperator: Action-Aware Tree Search for Autonomous Agents in Web Environment* | Web環境でLLMベースのエージェントが単一の誤操作から復旧できない問題に対解決するため、検証可能なバックトラックと戦略的探索を可能にする木構造探索フレームワーク「WebOperator」を提案した。報酬と可逆性に基づいて行動をランク付けするベスト・ファースト検索を採用し、確実なWebナビゲーションを実現した。 | IF相当 18.0 (Transactions on machine learning research) / 被引用 16 / 統合スコア 46.2 | 2026-12-01 / Transactions on machine learning research | [本文](https://openreview.net/forum?id=tp81dokvO9)<br>[詳細](https://doi.org/10.48550/arxiv.2512.12692) |
| 2 | [**CausalViT：百万トークン規模におけるネイティブな因果ビジョンエンコーダー**](https://arxiv.org/pdf/2612.11463)<br>*CausalViT: A Native Causal Vision Encoder at Million-Token Scale* | 細かい空間セマンティクスを維持しながら一定の履歴メモリで数百万の視覚トークンへと拡張可能な、ネイティブな因果ビジョンエンコーダー「CausalViT」を提案した。大規模な事前学習と独自のスパーストークン選択により、画像・動画理解タスクにおいて既存の主流ビジョンエンコーダーを上回る性能を達成しつつ、後続LLMのコストを大幅に削減した。 | HF Upvotes 75 / 統合スコア 28.1 | 2026-12-07 | [本文PDF](https://arxiv.org/pdf/2612.11463)<br>[詳細](https://arxiv.org/abs/2612.11463) |

### 🎨 マルチモーダル・画像・動画・音声（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Bench2Drive-VL：ビジョン言語モデルを用いた閉ループ自動運転のためのベンチマーク**](https://arxiv.org/pdf/2604.01259)<br>*Bench2Drive-VL: Benchmarks for Closed-Loop Autonomous Driving with Vision-Language Models* | オープンループ評価の限界を克服するため、ビジョン・言語モデル（VLM）を閉ループの自動運転環境に組み込んで評価する新しいベンチマーク「Bench2Drive-VL」を提案した。多様な駆動状況に対応する質問応答ペアを自動生成する「DriveCommenter」と統一インターフェースを導入し、人間の収集データには現れない未知の状態でのモデル性能評価を実現した。 | IF相当 29.0 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 被引用 16 / 統合スコア 60.0 | 2026-12-10 / IEEE Transactions on Pattern Analysis and Machine Intelligence | [本文PDF](https://arxiv.org/pdf/2604.01259)<br>[詳細](https://doi.org/10.1109/tpami.2026.3761762) |
| 2 | [**深層学習を活用した生細胞における細胞内動態と代謝のラベルフリー多モーダル体積イメージング**](https://www.nature.com/articles/s41592-026-03388-0)<br>*Deep learning-enabled label-free multimodal volumetric imaging of intracellular dynamics and metabolism in live cells* | 化学的、代謝的、時空間的な動態データを深層学習による画像復元・分析・再構築技術と統合することで、生細胞サンプルを対象としたラベルフリーの多モーダル体積イメージング手法を実現した。 | IF相当 36.1 (Nature Methods) / 統合スコア 57.0 | 2026-12-11 / Nature Methods | [本文](https://www.nature.com/articles/s41592-026-03388-0) |
| 3 | [**コードとしてのピクセル：より良い画像拡散のための言語モデルプログラム**](https://arxiv.org/pdf/2612.17346)<br>*Code as Pixels: Language Model Programs for Better Image Diffusion* | 中間拡散ステップにおいて言語モデルプログラムを用いてピクセルを編集する、トレーニング不要のフレームワークを提案した。ファインチューニングなしで、高精度なテキストからの画像生成とドリフトのないマルチターン編集を可能にした。 | HF Upvotes 36 / GitHub ★249 / 統合スコア 31.9 | 2026-12-10 | [本文PDF](https://arxiv.org/pdf/2612.17346)<br>[詳細](https://arxiv.org/abs/2612.17346) |
| 4 | [**トークンメモリ検索を用いたフィードフォワード型長系列ストリーミング3Dガウススプラッティング**](https://arxiv.org/pdf/2612.17335)<br>*Feed-Forward Long Sequence Streaming 3D Gaussian Splatting with Token Memory Retrieval* | 長系列の3Dガウススプラッティングにおいて、重複領域での冗長なガウス生成や累積的な誤差を解決するため、過去のチャンク情報を空間メモリとトークンメモリから検索・再利用する「ReMemSplat」を提案した。これにより、再構築済み領域の再生成を防ぎつつ、効率的でスケーラブルなシーンのストリーミング再構築を実現した。 | HF Upvotes 27 / GitHub ★24 / 統合スコア 28.2 | 2026-12-10 | [本文PDF](https://arxiv.org/pdf/2612.17335)<br>[詳細](https://arxiv.org/abs/2612.17335) |
| 5 | [**因果的セルフフォーシング：インタラクティブな動画モデル蒸留において因果的教師は双方向教師に勝る**](https://arxiv.org/pdf/2611.38678)<br>*Causal Self Forcing: Causal Teachers Beat Bidirectional Teachers in Interactive Video Model Distillation* | ノイズを加えた履歴のもとで拡散フォーシング教師にオンポリシーの生徒のロールアウトをスコアリングさせる「Causal Self Forcing」を提案し、少ステップの自己回帰型動画世界モデルを訓練した。これにより、同等の蒸留ベースラインや大規模モデルと比較して、長尺動画生成の品質が大幅に向上した。 | HF Upvotes 27 / 機関: alibaba / 統合スコア 27.7 | 2026-11-28 | [本文PDF](https://arxiv.org/pdf/2611.38678)<br>[詳細](https://arxiv.org/abs/2611.38678) |

### ⚡ 推論最適化・ハードウェア・効率計算（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**機械学習で因果関係を出し抜こうとする試み：探索的研究におけるモデル説明可能性手法の限界**](https://arxiv.org/pdf/2202.09875)<br>*Trying to outrun causality with machine learning: Limitations of model explainability techniques for exploratory research.* | 心理学などの探索的研究において、複雑な現象を理解するために機械学習のモデル説明可能性手法を使用するアプローチの限界を分析した。機械学習アルゴリズムがデータの基礎的な因果構造に強く依存するため、説明可能性手法で重要でないと判断された変数も実際には結果と強く関連している可能性があることを数学的に示した。 | IF相当 10.6 (Psychological Methods) / 被引用 25 / 統合スコア 39.3 | 2026-12-01 / Psychological Methods | [本文PDF](https://arxiv.org/pdf/2202.09875)<br>[詳細](https://doi.org/10.1037/met0000699) |
| 2 | [**StruC：輪郭潜在フローを通じた構造化SVG生成**](https://arxiv.org/pdf/2612.15910)<br>*StruC: Structured SVG Generation via Contour Latent Flow* | 構造化された潜在フローモデルを用いて層状の輪郭占有率と局所的な輪郭断片を学習し、ラスター画像から編集可能なSVGを生成する手法「StruC」を提案した。これにより、構造の復元精度と編集性が大幅に向上した。 | HF Upvotes 40 / 機関: Amazon / 統合スコア 30.1 | 2026-12-09 | [本文PDF](https://arxiv.org/pdf/2612.15910)<br>[詳細](https://arxiv.org/abs/2612.15910) |

### 🔬 ロボティクス・科学AI・実世界応用（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**FairVision：眼疾患スクリーニングにおける公平な深層学習のための公正なアイデンティティスケーリング**](https://arxiv.org/pdf/2310.02492)<br>*FairVision: Fair Identity Scaling for Equitable Deep Learning in Eye Disease Screening* | 3D医療画像モデルにおける公平性の研究不足を解消するため、著者らは複数の保護属性と眼疾患に関する大規模な3D医療公平性データセット「Harvard-FairVision」を構築し、モデルの偏見を明らかにした。そして、モデルの全体的な性能と公平性を同時に向上させる新しい公正なアイデンティティスケーリング（FIS）法を提案し、既存の最先端手法を上回る結果を示した。 | IF相当 29.0 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 機関: Harvard University / 被引用 46 / 統合スコア 66.0 | 2026-12-10 / IEEE Transactions on Pattern Analysis and Machine Intelligence | [本文PDF](https://arxiv.org/pdf/2310.02492)<br>[詳細](https://doi.org/10.1109/tpami.2026.3762017) |
| 2 | [**MobileRUA：家庭内モバイルマニピュレーションのためのエージェントフレームワーク**](https://arxiv.org/pdf/2612.14377)<br>*MobileRUA: An Agent Framework for Household Mobile Manipulation* | 部屋をまたいだ探索と両手によるマニピュレーションを統合するため、空間プロンプトやオフライン言語事前知識、2階層のプリミティブを組み合わせた汎用ロボットエージェントフレームワーク「MobileRUA」を提案した。タスクごとの訓練なしで、BEHAVIOR-1Kなどのベンチマークにおいて既存の最先端手法を大きく上回る成功率を達成した。 | HF Upvotes 31 / GitHub ★44 / 機関: Peking University / 統合スコア 31.6 | 2026-12-09 | [本文PDF](https://arxiv.org/pdf/2612.14377)<br>[詳細](https://arxiv.org/abs/2612.14377) |
| 3 | [**世界モデルの予見機能を持つリアルタイムVLA**](https://arxiv.org/pdf/2612.17132)<br>*Real-Time VLAs with World Model Foresight* | 非同期なVLA（Vision-Language-Action）推論とロボットの物理実行を整合させるため、ホライズン条件付き世界モデルを用いて実行時の観測を予測する「WM4VLA」を提案し、低遅延でのリアルタイム制御を実現した。 | HF Upvotes 20 / GitHub ★19 / 機関: Tsinghua University / 統合スコア 28.2 | 2026-12-10 | [本文PDF](https://arxiv.org/pdf/2612.17132)<br>[詳細](https://arxiv.org/abs/2612.17132) |

### 🛡️ 安全性・アライメント・評価・社会影響（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**VideoMark：2D-VAEビデオ拡散モデルのためのトレーニング不要なウォーターマーキング**](https://openreview.net/forum?id=Ml4KILKIQ9)<br>*VideoMark: Training-Free Watermarking for 2D-VAE Video Diffusion Models* | ビデオ拡散モデルに対して、モデルの再学習を行わずにガウス初期化ノイズの符号を変調して誤り訂正符号を埋め込むトレーニング不要のウォーターマーク手法「VideoMark」を提案した。フレーム間の対応関係を復元する時間的マッチングモジュール（TMM）を導入することで、フレームの並び替えや圧縮が行われた環境でも正確なウォーターマーク抽出を実現した。 | IF相当 18.0 (Transactions on machine learning research) / 機関: The Hong Kong University of Science and Technology (Guangzhou) / 被引用 35 / 統合スコア 52.2 | 2026-12-01 / Transactions on machine learning research | [本文](https://openreview.net/forum?id=Ml4KILKIQ9)<br>[詳細](https://doi.org/10.48550/arxiv.2504.16359) |
