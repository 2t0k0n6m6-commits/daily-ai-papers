# 📚 毎朝のAI論文ダイジェスト（2026-12-31）

- **選定本数**: 15本（候補総数: 高IF査読誌 69件 [RSS 38 / OpenAlex 31] / HF Daily Papers 93件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🔬 ロボティクス・科学AI・実世界応用 | [**AhaRobot: 身体性AIに向けた低コスト・オープンソースの双腕モバイルマニピュレータ**](https://arxiv.org/pdf/2503.10070)<br>*AhaRobot: A Low-Cost Open-Source Bimanual Mobile Manipulator for Embodied AI* | 商用マニピュレータの高コストや展開の難しさを解決するため、低コストかつ完全にオープンソースな双腕モバイルマニピュレータ「AhaRobot」を提案した。SCARA型のハードウェア設計、バックラッシュを抑制する最適化制御スタック、26面マーカーハンドルを用いた遠隔操作インターフェースを統合している。実験の結果、総コスト1,000ドルという低価格ながら0.7mmの再現性を達成し、トラッキング誤差の大幅な削減とデータ収集効率の向上を実現した。 | IF相当 9.9 (IEEE Transactions on Automation Science and Engineering) / 被引用 11 / 統合スコア 50.4 | [本文PDF](https://arxiv.org/pdf/2503.10070)<br>[詳細](https://doi.org/10.1109/tase.2026.3754468) |
| 2 | 🛡️ 安全性・アライメント・評価・社会影響 | [**セマンティックマッチ評価を備えた電子カルテ検索のための多面的ベンチマーク**](https://www.nature.com/articles/s41597-026-08709-8_reference.pdf)<br>*A multi-faceted benchmark for electronic health record retrieval with semantic match assessment* | 電子カルテ（EHR）検索の開発における公開ベンチマークの不足を解決するため、新しい評価用ベンチマーク「CliniQ」を構築した。単一患者および複数患者の検索設定に対応し、大規模言語モデルを活用してアノテーションされた大量のクエリと関連性判断を含んでいる。さらに、文字列一致と多様なセマンティック一致の分類に基づく意味的ギャップの評価を導入し、既存の検索手法の包括的な比較分析を可能にした。 | IF相当 10.6 (Scientific Data) / 機関: Tsinghua University / 被引用 11 / 統合スコア 45.2 | [本文PDF](https://www.nature.com/articles/s41597-026-08709-8_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41597-026-08709-8) |
| 3 | 🛡️ 安全性・アライメント・評価・社会影響 | [**SpecMol: 大規模言語モデルを通じた分光法に基づく分子モデリングと評価**](https://arxiv.org/pdf/2509.21861)<br>*SpecMol: Spectroscopy-Grounded Molecular Modeling and Evaluation via Large Language Models* | 分子科学において分光法中心のワークフローに共通のテキストインターフェースや評価基準が欠けている課題を解決するため、スペクトル、分子文字列、3D座標をタグ付きテキストとしてシリアライズする7Bモデル「SpecMol」と評価スイート「SpecMol-Bench」を提案した。単一のフォーマットとスコアリング規則の下で、スペクトル・構造間の変換や分子のQ&Aなど多様なタスクを統一的に評価できることを示した。 | IF相当 7.8 (Journal of Chemical Information and Modeling) / 機関: Carnegie Mellon University / 被引用 11 / 統合スコア 41.4 | [本文PDF](https://arxiv.org/pdf/2509.21861)<br>[詳細](https://doi.org/10.1021/acs.jcim.6c02724) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**LossSlice: 共有KVトランスフォーマーにおけるコンテキストアクセスとトークン更新の分離**](https://arxiv.org/pdf/2612.46746)<br>*LossSlice: Decoupling Context Access from Token Updates in Shared-KV Transformers* | マルチターンのエージェントファインチューニングやポリシー更新を高速化するため、共有されたキーバリュー状態を通じてコンテキストにアクセスする上層の監視対象位置のみを更新する「LossSlice」を提案した。勾配を保持しつつ、繰り返し型の読取専用レイヤーによって低コストな深さを実現した。 | HF Upvotes 16 / GitHub ★10 / 統合スコア 20.3 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.46746)<br>[詳細](https://arxiv.org/abs/2612.46746) |

### 🤖 AIエージェント・コーディング・ツール活用（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**分布シフトに対してロバストな最適分類木の学習**](https://arxiv.org/pdf/2310.17772)<br>*Learning Optimal Classification Trees Robust to Distribution Shifts* | デプロイ後のデータが訓練データと異なる「分布シフト」により分類木の信頼性が低下する問題を解決するため、混合整数最適化と頑健最適化を組み合わせた新しい手法を提案した。解釈可能性を維持したまま分布の変化に対する耐性を高め、多様なデータセットで安定した予測性能を維持できることを示した。 | IF相当 6.2 (Operations Research) / 被引用 11 / 統合スコア 32.6 | 2026-12-29 / Operations Research | [本文PDF](https://arxiv.org/pdf/2310.17772)<br>[詳細](https://doi.org/10.1287/opre.2024.0711) |
| 2 | [**エージェントがモデルの重みを書き換えられるとき**](https://arxiv.org/pdf/2612.44245)<br>*When Agents Can Rewrite Model Weights* | 勾配を用いずにLLMエージェントが直接モデルの重みを編集することで性能を向上させられるかを検証した。応答フォーマットの制御、訓練時の不具合の修復、アーキテクチャの再構築においてエージェントが成功を収め、少数の重みの編集によって特定のバグが大幅に改善されることを示した。これはデータエンジニアリングやアルゴリズム設計に並ぶ、新しいモデル制御の可能性を提示している。 | HF Upvotes 84 / GitHub ★3 / 統合スコア 30.0 | 2026-12-28 | [本文PDF](https://arxiv.org/pdf/2612.44245)<br>[詳細](https://arxiv.org/abs/2612.44245) |
| 3 | [**Ruler-SI: エージェントの自己改善のためのノイズ校正適応型検証**](https://arxiv.org/pdf/2612.43788)<br>*Ruler-SI: Noise-Calibrated Adaptive Validation for Agent Self-Improvement* | エージェントの自己改善における評価ノイズが真の改善の判断を妨げる問題を解決するため、観測されたスコア差とノイズに基づいて評価予算を適応的に配分するプラグイン検証フレームワーク「Ruler-SI」を提案した。有望でない候補を早期に棄却し、比較に予算を集中させることで、テスト性能の向上を維持しつつ評価トークン数を大幅に削減することに成功した。 | HF Upvotes 45 / GitHub ★11 / 統合スコア 26.9 | 2026-12-27 | [本文PDF](https://arxiv.org/pdf/2612.43788)<br>[詳細](https://arxiv.org/abs/2612.43788) |
| 4 | [**超長期エージェント型強化学習のための焦点化クレジット割り当て**](https://arxiv.org/pdf/2612.37570)<br>*Focal Credit Assignment for Ultra Long-Horizon Agentic Reinforcement Learning* | 長期的なLLMエージェントの強化学習におけるクレジット割り当ての困難さを解決するため、局所的なアクション修正を用いた「FocalRL」を提案した。価値の変化が少数のアクションに集中しているという観察に基づき、エラー箇所を特定して局所的な修正と評価を行い、従来の軌跡全体のアドバンテージ計算を補うことで、効率的なポリシー最適化を実現した。 | HF Upvotes 17 / GitHub ★4 / 機関: Microsoft / 統合スコア 26.1 | 2026-12-22 | [本文PDF](https://arxiv.org/pdf/2612.37570)<br>[詳細](https://arxiv.org/abs/2612.37570) |
| 5 | [**ForenEvolve: AI生成画像検知のための仮説駆動型プログラム進化**](https://arxiv.org/pdf/2612.47029)<br>*ForenEvolve: Hypothesis-Driven Program Evolution for AI-Generated Image Detection* | AI生成画像の検知性能を向上させるため、言語モデルエージェントを活用してフォレンジック特徴量や画像変換にわたる検知プログラムを進化させる手法「ForenEvolve」を提案した。公開ベンチマークにおいて最先端の検知性能を達成している。 | HF Upvotes 7 / GitHub ★17 / 機関: Tsinghua-IVG / 統合スコア 25.8 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.47029)<br>[詳細](https://arxiv.org/abs/2612.47029) |

### 🎨 マルチモーダル・画像・動画・音声（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**GWM-Elysium-v1: リアルタイム・オムニストリーミングインタラクションに向けたエージェント駆動型ワールドモデル**](https://arxiv.org/pdf/2612.45408)<br>*GWM-Elysium-v1: Towards Agent-Driven World Models for Real-Time Omni Streaming Interaction* | エージェントの計画と連続的な生成の統合が困難であるという課題を解決するため、高レベルな意図と細かい生成を結びつける「GWM-Elysium-v1」を提案した。オムニプランナーとオムニストリーミングレンダラーを共同設計することで、リアルタイムでの豊かな視聴覚インタラクションとワールド状態の維持を両立し、シームの破れ率の大幅な削減に成功した。 | HF Upvotes 139 / GitHub ★79 / 統合スコア 33.5 | 2026-12-28 | [本文PDF](https://arxiv.org/pdf/2612.45408)<br>[詳細](https://arxiv.org/abs/2612.45408) |
| 2 | [**YiMu: 多様なコントロールによるリアルタイムのアバター操作**](https://arxiv.org/pdf/2612.45409)<br>*YiMu: Direct Your Avatar in Real Time with Versatile Control* | テキスト指示により同期された音声とビデオを制御し、リアルタイムのアバター生成を可能にするインタラクションビデオ生成モデルファミリー「YiMu v1」を開発した。動的なコントロールを通じて、現実的で応答性の高いアバターの生成を実現している。 | HF Upvotes 87 / GitHub ★95 / 統合スコア 32.8 | 2026-12-28 | [本文PDF](https://arxiv.org/pdf/2612.45409)<br>[詳細](https://arxiv.org/abs/2612.45409) |
| 3 | [**PixelWorld: ピクセルプログラミングによる物理的に一貫した動画生成**](https://arxiv.org/pdf/2612.47147)<br>*PixelWorld: Physically Consistent Video Generation with Pixel Programming* | 既存の動画生成モデルが抱える物理的整合性の欠如という課題を解決するため、LLMがPythonコードを記述・実行して物理力学を計算し、生RGBフレームを直接出力するトレーニング不要のフレームワーク「PixelWorld」を提案した。外部の物理エンジンや3Dレンダラーを用いず、9つのベンチマークにおいて既存の拡散モデルベースの手法を大きく上回る性能を達成した。 | HF Upvotes 20 / GitHub ★34 / 統合スコア 26.6 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.47147)<br>[詳細](https://arxiv.org/abs/2612.47147) |

### ⚡ 推論最適化・ハードウェア・効率計算（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Robota-PD: 特権蒸留によるロボット用エージェントの推論圧縮と訓練加速**](https://arxiv.org/pdf/2612.46308)<br>*Robota-PD: Compressing Reasoning and Accelerating Training in Robot-Use Agents via Privileged Distillation* | ロボット用ビジョン言語エージェントの推論と強化学習にかかるコストを削減するため、凍結された教師モデルが報酬とアドバンテージを通じて生徒モデルを誘導する特権蒸留手法を提案した。成功率の向上とトークン効率の改善を同時に達成している。 | HF Upvotes 5 / 機関: NVIDIA / 統合スコア 17.6 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.46308)<br>[詳細](https://arxiv.org/abs/2612.46308) |

### 🔬 ロボティクス・科学AI・実世界応用（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**AhaRobot: 身体性AIに向けた低コスト・オープンソースの双腕モバイルマニピュレータ**](https://arxiv.org/pdf/2503.10070)<br>*AhaRobot: A Low-Cost Open-Source Bimanual Mobile Manipulator for Embodied AI* | 商用マニピュレータの高コストや展開の難しさを解決するため、低コストかつ完全にオープンソースな双腕モバイルマニピュレータ「AhaRobot」を提案した。SCARA型のハードウェア設計、バックラッシュを抑制する最適化制御スタック、26面マーカーハンドルを用いた遠隔操作インターフェースを統合している。実験の結果、総コスト1,000ドルという低価格ながら0.7mmの再現性を達成し、トラッキング誤差の大幅な削減とデータ収集効率の向上を実現した。 | IF相当 9.9 (IEEE Transactions on Automation Science and Engineering) / 被引用 11 / 統合スコア 50.4 | 2026-12-23 / IEEE Transactions on Automation Science and Engineering | [本文PDF](https://arxiv.org/pdf/2503.10070)<br>[詳細](https://doi.org/10.1109/tase.2026.3754468) |
| 2 | [**深層残差ネットワークはワッサースタイン空間における測地線を学習する**](https://arxiv.org/pdf/2102.09235)<br>*Deep Residual Networks Learn the Geodesic Curve in the Wasserstein Space* | 深層ニューラルネットワーク（DNN）、特にResNetが訓練中に学習するダイナミクスが十分に解明されていない問題に取り組んだ。連続方程式を用いてResNetの順伝播をモデル化し、L2正則化を行ったResNetが最適輸送写像によって誘導されるワッサースタイン空間上の測地線曲線を学習しようとすることを示した。また、数値実験を通じて、ResNetのデータ軌跡が直線的であり、学習された写像が最適輸送写像に近いことを実証した。 | IF相当 5.3 (Journal of Machine Learning) / 被引用 12 / 統合スコア 30.8 | 2026-12-29 / Journal of Machine Learning | [本文PDF](https://arxiv.org/pdf/2102.09235)<br>[詳細](https://doi.org/10.4208/jml.260626) |

### 🛡️ 安全性・アライメント・評価・社会影響（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**セマンティックマッチ評価を備えた電子カルテ検索のための多面的ベンチマーク**](https://www.nature.com/articles/s41597-026-08709-8_reference.pdf)<br>*A multi-faceted benchmark for electronic health record retrieval with semantic match assessment* | 電子カルテ（EHR）検索の開発における公開ベンチマークの不足を解決するため、新しい評価用ベンチマーク「CliniQ」を構築した。単一患者および複数患者の検索設定に対応し、大規模言語モデルを活用してアノテーションされた大量のクエリと関連性判断を含んでいる。さらに、文字列一致と多様なセマンティック一致の分類に基づく意味的ギャップの評価を導入し、既存の検索手法の包括的な比較分析を可能にした。 | IF相当 10.6 (Scientific Data) / 機関: Tsinghua University / 被引用 11 / 統合スコア 45.2 | 2026-12-30 / Scientific Data | [本文PDF](https://www.nature.com/articles/s41597-026-08709-8_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41597-026-08709-8) |
| 2 | [**SpecMol: 大規模言語モデルを通じた分光法に基づく分子モデリングと評価**](https://arxiv.org/pdf/2509.21861)<br>*SpecMol: Spectroscopy-Grounded Molecular Modeling and Evaluation via Large Language Models* | 分子科学において分光法中心のワークフローに共通のテキストインターフェースや評価基準が欠けている課題を解決するため、スペクトル、分子文字列、3D座標をタグ付きテキストとしてシリアライズする7Bモデル「SpecMol」と評価スイート「SpecMol-Bench」を提案した。単一のフォーマットとスコアリング規則の下で、スペクトル・構造間の変換や分子のQ&Aなど多様なタスクを統一的に評価できることを示した。 | IF相当 7.8 (Journal of Chemical Information and Modeling) / 機関: Carnegie Mellon University / 被引用 11 / 統合スコア 41.4 | 2026-12-24 / Journal of Chemical Information and Modeling | [本文PDF](https://arxiv.org/pdf/2509.21861)<br>[詳細](https://doi.org/10.1021/acs.jcim.6c02724) |
| 3 | [**信頼できる医療画像AIの基礎としての不確実性：包括的レビュー**](https://iopscience.iop.org/article/10.1088/1361-6560/aecbee/pdf)<br>*Uncertainty as a foundation for trustworthy medical imaging AI: a comprehensive review* | 医療画像AIにおける不確実性定量化（UQ）が技術的出力にとどまり臨床判断に活用されていない翻訳ギャップを明らかにするため、133件の文献に基づくレビューを実施した。単一のUQ手法の優位性はないものの、アンサンブル法やキャリブレーション、選択的予測の有用性を整理した。今後はセグメンテーションなどの後ろ向き検証から、前向きな臨床ワークフローへの統合が中心課題になると主張している。 | IF相当 4.1 (Physics in Medicine and Biology) / 被引用 12 / 統合スコア 27.9 | 2026-12-28 / Physics in Medicine and Biology | [本文](https://iopscience.iop.org/article/10.1088/1361-6560/aecbee/pdf)<br>[詳細](https://doi.org/10.1088/1361-6560/aecbee) |
