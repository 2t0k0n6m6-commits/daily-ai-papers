# 📚 毎朝のAI論文ダイジェスト（2026-12-21）

- **選定本数**: 15本（候補総数: 高IF査読誌 73件 [RSS 39 / OpenAlex 34] / HF Daily Papers 56件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🧠 LLM・推論・基盤モデル | [**AIチャットボットは誤情報対策に驚くほど有効か、そしてそれは持続するか**](https://www.science.org/doi/abs/10.1126/science.aen8496?af=R)<br>*AI chatbots are surprisingly good at fighting misinformation. Will it last?* | AIチャットボットが誤情報の拡散に対抗する有効性を検証し、その効果が長期間持続するかどうかを分析した研究。急速に進歩するAIのファクトチェックや情報浄化における可能性と限界を明らかにしている。 | IF相当 44.7 (Science) / 統合スコア 57.0 | [本文](https://www.science.org/doi/abs/10.1126/science.aen8496?af=R) |
| 2 | 🧠 LLM・推論・基盤モデル | [**臨床基盤モデルにおける患者プライバシーの保護**](https://www.science.org/doi/abs/10.1126/science.aeh8575?af=R)<br>*Protecting patient privacy in clinical foundation models* | 医療分野の基盤モデルにおいて、機密性の高い患者のプライバシーを守りながら高精度な分析を実現する手法を検討した。医療AIの安全な臨床導入に向けたプライバシー保護の枠組みを提案し、その実用性を示した。 | IF相当 44.7 (Science) / 統合スコア 57.0 | [本文](https://www.science.org/doi/abs/10.1126/science.aeh8575?af=R) |
| 3 | 🔬 ロボティクス・科学AI・実世界応用 | [**フィールドロボティクスにおける10年の進歩**](https://www.science.org/doi/abs/10.1126/scirobotics.aem4746?af=R)<br>*Ten years of advances in field robotics* | 過去10年間にわたる野外ロボット技術の目覚ましい進化を総括した論文。実環境での適応力向上やセンサー技術の発展が、実用化の範囲を大きく広げた成果を体系的にまとめている。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.aem4746?af=R) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**AIチャットボットは誤情報対策に驚くほど有効か、そしてそれは持続するか**](https://www.science.org/doi/abs/10.1126/science.aen8496?af=R)<br>*AI chatbots are surprisingly good at fighting misinformation. Will it last?* | AIチャットボットが誤情報の拡散に対抗する有効性を検証し、その効果が長期間持続するかどうかを分析した研究。急速に進歩するAIのファクトチェックや情報浄化における可能性と限界を明らかにしている。 | IF相当 44.7 (Science) / 統合スコア 57.0 | 2026-12-17 / Science | [本文](https://www.science.org/doi/abs/10.1126/science.aen8496?af=R) |
| 2 | [**臨床基盤モデルにおける患者プライバシーの保護**](https://www.science.org/doi/abs/10.1126/science.aeh8575?af=R)<br>*Protecting patient privacy in clinical foundation models* | 医療分野の基盤モデルにおいて、機密性の高い患者のプライバシーを守りながら高精度な分析を実現する手法を検討した。医療AIの安全な臨床導入に向けたプライバシー保護の枠組みを提案し、その実用性を示した。 | IF相当 44.7 (Science) / 統合スコア 57.0 | 2026-12-17 / Science | [本文](https://www.science.org/doi/abs/10.1126/science.aeh8575?af=R) |
| 3 | [**専門家による査読付きベンチマークと地層検層解釈特化型LLM**](https://arxiv.org/pdf/2612.29327)<br>*Expert-Reviewed Benchmark and Domain-Specialized LLM for Subsurface Well-Log Interpretation* | 石油・ガス探査における複雑な地層検層解釈の自動化を目的として、専門家が査読した初のベンチマーク「WellLogBench」と特化型LLMファミリーを構築した。専用ライブラリによるコンテキストの効率的な圧縮と最先端の事後学習手法により、高い解釈性能とトークン効率を両立した。 | HF Upvotes 4 / GitHub ★1 / 採択/掲載: ICLR / 統合スコア 24.5 | 2026-12-17 | [本文PDF](https://arxiv.org/pdf/2612.29327)<br>[詳細](https://arxiv.org/abs/2612.29327) |
| 4 | [**REINFORCE-K：KL正則化重要度サンプリングを用いた安定な非同期強化学習**](https://arxiv.org/pdf/2612.27713)<br>*REINFORCE-K: Stable Asynchronous RL with KL-Regularized Importance Sampling* | 言語モデルの非同期強化学習における重要度サンプリングの不安定性を解消するため、前方KLペナルティを導入した手法「REINFORCE-K」を提案した。重みのズレやカーネルの不一致に起因する分散を理論的に抑え込み、複雑な長期ツール呼び出しタスクにおいて安定かつ優れた性能を発揮することを示した。 | HF Upvotes 13 / 機関: NVIDIA / 統合スコア 23.2 | 2026-12-17 | [本文PDF](https://arxiv.org/pdf/2612.27713)<br>[詳細](https://arxiv.org/abs/2612.27713) |
| 5 | [**テキストLLMは直接音声を読み書きできるか？フロンティアモデルのためのクロスドメイン聴覚チェックアップ**](https://arxiv.org/pdf/2612.22854)<br>*Can Text-LLMs Directly Read and Write Audio? A Cross-Domain Auditory Check-up for Frontier Models* | 大規模言語モデルがスペクトログラムの読み取りや音声合成プログラムの記述を行えるかを評価するベンチマーク「AudioGram」を提案した。音響モデリングと意味的復元の間にあるドメイン固有の非対称性やギャップを明らかにした。 | HF Upvotes 20 / GitHub ★23 / 統合スコア 22.3 | 2026-12-14 | [本文PDF](https://arxiv.org/pdf/2612.22854)<br>[詳細](https://arxiv.org/abs/2612.22854) |

### 🤖 AIエージェント・コーディング・ツール活用（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**CaveAgent：LLMをステートフルなランタイムオペレーターへと変革する**](https://arxiv.org/pdf/2601.01569)<br>*CaveAgent: Transforming LLMs into Stateful Runtime Operators* | LLMの長期的なツール利用における文脈のドリフトやマルチターン依存性の課題を解決するため、永続的なPython環境を組み合わせたフレームワーク「CaveAgent」を提案した。推論ストリームと実行状態を分離することで外部メモリを実現し、Tau-benchなどのタスクで高い成功率と優れたトークン効率を達成した。 | IF相当 23.3 (ACM Transactions on Intelligent Systems and Technology) / 被引用 19 / 統合スコア 49.7 | 2026-12-19 / ACM Transactions on Intelligent Systems and Technology | [本文PDF](https://arxiv.org/pdf/2601.01569)<br>[詳細](https://doi.org/10.1145/3872974) |
| 2 | [**Codar-Bio-Bench：証拠に基づくマルチモーダルスコアリングを用いたオープンエンドなバイオインフォマティクス研究における自律エージェントの評価**](https://arxiv.org/pdf/2612.25928)<br>*Codar-Bio-Bench: Evaluating Autonomous Agents on Open-Ended Bioinformatics Studies with Evidence-Grounded Multimodal Scoring* | オープンエンドなバイオインフォマティクス研究を遂行する自律エージェントの能力を評価するためのベンチマーク「Codar-Bio-Bench」を構築した。サンドボックス環境での解析実行結果やレポートをマルチモーダルな評価器で多角的に検証し、エージェントの再現性と主張の妥当性を評価した。 | HF Upvotes 19 / GitHub ★17 / 統合スコア 21.8 | 2026-12-16 | [本文PDF](https://arxiv.org/pdf/2612.25928)<br>[詳細](https://arxiv.org/abs/2612.25928) |

### 🎨 マルチモーダル・画像・動画・音声（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**因数分解近似を用いたマスク拡散モデルの誤差評価と最適スケジュール**](http://jmlr.org/papers/v27/25-2766.html)<br>*Error Bounds and Optimal Schedules for Masked Diffusions with Factorized Approximations* | 離散データの生成モデルであるマスク拡散モデル（MDM）の計算コストと精度のトレードオフを理論的に解析した研究。データ次元に依存しない一般的な誤差評価の上限を導き出し、データ分布の情報プロファイルに基づいた最適なサンプリングスケジュールを特定した。 | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-21 / JMLR | [本文](http://jmlr.org/papers/v27/25-2766.html) |
| 2 | [**StereoGraft：ステレオ分岐による学習不要のテキストからステレオ動画への生成**](https://arxiv.org/pdf/2612.29130)<br>*StereoGraft: Training-Free Text-To-Stereo Video Generation Via Stereo Branching* | 既存の学習済みテキスト動画生成モデルを改変せず、深層誘導型ラテントワーピングを用いて左映像のサンプリング軌跡から右映像を分岐させることでステレオ動画生成を実現した。追加の学習なしに視点間の整合性を維持しつつステレオ動画を生成できることが示された。 | HF Upvotes 24 / GitHub ★18 / 統合スコア 23.3 | 2026-12-17 | [本文PDF](https://arxiv.org/pdf/2612.29130)<br>[詳細](https://arxiv.org/abs/2612.29130) |

### ⚡ 推論最適化・ハードウェア・効率計算（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**SceneCompiler：動画に対するトークン効率の良い空間推論のための「構築を減らし、より良く見る」手法**](https://arxiv.org/pdf/2612.26210)<br>*SceneCompiler: Build Less, See Better for Token-Efficient Spatial Reasoning over Videos* | 単眼動画からの空間推論において全フレーム処理によるトークン消費の膨大さを解決するため、質問に必要なシーンの一部のみを3D構造として構築・レンダリングする学習不要のフレームワーク「SceneCompiler」を提案した。既存の動画QAを上回る精度を約3分の1の推論コストで達成した。 | HF Upvotes 21 / GitHub ★19 / 統合スコア 22.5 | 2026-12-16 | [本文PDF](https://arxiv.org/pdf/2612.26210)<br>[詳細](https://arxiv.org/abs/2612.26210) |
| 2 | [**DirectAct：行動専門モデルはノイズ除去なしにアクションチャンクを直接予測できる**](https://arxiv.org/pdf/2612.29037)<br>*DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising* | ロボット制御モデルなどで用いられる反復的ノイズ除去による行動生成の計算コストを削減するため、決定論的にアクションチャンクを直接予測する手法「DirectAct」を提案した。ノイズサンプリングや速度統合を不要としつつ、従来のフローマッチングと同等の優れた制御性能を維持できることを実証した。 | HF Upvotes 19 / GitHub ★14 / 統合スコア 21.6 | 2026-12-17 | [本文PDF](https://arxiv.org/pdf/2612.29037)<br>[詳細](https://arxiv.org/abs/2612.29037) |

### 🔬 ロボティクス・科学AI・実世界応用（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**フィールドロボティクスにおける10年の進歩**](https://www.science.org/doi/abs/10.1126/scirobotics.aem4746?af=R)<br>*Ten years of advances in field robotics* | 過去10年間にわたる野外ロボット技術の目覚ましい進化を総括した論文。実環境での適応力向上やセンサー技術の発展が、実用化の範囲を大きく広げた成果を体系的にまとめている。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | 2026-12-16 / Science Robotics | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.aem4746?af=R) |
| 2 | [**ソフトロボティクスの10年の成長**](https://www.science.org/doi/abs/10.1126/scirobotics.ael7360?af=R)<br>*Ten years of soft robotics growth* | 柔軟な素材を活かしたソフトロボット分野の過去10年の発展の軌跡を振り返る。新素材の開発や制御技術の革新により、人間との親和性が高い多様な応用が可能になったことを示している。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | 2026-12-16 / Science Robotics | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.ael7360?af=R) |

### 🛡️ 安全性・アライメント・評価・社会影響（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**自動運転システムのテストにおける生成AIの活用：サーベイ**](https://dl.acm.org/doi/10.1145/3806653)<br>*Generative AI for Testing of Autonomous Driving Systems: A Survey* | 自動運転システムの安全性を効率的に検証するための生成AIの応用研究を系統的に調査した論文。92件の先行研究を分析して6つの主要な応用カテゴリに分類し、評価用データセットやシミュレータ等のリソースを整理するとともに、今後の研究課題を提示した。 | IF相当 14.7 (ACM Transactions on Software Engineering and Methodology) / 被引用 18 / 統合スコア 43.5 | 2026-12-16 / ACM Transactions on Software Engineering and Methodology | [本文](https://dl.acm.org/doi/10.1145/3806653)<br>[詳細](https://doi.org/10.1145/3806653) |
| 2 | [**より安全なポリシーのためのDangerWorld：安全クリティカルな世界モデル学習による自動運転ポリシーの安全性向上**](https://arxiv.org/pdf/2612.29367)<br>*DangerWorld for Safer Policy: Learning Safety-critical World Models for Safer Autonomous Driving Policies* | 自動運転における安全性を高めるため、視覚履歴やメタ行動から安全および危険な走行未来を予測する安全クリティカルな世界モデル「DangerWorld」を提案した。危険な行動を削減するポリシーのファインチューニングと安全性ベンチマークを可能にした。 | HF Upvotes 5 / 機関: NVIDIA / 統合スコア 21.6 | 2026-12-17 | [本文PDF](https://arxiv.org/pdf/2612.29367)<br>[詳細](https://arxiv.org/abs/2612.29367) |
