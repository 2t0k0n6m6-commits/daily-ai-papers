# 📚 毎朝のAI論文ダイジェスト（2027-01-02）

- **選定本数**: 15本（候補総数: 高IF査読誌 74件 [RSS 38 / OpenAlex 36] / HF Daily Papers 112件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🎨 マルチモーダル・画像・動画・音声 | [**nnDetection：ボメトリック3Dオブジェクト検出のための自己設定型手法**](https://www.nature.com/articles/s41592-026-03370-w)<br>*nnDetection: a self-configuring method for volumetric 3D object detection* | ボリュームイメージングにおける3Dオブジェクト検出の課題を解決するため、自動的に設定を行う汎用的なディープラーニングフレームワークを提案した。この手法は手動のハイパーパラメータ調整を不要にし、多様な医療・生物学的画像データセットにおいて優れた検出性能を達成した。 | IF相当 36.1 (Nature Methods) / 統合スコア 57.0 | [本文](https://www.nature.com/articles/s41592-026-03370-w) |
| 2 | 🎨 マルチモーダル・画像・動画・音声 | [**ノイズ除去拡散モデルによるキロメートルスケールのグローバル大気状態サンプリング**](https://www.nature.com/articles/s42256-026-01343-4)<br>*Sampling global atmospheric states at the kilometre scale with denoising diffusion* | 不完全で異質な気候データから高解像度の気候特性を捉える難しさを解決するため、生成AIを用いたグローバルスケールのシミュレーション手法を提案した。従来のシミュレーション手法を補完し、不完全なデータからでも高解像度な大気状態を正確に生成できることを示した。 | IF相当 18.8 (Nature Machine Intelligence) / 統合スコア 53.8 | [本文](https://www.nature.com/articles/s42256-026-01343-4) |
| 3 | 🔬 ロボティクス・科学AI・実世界応用 | [**浸潤性肺腺がんの5年再発生測のためのマルチスケール細胞生態学プロファイリングに向けた空間認識型ディープラーニングフレームワーク**](https://www.nature.com/articles/s41746-026-03264-3_reference.pdf)<br>*A spatially aware deep learning framework for multiscale cellular ecology profiling to predict 5-year recurrence in invasive lung adenocarcinoma* | 従来のステージング手法では捉えきれなかった腫瘍微小環境の複雑性を解決するため、細胞の局所的な空間的近傍関係と組織アーキテクチャを統合して再発を予測するAIフレームワーク「PathRosetta」を開発した。430名の患者データを用いた検証で従来の臨床指標や競合モデルを大きく上回る予測精度を示し、特に初期ステージの患者から高リスク群を正確に識別することに成功した。 | IF相当 31.0 (npj Digital Medicine) / 被引用 12 / 統合スコア 50.0 | [本文PDF](https://www.nature.com/articles/s41746-026-03264-3_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41746-026-03264-3) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**ループ処理は本当に推論LLMの思考連鎖（Chain-of-Thought）の長さを短縮するのか？**](https://arxiv.org/pdf/2612.45939)<br>*Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?* | ループ型トランスフォーマーにおけるパラメータ再利用がモデルの精度向上や思考連鎖の短縮に果たす役割の検証を目的として調査を行い、報告されている性能向上はループそのものではなく計算のスケーリングに起因し、ループは単にメモリ効率の良いメカニズムとして機能していることを明らかにした。 | HF Upvotes 20 / GitHub ★7 / 統合スコア 21.5 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.45939)<br>[詳細](https://arxiv.org/abs/2612.45939) |

### 🤖 AIエージェント・コーディング・ツール活用（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Rongzaiエージェント：中性子回折データのリートベルト解析のための大規模言語モデルベースの自律アシスタント**](https://pubs.rsc.org/dd/article-pdf/doi/10.1039/D6DD00489J/15222156/d6dd00489j.pdf)<br>*Rongzai agent: a large language model-based autonomous assistant for Rietveld refinement of neutron diffraction data* | 中性子回折データ（NPD）のリートベルト解析を自動化する課題に対し、LLMと専門家の解析知識を統合した初の自律型インテリジェントエージェント「Rongzai」を開発した。解析品質において2人の人間の専門家に匹敵するかそれを上回る性能を実証した。 | IF相当 11.8 (Digital Discovery) / 被引用 13 / 統合スコア 40.7 | 2027-01-01 / Digital Discovery | [本文PDF](https://pubs.rsc.org/dd/article-pdf/doi/10.1039/D6DD00489J/15222156/d6dd00489j.pdf)<br>[詳細](https://doi.org/10.1039/d6dd00489j) |
| 2 | [**HyperCLOVA X OMNI：実世界サービスに向けた有用で信頼性の高いエージェントのオーケストレーション**](https://arxiv.org/pdf/2612.43893)<br>*HyperCLOVA X OMNI: Orchestrating Helpful and Reliable Agents for Real-World Services* | テキスト、画像、動画、音声をコスト効率良く処理し、ツール呼び出しを伴う実世界タスクを遂行するマルチモーダルエージェントの構築を目的として「HyperCLOVA X OMNI」を開発した。韓国のウェブエージェントおよびツール使用ベンチマークで高い性能を発揮し、システムレベルの制御によってポリシー順守を改善した。 | HF Upvotes 40 / 統合スコア 24.1 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.43893)<br>[詳細](https://arxiv.org/abs/2612.43893) |
| 3 | [**webProgramBench：コーディングエージェントはブラックボックス対話を通じてゼロからライブアプリケーションを再構築できるか？**](https://arxiv.org/pdf/2612.44359)<br>*webProgramBench: Can Coding Agents Reconstruct Live Applications from Scratch via Black-Box Interaction?* | 大規模言語モデルのソフトウェア開発における複雑なアプリケーション再構築能力を評価するため、実行ベースの新しいブラックボックス対話型ベンチマークを提案した。検証の結果、現在の最先端モデルであっても完全なライブアプリケーションのゼロからの再構築にはまだ到達していないことを明らかにした。 | HF Upvotes 22 / GitHub ★20 / 統合スコア 22.8 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.44359)<br>[詳細](https://arxiv.org/abs/2612.44359) |

### 🎨 マルチモーダル・画像・動画・音声（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**nnDetection：ボメトリック3Dオブジェクト検出のための自己設定型手法**](https://www.nature.com/articles/s41592-026-03370-w)<br>*nnDetection: a self-configuring method for volumetric 3D object detection* | ボリュームイメージングにおける3Dオブジェクト検出の課題を解決するため、自動的に設定を行う汎用的なディープラーニングフレームワークを提案した。この手法は手動のハイパーパラメータ調整を不要にし、多様な医療・生物学的画像データセットにおいて優れた検出性能を達成した。 | IF相当 36.1 (Nature Methods) / 統合スコア 57.0 | 2026-12-28 / Nature Methods | [本文](https://www.nature.com/articles/s41592-026-03370-w) |
| 2 | [**ノイズ除去拡散モデルによるキロメートルスケールのグローバル大気状態サンプリング**](https://www.nature.com/articles/s42256-026-01343-4)<br>*Sampling global atmospheric states at the kilometre scale with denoising diffusion* | 不完全で異質な気候データから高解像度の気候特性を捉える難しさを解決するため、生成AIを用いたグローバルスケールのシミュレーション手法を提案した。従来のシミュレーション手法を補完し、不完全なデータからでも高解像度な大気状態を正確に生成できることを示した。 | IF相当 18.8 (Nature Machine Intelligence) / 統合スコア 53.8 | 2026-12-29 / Nature Machine Intelligence | [本文](https://www.nature.com/articles/s42256-026-01343-4) |
| 3 | [**専門家評価を用いた手術用動画生成における生成AIの尤度ギャップの定量化**](https://www.nature.com/articles/s41746-026-03276-z_reference.pdf)<br>*Quantifying the plausibility gap in generative AI for surgical video generation with expert assessment* | 手術用動画生成AIにおける臨床応用の課題である物理的・論理的妥当性の欠如を解決するため、専門家による評価ベンチマークと「Surgical Plausibility Pyramid」フレームワークを提案した。Veo-3やWan2.2モデルの評価により、視覚的品質が高い一方で外科的論理エラーが多数存在することを明らかにし、今後の手術用ワールドモデル開発への道筋を示した。 | IF相当 31.0 (npj Digital Medicine) / 被引用 18 / 統合スコア 50.0 | 2026-12-30 / npj Digital Medicine | [本文PDF](https://www.nature.com/articles/s41746-026-03276-z_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41746-026-03276-z) |
| 4 | [**MultiSHAP：マルチモーダルAIモデルにおけるクロスモーダル相互作用を説明するためのShapleyベースのフレームワーク**](https://www.nature.com/articles/s44387-026-00164-5_reference.pdf)<br>*MultiSHAP: a Shapley-based framework for explaining cross-modal interactions in multimodal AI models* | マルチモーダルAIの内部構造にアクセスせずに視覚・言語要素間の細粒度な相互作用を定量化する難しさを解決するため、Shapley相互作用インデックスを活用したアーキテクチャ非依存の解釈フレームワーク「MultiSHAP」を提案した。モデルのパラメータや勾配を必要とせず、視覚パッチとテキストトークンのペアワイズ相互作用に基づくインスタンスレベルの説明を可能にした。 | IF相当 22.7 (npj Artificial Intelligence) / 被引用 15 / 統合スコア 49.3 | 2026-12-30 / npj Artificial Intelligence | [本文PDF](https://www.nature.com/articles/s44387-026-00164-5_reference.pdf)<br>[詳細](https://doi.org/10.1038/s44387-026-00164-5) |
| 5 | [**DesignX：推薦ベースのビジュアルデザインのためのコーディングと生成**](https://arxiv.org/pdf/2612.43775)<br>*DesignX: Coding and Generation for Recommendation-Based Visual Design* | プロフェッショナルなデザイン制作の効率化と編集可能性の課題を解決するため、ビジョン言語モデル、RGBA拡散トランスフォーマー、テキスト属性予測器を組み合わせて、ラスター画像を編集可能なラスター、ベクター、テキスト要素に分解する推薦ベースのビジュアルデザインエージェントを開発した。高品質なデザイン制作と柔軟な編集を両立させることに成功した。 | HF Upvotes 33 / GitHub ★48 / 統合スコア 26.0 | 2026-12-27 | [本文PDF](https://arxiv.org/pdf/2612.43775)<br>[詳細](https://arxiv.org/abs/2612.43775) |

### ⚡ 推論最適化・ハードウェア・効率計算（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**Dory2.0 4B：自己学習を行うループ型言語モデル**](https://arxiv.org/pdf/2612.47240)<br>*Dory2.0 4B: A Looped Language Model That Teaches Itself* | モデルサイズを小さく抑えつつ大規模モデルと同等の推論性能を実現する課題を解決するため、共有されるリカレントブロックをトークンごとに最大4回再利用する40億パラメータのループ型言語モデル「Dory2.0」を開発した。深度蒸留と推論の最適化により、はるかに大きなモデルに匹敵する精度を達成した。 | HF Upvotes 13 / 機関: NVIDIA / 統合スコア 23.2 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.47240)<br>[詳細](https://arxiv.org/abs/2612.47240) |

### 🔬 ロボティクス・科学AI・実世界応用（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**浸潤性肺腺がんの5年再発生測のためのマルチスケール細胞生態学プロファイリングに向けた空間認識型ディープラーニングフレームワーク**](https://www.nature.com/articles/s41746-026-03264-3_reference.pdf)<br>*A spatially aware deep learning framework for multiscale cellular ecology profiling to predict 5-year recurrence in invasive lung adenocarcinoma* | 従来のステージング手法では捉えきれなかった腫瘍微小環境の複雑性を解決するため、細胞の局所的な空間的近傍関係と組織アーキテクチャを統合して再発を予測するAIフレームワーク「PathRosetta」を開発した。430名の患者データを用いた検証で従来の臨床指標や競合モデルを大きく上回る予測精度を示し、特に初期ステージの患者から高リスク群を正確に識別することに成功した。 | IF相当 31.0 (npj Digital Medicine) / 被引用 12 / 統合スコア 50.0 | 2026-12-30 / npj Digital Medicine | [本文PDF](https://www.nature.com/articles/s41746-026-03264-3_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41746-026-03264-3) |
| 2 | [**DreamOne：ビデオのみの「夢想」により自己改善する統合ワールド・アクションモデル**](https://arxiv.org/pdf/2612.51192)<br>*DreamOne: Video-Only Dreaming Enables Self-Improving Unified World-Action Models* | ロボットが未見のタスクに対するアクション一般化能力を向上させる際のデータ不足の課題を解決するため、ワールド・アクションモデルによる動画生成と理解を用いて成功する未来の動画を想像・選択して微調整を行うテスト時自己改善フレームワークを提案した。追加のアクションデモなしでロボットのタスク汎化性能を向上させた。 | HF Upvotes 33 / GitHub ★3 / 機関: Amazon Frontier AI & Robotics / 統合スコア 34.0 | 2026-12-31 | [本文PDF](https://arxiv.org/pdf/2612.51192)<br>[詳細](https://arxiv.org/abs/2612.51192) |
| 3 | [**It Takes Two：プロアクティブおよびリアクティブなテイクオーバーを通じた、再生されたロボットの失敗からの学習**](https://arxiv.org/pdf/2612.51119)<br>*It Takes Two: Learning from Replayed Robot Failures via Proactive and Reactive Takeovers* | ロボットのビジョン・言語・アクションポリシーの失敗からの学習効率を高めるため、失敗した試行をプロアクティブおよびリアクティブなテイクオーバーで再生し、マスクされたアクションや欠陥セグメントで学習する手法「RoboITT」を提案した。シミュレーションおよび物理タスクの双方で成功率を向上させた。 | HF Upvotes 20 / 統合スコア 23.8 | 2026-12-31 | [本文PDF](https://arxiv.org/pdf/2612.51119)<br>[詳細](https://arxiv.org/abs/2612.51119) |

### 🛡️ 安全性・アライメント・評価・社会影響（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**マルチモーダル生成モデルにおける生成カテゴリと技術のサーベイ**](https://www.techscience.com/cmc/online/detail/29020/TSP_CMC_91637.pdf)<br>*A Survey of Generative Categories and Techniques in Multimodal Generative Models* | テキスト以外の多様なモダリティ（画像、音楽、動画等）へ急拡大するマルチモーダル生成モデル（MGM）の技術体系を整理し課題を明確にすることを目的に、6つの主要な生成モダリティと4つの適応技術を体系的にレビューした。忠実度、構成性、頑健性の観点から評価基準を整理し、報酬最適化のリスクや信頼性の課題について実証的証拠を分析した。 | IF相当 6.5 (Computers, Materials & Continua) / 被引用 14 / 統合スコア 33.1 | 2027-01-01 / Computers, Materials & Continua | [本文PDF](https://www.techscience.com/cmc/online/detail/29020/TSP_CMC_91637.pdf)<br>[詳細](https://doi.org/10.32604/cmc.2026.091637) |
| 2 | [**CodeWorld-Bench：シーン構築から動画合成までのコード・ツー・ビデオパイプラインの評価**](https://arxiv.org/pdf/2612.45348)<br>*CodeWorld-Bench: Evaluating Code-to-Video Pipelines from Scene Construction to Video Synthesis* | コードから動画を生成するパイプラインを客観的に評価する手法が不足している課題を解決するため、意図されたショットの録画と編集可能な参照プログラムをペアにしたベンチマーク「CodeWorld-Bench」を構築した。コーディングエージェントと動画生成器の間におけるタスク達成度やガイド忠実度を正確に測定できることを示した。 | HF Upvotes 23 / GitHub ★26 / 統合スコア 23.3 | 2026-12-28 | [本文PDF](https://arxiv.org/pdf/2612.45348)<br>[詳細](https://arxiv.org/abs/2612.45348) |
