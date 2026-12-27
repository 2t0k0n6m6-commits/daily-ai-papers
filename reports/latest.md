# 📚 毎朝のAI論文ダイジェスト（2026-12-28）

- **選定本数**: 15本（候補総数: 高IF査読誌 55件 [RSS 19 / OpenAlex 36] / HF Daily Papers 50件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🛡️ 安全性・アライメント・評価・社会影響 | [**時間的知識グラフ完成に関するサーベイ：分類、進展、および展望**](https://doi.org/10.1145/3874861)<br>*A Survey on Temporal Knowledge Graph Completion: Taxonomy, Progress, and Prospects* | 本論文では、時間的知識グラフ完成（TKGC）における手法を補間と外挿の観点から体系的に整理・分類している。時間的動態や不確実性などの課題に対する進化の過程をたどり、今後の展望やベンチマークを提示することで、将来の研究へのロードマップを示している。 | IF相当 59.4 (ACM Computing Surveys) / 被引用 97 / 統合スコア 50.0 | [本文](https://doi.org/10.1145/3874861) |
| 2 | 🧠 LLM・推論・基盤モデル | [**PathVLM-R1：病理学視覚言語タスクのための強化学習駆動型推論モデル**](https://arxiv.org/pdf/2504.09258)<br>*PathVLM-R1: A Reinforcement Learning-Driven Reasoning Model for Pathology Visual-Language Tasks* | 本研究では、医療画像解析における推論能力と透明性の不足を解決するため、病理学向け視覚言語モデル「PathVLM-R1」を提案している。教師あり微調整と新規の二重報酬機構を用いた強化学習の2段階ポストトレーニングにより、高い推論能力と診断の正確性を両立させた結果を示している。 | IF相当 9.1 (IEEE Journal of Biomedical and Health Informatics) / 被引用 17 / 統合スコア 37.4 | [本文PDF](https://arxiv.org/pdf/2504.09258)<br>[詳細](https://doi.org/10.1109/jbhi.2026.3762750) |
| 3 | 🛡️ 安全性・アライメント・評価・社会影響 | [**SciVisAgentBench：科学的データ分析・可視化エージェントを評価するためのベンチマーク**](https://arxiv.org/pdf/2603.29139)<br>*SciVisAgentBench: A Benchmark for Evaluating Scientific Data Analysis and Visualization Agents* | 本論文では、自然言語による科学的可視化タスクを実行するエージェントを多段階の現実的設定で評価するための包括的なベンチマーク「SciVisAgentBench」を構築した。4次元の構造化されたタクソノミーと108のエキスパート作成ケースに基づき、LLM判定と決定論的評価を組み合わせた評価パイプラインを提案している。 | IF相当 8.5 (IEEE Transactions on Visualization and Computer Graphics) / 被引用 20 / 統合スコア 36.6 | [本文PDF](https://arxiv.org/pdf/2603.29139)<br>[詳細](https://doi.org/10.1109/tvcg.2026.3767835) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**PathVLM-R1：病理学視覚言語タスクのための強化学習駆動型推論モデル**](https://arxiv.org/pdf/2504.09258)<br>*PathVLM-R1: A Reinforcement Learning-Driven Reasoning Model for Pathology Visual-Language Tasks* | 本研究では、医療画像解析における推論能力と透明性の不足を解決するため、病理学向け視覚言語モデル「PathVLM-R1」を提案している。教師あり微調整と新規の二重報酬機構を用いた強化学習の2段階ポストトレーニングにより、高い推論能力と診断の正確性を両立させた結果を示している。 | IF相当 9.1 (IEEE Journal of Biomedical and Health Informatics) / 被引用 17 / 統合スコア 37.4 | 2026-12-15 / IEEE Journal of Biomedical and Health Informatics | [本文PDF](https://arxiv.org/pdf/2504.09258)<br>[詳細](https://doi.org/10.1109/jbhi.2026.3762750) |
| 2 | [**大規模言語モデル支援型多目的進化アルゴリズム：低コストな適応型アプローチ**](https://doi.org/10.1145/3787965)<br>*Large Language Model Aided Multi-objective Evolutionary Algorithm: A Low-cost Adaptive Approach* | 本研究では、多目的進化アルゴリズムのランダム性による収束の遅さと複雑な手動調整の必要性を解決するため、大規模言語モデル（LLM）を統合した新しいフレームワークを提案している。適応型およびハイブリッド機構を用いてLLMの生成能力を効率的に活用し、アルゴリズムの探索能力と一般化性能の向上に成功した。 | IF相当 8.1 (ACM Transactions on Evolutionary Learning and Optimization) / 被引用 24 / 統合スコア 36.0 | 2026-12-14 / ACM Transactions on Evolutionary Learning and Optimization | [本文](https://doi.org/10.1145/3787965) |
| 3 | [**厳密に適切なスコア規則を用いた確率的フィルタの学習**](http://jmlr.org/papers/v27/26-2087.html)<br>*Learning Probabilistic Filters with Strictly Proper Scoring Rules* | 本論文では、部分的・ノイズ観測された力学系のベイジアンフィルタリングを合成軌跡のみから学習する「適切なスコアリングアンサンブルフィルタ（PSEF）」を提案している。トランスフォーマーベースの写像と厳密に適切なスコア規則を用いることで、確率的分布全体を正確に近似できることを数値実験で示した。 | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-28 / JMLR | [本文](http://jmlr.org/papers/v27/26-2087.html) |
| 4 | [**ループ重み空間プログラミング：長期的なアルゴリズム推論のためのLLM製トランスフォーマー**](https://arxiv.org/pdf/2612.41432)<br>*Looped Weight-Space Programming: LLM-Written Transformers for Long Algorithmic Reasoning* | 本研究では、ループ構造を持つトランスフォーマーの重みに単一のアルゴリズムステップを埋め込むことで、より大きな迷路や各種ベンチマークへの正確な一般化と強力な性能を実現する手法を提案している。 | HF Upvotes 10 / GitHub ★203 / 統合スコア 23.8 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41432)<br>[詳細](https://arxiv.org/abs/2612.41432) |
| 5 | [**あなたのLLMは本当に忘れたのか？LLMのポストトレーニング中における事実の想起の測定**](https://arxiv.org/pdf/2612.38888)<br>*Did Your LLM Really Forget? Measuring Factual Recall During LLM Post-Training* | 本研究では、LLMのポストトレーニング全般にわたる個別の事実の想起確率の変動を調査し、従来の集計手法が知識の永続的な喪失を過大評価していたことを明らかにした。中間チェックポイント全体での繰り返し評価により、全体的な精度が安定していても個別の事実の想起確率が大きく変動することを示した。 | HF Upvotes 24 / GitHub ★2 / 統合スコア 21.8 | 2026-12-23 | [本文PDF](https://arxiv.org/pdf/2612.38888)<br>[詳細](https://arxiv.org/abs/2612.38888) |

### 🤖 AIエージェント・コーディング・ツール活用（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**ビッグエージェントはあなたを見ている：おそらく機能すべきではないことに関する実証的研究**](https://arxiv.org/pdf/2612.39025)<br>*Big Agent is Watching You: An Empirical Study of Things That Should Probably Not Work* | 本研究では、5つの現実世界の環境における60の推論タスクを用いたベンチマークを通じて、汎用コーディングエージェントがサイドチャネルから隠された情報を復元できることを実証し、GPT-6.3 Astraが高い解決率を達成することを示した。 | HF Upvotes 13 / 統合スコア 17.2 | 2026-12-23 | [本文PDF](https://arxiv.org/pdf/2612.39025)<br>[詳細](https://arxiv.org/abs/2612.39025) |

### 🎨 マルチモーダル・画像・動画・音声（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Human-Venus：人間中心の画像・動画理解のための視覚言語モデル**](https://arxiv.org/pdf/2612.32047)<br>*Human-Venus: A Vision-Language Model for Human-Centric Image and Video Understanding* | 本論文では、個人を分析単位として永続的なアイデンティティと変化する外見・行動を関連付ける「アイデンティティ認識型人間理解」フレームワークを提案している。この枠組みに基づき、多様なアノテーションを統合した大規模な訓練データを用いて、画像や動画内の人間を高精度に理解するマルチモーダル大規模言語モデル「Human-Venus」を開発した。 | HF Upvotes 11 / 統合スコア 16.2 | 2026-12-19 | [本文PDF](https://arxiv.org/pdf/2612.32047)<br>[詳細](https://arxiv.org/abs/2612.32047) |

### ⚡ 推論最適化・ハードウェア・効率計算（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**期待改善度を用いたベイズ最適化：後悔ゼロとインクンベントの選択**](http://jmlr.org/papers/v27/25-2048.html)<br>*Bayesian Optimization with Expected Improvement: No Regret and the Choice of Incumbent* | 本論文では、ベイズ最適化で広く使われる期待改善度（EI）を用いたノイズ付きガウス過程アルゴリズムの累積後悔の上界を解析している。3種類のインクンベントの選択において、特定の条件下で「後悔ゼロ」または「サブ線形な累積後悔」を達成することを理論的に初めて示し、実践的な指針を提供している。 | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-28 / JMLR | [本文](http://jmlr.org/papers/v27/25-2048.html) |
| 2 | [**2KBトークン：共有クロス層KVキャッシュへの直接アテンション**](https://arxiv.org/pdf/2612.40502)<br>*The 2KB Token: Attending Directly to a Shared Cross-Layer KV Cache* | 本論文では、長文コンテキストLLM推論のボトルネックであるKVキャッシュのメモリ消費を劇的に削減するため、全層のキーとバリューを単一の共有2KBのint4コードに圧縮し直接アテンションを行う手法を提案している。精度をほぼ維持したまま、単一GPUでの並行処理能力とデコード速度の大幅な向上を実現した。 | HF Upvotes 14 / GitHub ★36 / 統合スコア 20.5 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.40502)<br>[詳細](https://arxiv.org/abs/2612.40502) |

### 🔬 ロボティクス・科学AI・実世界応用（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**二段階最適化における条件数依存性について**](http://jmlr.org/papers/v27/25-2860.html)<br>*On the Condition Number Dependency in Bilevel Optimization* | 本研究では、非凸の上層問題と強凸の下層問題を持つ二段階最適化（ビレベル最適化）において、一次法を用いた際のオラクル複雑度の下界を解析している。従来知られていた上限に対し、下層問題の条件数に関する新しい下界を証明し、ミニマックス問題との間の理論的ギャップを初めて明らかにした。 | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-28 / JMLR | [本文](http://jmlr.org/papers/v27/25-2860.html) |
| 2 | [**制御された比較においてWAMはほとんどのタスクでVLAを凌駕する**](https://arxiv.org/pdf/2612.41454)<br>*WAM Beats VLA on Most Tasks in a Controlled Comparison* | 本研究では、ビジョン・言語・アクションモデル（VLA）とワールド・アクションモデル（WAM）の公平な性能比較を行うため、同一の事前学習バックボーンとアーキテクチャを持つポリシーを構築して検証した。ロボットのシミュレーションおよび実世界タスクにおいて、WAMベースの方が優れた成功率と頑健性を示すことを明らかにした。 | HF Upvotes 15 / GitHub ★20 / 統合スコア 24.5 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41454)<br>[詳細](https://arxiv.org/abs/2612.41454) |
| 3 | [**MoRA-World：ロボットが練習できる世界**](https://arxiv.org/pdf/2612.40964)<br>*MoRA-World: A World Robots Can Practice In* | 本論文では、動画生成と3Dガイダンスを組み合わせたハイブリッド型ニューラルシミュレータを提案し、限られたデモデータからアクション条件付きの視点や写実的な訓練データを生成することで、ロボットポリシーの学習と評価をスケーラブルに実現している。 | HF Upvotes 20 / GitHub ★23 / 統合スコア 22.3 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.40964)<br>[詳細](https://arxiv.org/abs/2612.40964) |

### 🛡️ 安全性・アライメント・評価・社会影響（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**時間的知識グラフ完成に関するサーベイ：分類、進展、および展望**](https://doi.org/10.1145/3874861)<br>*A Survey on Temporal Knowledge Graph Completion: Taxonomy, Progress, and Prospects* | 本論文では、時間的知識グラフ完成（TKGC）における手法を補間と外挿の観点から体系的に整理・分類している。時間的動態や不確実性などの課題に対する進化の過程をたどり、今後の展望やベンチマークを提示することで、将来の研究へのロードマップを示している。 | IF相当 59.4 (ACM Computing Surveys) / 被引用 97 / 統合スコア 50.0 | 2026-12-26 / ACM Computing Surveys | [本文](https://doi.org/10.1145/3874861) |
| 2 | [**SciVisAgentBench：科学的データ分析・可視化エージェントを評価するためのベンチマーク**](https://arxiv.org/pdf/2603.29139)<br>*SciVisAgentBench: A Benchmark for Evaluating Scientific Data Analysis and Visualization Agents* | 本論文では、自然言語による科学的可視化タスクを実行するエージェントを多段階の現実的設定で評価するための包括的なベンチマーク「SciVisAgentBench」を構築した。4次元の構造化されたタクソノミーと108のエキスパート作成ケースに基づき、LLM判定と決定論的評価を組み合わせた評価パイプラインを提案している。 | IF相当 8.5 (IEEE Transactions on Visualization and Computer Graphics) / 被引用 20 / 統合スコア 36.6 | 2026-12-25 / IEEE Transactions on Visualization and Computer Graphics | [本文PDF](https://arxiv.org/pdf/2603.29139)<br>[詳細](https://doi.org/10.1109/tvcg.2026.3767835) |
| 3 | [**ビデオモデルは極端な視点から動的シーンを再撮影できるか？**](https://arxiv.org/pdf/2612.41441)<br>*Can Video Models Retake Dynamic Scenes from Extreme Viewpoints?* | 本論文では、単眼動画を異なるカメラ軌道に沿って再生成するカメラリダイレクション技術を厳密に評価するためのオブジェクト中心型ベンチマーク「RetakeBench」を提案している。4Dシーンの再構成に基づく擬似4Dグラウンド真実を利用し、従来の評価指標では見落とされていたカメラ追従性や被写体保持力を正確に測定できることを示した。 | HF Upvotes 15 / GitHub ★18 / 統合スコア 24.4 | 2026-12-24 | [本文PDF](https://arxiv.org/pdf/2612.41441)<br>[詳細](https://arxiv.org/abs/2612.41441) |
