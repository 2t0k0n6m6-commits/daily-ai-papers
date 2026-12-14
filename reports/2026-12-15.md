# 📚 毎朝のAI論文ダイジェスト（2026-12-15）

- **選定本数**: 15本（候補総数: 高IF査読誌 60件 [RSS 31 / OpenAlex 29] / HF Daily Papers 50件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🔬 ロボティクス・科学AI・実世界応用 | [**数学は解決されたのか？AIがわずか4年間で一つの分野を席巻した方法**](https://www.nature.com/articles/d41586-026-04090-z)<br>*Is mathematics solved? How AI took over a field in four years* | AIが数学という学問分野において急速に成果を上げ、数年で主流となった経緯と、それが他の学問分野に与える影響について解説している。AIを活用した数学的発見の自動化や定理証明の進展を示し、今後の科学研究のパラダイムシフトを論じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | [本文](https://www.nature.com/articles/d41586-026-04090-z) |
| 2 | 🔬 ロボティクス・科学AI・実世界応用 | [**効率的なサンプリングベースの運動力学計画：ロボティクスにおける新たな機会**](https://www.science.org/doi/abs/10.1126/scirobotics.ael2794?af=R)<br>*Efficient sampling-based kinodynamic planning: Emerging opportunities for robotics* | ロボットの移動やマニピュレーションにおける運動力学計画の効率的なサンプリング手法について展望している。複雑な環境制約の下でのリアルタイムな経路生成の課題を解決し、今後のロボティクスへの応用可能性を広げる新手法やトレンドを提示している。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.ael2794?af=R) |
| 3 | 🔬 ロボティクス・科学AI・実世界応用 | [**単一指標を超えて：ウェアラブルロボティクスにおける多次元モビリティに向けて**](https://www.science.org/doi/abs/10.1126/scirobotics.aeh6743?af=R)<br>*Beyond single metrics: Toward multidimensional mobility in wearable robotics* | ウェアラブルロボットの性能評価において、従来の単一の指標から脱却し、多次元的なモビリティ評価へと移行する重要性を論じている。人間とロボットの協調における複雑な動的特性を捉える新しい評価枠組みを提案し、装着者の自然な運動支援を実現する。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.aeh6743?af=R) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**機械学習による原子間ポテンシャル基盤モデルにおける6つのオープンな課題**](https://www.nature.com/articles/s42256-026-01324-7)<br>*Six open questions in machine-learned interatomic potential foundation models* | 原子間ポテンシャルの機械学習における基盤モデルの台頭をレビューし、分野の定義を提案している。将来の発展と応用を形作る上での主要な課題を6つのオープンクエスチョンとして整理し、今後の方向性を示した。 | IF相当 18.8 (Nature Machine Intelligence) / 統合スコア 53.8 | 2026-12-09 / Nature Machine Intelligence | [本文](https://www.nature.com/articles/s42256-026-01324-7) |
| 2 | [**Robota-RSI：ロボット利用エージェントのための統合されたハーネス事前学習・統合・事後学習に向けて**](https://arxiv.org/pdf/2612.13193)<br>*Robota-RSI: Toward Unified Harness Pre-Training, Consolidation, and Post-Training for Robot-Use Agents* | ロボット用エージェントのハーネスの再帰的自己改善を自動化する「Robota-RSI」を提案している。実行フィードバックに基づいて指示やツールを改善・統合することで、様々なベンチマークやロボットにおいて高いタスク成功率と効率性を実現した。 | HF Upvotes 15 / GitHub ★63 / 機関: NVIDIA / 統合スコア 27.3 | 2026-12-08 | [本文PDF](https://arxiv.org/pdf/2612.13193)<br>[詳細](https://arxiv.org/abs/2612.13193) |
| 3 | [**CoWISE：世界の情報を表現し利用するためのLLMエージェントと世界モデルの共同学習**](https://arxiv.org/pdf/2612.18226)<br>*CoWISE: Jointly Training LLM Agents and World Models to Express and Use World Information* | タスクの実行結果が世界モデルの予測に反映されるよう、共有バックボーンを持つ世界モデルとエージェントを同時に学習させる「CoWISE」を提案している。これにより、7Bや9Bといった比較的小規模なモデルでも、エージェントの意思決定とロバスト性が向上する。 | HF Upvotes 19 / GitHub ★6 / 統合スコア 21.0 | 2026-12-11 | [本文PDF](https://arxiv.org/pdf/2612.18226)<br>[詳細](https://arxiv.org/abs/2612.18226) |

### 🤖 AIエージェント・コーディング・ツール活用（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**私のロボットからあなたのロボットへ：ローカルな経験を転送可能なロボットスキルに変換する**](https://arxiv.org/pdf/2612.17072)<br>*From My Robot to Yours: Turning Local Experience into Transferable Robot Skills* | プラットフォーム非依存のタスクスキルと環境インターフェースを分離することで、新しいデータや再学習なしに、コーディングエージェントが異なるロボットやシーン間で経験を転送できるようにする手法「OpenSauce」を提案している。 | HF Upvotes 65 / 統合スコア 27.2 | 2026-12-11 | [本文PDF](https://arxiv.org/pdf/2612.17072)<br>[詳細](https://arxiv.org/abs/2612.17072) |

### 🎨 マルチモーダル・画像・動画・音声（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**エピポーラ幾何学が動画生成モデルを向上させる**](https://openreview.net/forum?id=xKvQakeoBP)<br>*Epipolar Geometry Improves Video Generation Models* | 動画生成モデルにおける幾何学的な不整合や視覚的アーティファクトを解決するため、エピポーラ幾何学的制約を導入した。選好ベースの最適化を用いて幾何学的一貫性を強制することで、追加の微分可能性を必要とせずによりリアルな3Dシーンの動画生成を実現した。 | IF相当 18.2 (Transactions on machine learning research) / 機関: University of Oxford / 被引用 34 / 統合スコア 52.3 | 2026-12-01 / Transactions on machine learning research | [本文](https://openreview.net/forum?id=xKvQakeoBP)<br>[詳細](https://doi.org/10.48550/arxiv.2510.21615) |
| 2 | [**汎用ロボットデータプラットフォームとしての行動条件付きビデオ世界モデル**](https://arxiv.org/pdf/2612.18985)<br>*Action-Conditioned Video World Model as a Generalist Robotic Data Platform* | 行動条件付きビデオ世界モデルをロボット用データプラットフォームとして適応させ、検証済みのクリップや指示された行動を生成する手法を提案している。これにより動画の品質や行動追従性が向上し、事前学習やタスクの微調整が効率化される。 | HF Upvotes 36 / GitHub ★10 / 統合スコア 29.4 | 2026-12-11 | [本文PDF](https://arxiv.org/pdf/2612.18985)<br>[詳細](https://arxiv.org/abs/2612.18985) |

### ⚡ 推論最適化・ハードウェア・効率計算（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**コンパクトな粒子加速器のユーザー適応型最適化**](https://www.nature.com/articles/s42256-026-01341-6)<br>*User-aligned optimization of a compact particle accelerator* | ユーザーのフィードバックから直接目標を学習することで、粒子加速器を最適化する新しいベイズ手法を提案している。報酬ハッキングを削減し、不確実性を考慮したポリシーにより、従来の手作業による目的関数を超える安全でユーザーの意図に沿った自動化を実現した。 | IF相当 18.8 (Nature Machine Intelligence) / 統合スコア 53.8 | 2026-12-14 / Nature Machine Intelligence | [本文](https://www.nature.com/articles/s42256-026-01341-6) |
| 2 | [**Qwen-Image-2.1：汎用的で高速かつ強力なオープン画像生成基盤モデル**](https://arxiv.org/pdf/2612.18943)<br>*Qwen-Image-2.1: A General, Fast, and Strong Open Image Generation Foundation Model* | テキストからの画像生成や画像編集を単一のフレームワークに統合したオープンな基盤モデル「Qwen-Image-2.1」を提案している。RGBとRGBAのVAEの整列や、デカップルド後学習などの新手法により、高品質な生成と高速な推論を両立させた。 | HF Upvotes 16 / GitHub ★2353 / 機関: Qwen / 統合スコア 33.4 | 2026-12-11 | [本文PDF](https://arxiv.org/pdf/2612.18943)<br>[詳細](https://arxiv.org/abs/2612.18943) |
| 3 | [**StreamJIT：タイムリーで能動的な動画インタラクションのための二重化推論**](https://arxiv.org/pdf/2612.15490)<br>*StreamJIT: Duplex inference for Timely Proactive Video Interaction* | プロアクティブなストリーミング動画監視における低遅延化を実現するため、回答の準備と通知の配信を分離した二重化アーキテクチャ「StreamJIT」を提案している。これにより、ベースラインモデルと比較してリクエストの処理成功率が向上する。 | HF Upvotes 22 / GitHub ★6 / 統合スコア 21.9 | 2026-12-09 | [本文PDF](https://arxiv.org/pdf/2612.15490)<br>[詳細](https://arxiv.org/abs/2612.15490) |

### 🔬 ロボティクス・科学AI・実世界応用（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**数学は解決されたのか？AIがわずか4年間で一つの分野を席巻した方法**](https://www.nature.com/articles/d41586-026-04090-z)<br>*Is mathematics solved? How AI took over a field in four years* | AIが数学という学問分野において急速に成果を上げ、数年で主流となった経緯と、それが他の学問分野に与える影響について解説している。AIを活用した数学的発見の自動化や定理証明の進展を示し、今後の科学研究のパラダイムシフトを論じている。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-14 / Nature | [本文](https://www.nature.com/articles/d41586-026-04090-z) |
| 2 | [**効率的なサンプリングベースの運動力学計画：ロボティクスにおける新たな機会**](https://www.science.org/doi/abs/10.1126/scirobotics.ael2794?af=R)<br>*Efficient sampling-based kinodynamic planning: Emerging opportunities for robotics* | ロボットの移動やマニピュレーションにおける運動力学計画の効率的なサンプリング手法について展望している。複雑な環境制約の下でのリアルタイムな経路生成の課題を解決し、今後のロボティクスへの応用可能性を広げる新手法やトレンドを提示している。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | 2026-12-09 / Science Robotics | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.ael2794?af=R) |
| 3 | [**単一指標を超えて：ウェアラブルロボティクスにおける多次元モビリティに向けて**](https://www.science.org/doi/abs/10.1126/scirobotics.aeh6743?af=R)<br>*Beyond single metrics: Toward multidimensional mobility in wearable robotics* | ウェアラブルロボットの性能評価において、従来の単一の指標から脱却し、多次元的なモビリティ評価へと移行する重要性を論じている。人間とロボットの協調における複雑な動的特性を捉える新しい評価枠組みを提案し、装着者の自然な運動支援を実現する。 | IF相当 26.1 (Science Robotics) / 統合スコア 57.0 | 2026-12-02 / Science Robotics | [本文](https://www.science.org/doi/abs/10.1126/scirobotics.aeh6743?af=R) |
| 4 | [**LingSante-3.1-flash：医療インテリジェンスのフロンティアを押し広げる**](https://arxiv.org/pdf/2612.16318)<br>*LingSante-3.1-flash: Pushing the Frontier of Medical Intelligence* | 医療推論と専門的判断を強化するために開発された、オープンウェイトのMixture-of-Expertsモデル「LingSante-3.1-flash」を提案している。事前学習から臨床推論、エージェントのツール使用に至る多段階のパイプラインを通じて、根拠に基づいた高度な医療判断を実現した。 | HF Upvotes 126 / 統合スコア 30.0 | 2026-12-10 | [本文PDF](https://arxiv.org/pdf/2612.16318)<br>[詳細](https://arxiv.org/abs/2612.16318) |
| 5 | [**Lento 1.0：最小限の完全なインターフェースによるリアルタイム汎用ロボット利用エージェントの解放**](https://arxiv.org/pdf/2612.18627)<br>*Lento 1.0: Unlocking Real-time Generalist Robot-Use Agents via Minimal-Complete Interfaces* | VLMを用いたロボット制御において、表現力と学習のトレードオフを分析し、最小限の完全なエージェント・ロボット間インターフェース（Min ARI）を特定した。これに基づき構築されたオープンウェイトモデル「Lento 1.0」により、未見のベンチマークや実ロボットでのゼロショットかつリアルタイムなマニピュレーションを実現した。 | HF Upvotes 51 / 統合スコア 25.7 | 2026-12-11 | [本文PDF](https://arxiv.org/pdf/2612.18627)<br>[詳細](https://arxiv.org/abs/2612.18627) |

### 🛡️ 安全性・アライメント・評価・社会影響（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**複雑な検索タスクにおける情報検索モデルのベンチマーク**](https://dl.acm.org/doi/pdf/10.1145/3872961?download=true)<br>*Benchmarking Information Retrieval Models on Complex Retrieval Tasks* | 複数の条件や自然言語の制約を含む複雑な検索タスクに対応できる、新しい情報検索モデルの評価ベンチマークを提案している。現実的かつ多様なクエリを用いて検索モデルの真の能力を評価し、高度な検索システムの構築に向けたリソースを提供する。 | IF相当 17.1 (ACM Transactions on Information Systems) / 被引用 17 / 統合スコア 45.6 | 2026-12-07 / ACM Transactions on Information Systems | [本文PDF](https://dl.acm.org/doi/pdf/10.1145/3872961?download=true)<br>[詳細](https://doi.org/10.1145/3872961) |
