# 📚 毎朝のAI論文ダイジェスト（2026-12-18）

- **選定本数**: 15本（候補総数: 高IF査読誌 68件 [RSS 37 / OpenAlex 31] / HF Daily Papers 128件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🤖 AIエージェント・コーディング・ツール活用 | [**自律的な開発と進化を通じた累積的エージェントスキル生成**](https://www.nature.com/articles/s42256-026-01350-5.pdf)<br>*Cumulative agentic skill creation through autonomous development and evolution* | LLMのツール利用パラダイムにおける適応性と拡張性の限界を解決するため、継続的学習と自己反省のメタスキルを備えた自己進化型エージェントフレームワーク「CASCADE」を提案した。ウェブ検索やコード抽出を活用して複雑な外部ツールをマスターし、材料科学や化学のベンチマークにおいて極めて高い成功率を達成した。 | IF相当 36.5 (Nature Machine Intelligence) / 機関: Lawrence Berkeley National Laboratory / 被引用 64 / 統合スコア 72.0 | [本文PDF](https://www.nature.com/articles/s42256-026-01350-5.pdf)<br>[詳細](https://doi.org/10.1038/s42256-026-01350-5) |
| 2 | 🔬 ロボティクス・科学AI・実世界応用 | [**多ドメインタンパク質および複合体のためのコンフォメーション・アンサンブル予測**](https://doi.org/10.1038/s41586-026-11440-4)<br>*Conformational ensemble prediction for multidomain proteins and complexes* | 深層学習における折り畳み領域と不規則領域の多様性予測の困難さを解決するため、混合専門家アーキテクチャをフローマッチングに統合した生成フレームワーク「IDPFold2」を開発した。これにより、多ドメインタンパク質のコンフォメーション不均一性を正確にモデル化し、実験観測への高い適合性を示した。 | IF相当 21.6 (Nature) / 機関: Shanghai Jiao Tong University / 被引用 14 / 統合スコア 66.6 | [本文](https://doi.org/10.1038/s41586-026-11440-4) |
| 3 | 🔬 ロボティクス・科学AI・実世界応用 | [**現在の検証慣行が外科用AIの開発を損ねる**](https://www.nature.com/articles/s41551-026-01841-1.pdf)<br>*Current validation practice undermines surgical AI development* | 外科用AIの臨床応用が遅れている原因である不十分な検証手法の問題を解決するため、国際専門家とのDelphi法を通じて検証における落とし穴の包括的なカタログを提示した。時空間データの構造を無視することが誤った結果をもたらすことを示し、厳格な検証のためのベストプラクティスを提案した。 | IF相当 21.6 (Nature Biomedical Engineering) / 機関: German Cancer Research Center / 被引用 14 / 統合スコア 66.6 | [本文PDF](https://www.nature.com/articles/s41551-026-01841-1.pdf)<br>[詳細](https://doi.org/10.1038/s41551-026-01841-1) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**2027年の科学：今後1年間に注目すべき発見**](https://www.nature.com/articles/d41586-026-03975-3)<br>*Science in 2027: the discoveries to watch for in the coming year* | AIの進歩、画期的な新薬、日食など、今後の研究を形作る動向について展望をまとめた。科学技術の未来における重要なマイルストーンや注目のブレイクスルーを紹介している。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-17 / Nature | [本文](https://www.nature.com/articles/d41586-026-03975-3) |
| 2 | [**Cosmos-Latent-Policy：動画基盤モデルは潜在空間における行動方策学習者である**](https://arxiv.org/pdf/2612.23913)<br>*Cosmos-Latent-Policy: Video Foundation Model is Action Policy Learner in Latent Space* | 動画生成を行わずに効率的なロボット制御を実現するため、凍結された動画ワールドモデル内に軽量な潜在ゲートウェイと行動エキスパートを組み込んだ「Cosmos-Latent-Policy」を提案した。シミュレーションおよび現実世界において優れた制御性能を達成した。 | HF Upvotes 31 / 機関: NVIDIA / 統合スコア 28.5 | 2026-12-15 | [本文PDF](https://arxiv.org/pdf/2612.23913)<br>[詳細](https://arxiv.org/abs/2612.23913) |
| 3 | [**過去と現在の調和：補完的なオンポリシー自己蒸留によるストリーミング動画理解**](https://arxiv.org/pdf/2612.26075)<br>*Harmonizing Past and Present: Streaming Video Understanding via Complementary On-Policy Self-Distillation* | 固定メモリ条件下でのストリーミング動画理解の課題を解決するため、過去とリアルタイムの教師モデルの知識を統合した「StreamDuo」を提案した。補完的なオンポリシー自己蒸留により、効率的かつ高精度な動画認識を実現した。 | HF Upvotes 41 / GitHub ★30 / 統合スコア 27.0 | 2026-12-16 | [本文PDF](https://arxiv.org/pdf/2612.26075)<br>[詳細](https://arxiv.org/abs/2612.26075) |

### 🤖 AIエージェント・コーディング・ツール活用（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**自律的な開発と進化を通じた累積的エージェントスキル生成**](https://www.nature.com/articles/s42256-026-01350-5.pdf)<br>*Cumulative agentic skill creation through autonomous development and evolution* | LLMのツール利用パラダイムにおける適応性と拡張性の限界を解決するため、継続的学習と自己反省のメタスキルを備えた自己進化型エージェントフレームワーク「CASCADE」を提案した。ウェブ検索やコード抽出を活用して複雑な外部ツールをマスターし、材料科学や化学のベンチマークにおいて極めて高い成功率を達成した。 | IF相当 36.5 (Nature Machine Intelligence) / 機関: Lawrence Berkeley National Laboratory / 被引用 64 / 統合スコア 72.0 | 2026-12-16 / Nature Machine Intelligence | [本文PDF](https://www.nature.com/articles/s42256-026-01350-5.pdf)<br>[詳細](https://doi.org/10.1038/s42256-026-01350-5) |

### 🎨 マルチモーダル・画像・動画・音声（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**少数ステップ自己回帰型動画生成のための因果的並列デコーディング蒸留**](https://arxiv.org/pdf/2612.27215)<br>*Causal Parallel Decoding Distillation for Few-Step Autoregressive Video Generation* | 自己回帰型動画拡散モデルの品質と多様性を向上させるため、単段階の蒸留手法「Causal PDD」を提案した。学習可能なKVコンプレッサーとセレクターを用いて、リアルタイム性を維持しながら長期間の一貫性を改善した。 | HF Upvotes 14 / GitHub ★1155 / 機関: NVIDIA / 統合スコア 32.6 | 2026-12-16 | [本文PDF](https://arxiv.org/pdf/2612.27215)<br>[詳細](https://arxiv.org/abs/2612.27215) |
| 2 | [**DeFormer：4ステムを超える潜在空間ベースの音楽音源分離**](https://arxiv.org/pdf/2612.27220)<br>*DeFormer: Latent-Based Music Source Separation Beyond Four Stems* | 音楽の混合音を12の楽器グループに分離する課題において、クロスソース相互作用とスパース・偏った教師あり学習を組み合わせた手法「DeFormer」を提案した。従来のベースラインと比較して客観的および主観的なパフォーマンスを向上させた。 | HF Upvotes 13 / GitHub ★11 / 機関: Meta Llama / 統合スコア 29.1 | 2026-12-16 | [本文PDF](https://arxiv.org/pdf/2612.27220)<br>[詳細](https://arxiv.org/abs/2612.27220) |
| 3 | [**試行錯誤を超えて：信頼性の高いオムニモーダル動画生成へのパラダイムシフト**](https://arxiv.org/pdf/2612.25958)<br>*Beyond Trial and Error: A Paradigm Shift toward Reliable Omni-Modal Video Generation* | 単一のバックボーンでテキスト、画像、マルチモーダル参照から長尺・高解像度の動画生成と編集をネイティブに行う「PixVerse-Omni」を提案した。効率的なスパースアテンション機構と最適化された推論スタックにより、画質を維持しつつ計算コストを大幅に削減した。 | HF Upvotes 54 / GitHub ★12 / 統合スコア 28.1 | 2026-12-16 | [本文PDF](https://arxiv.org/pdf/2612.25958)<br>[詳細](https://arxiv.org/abs/2612.25958) |

### ⚡ 推論最適化・ハードウェア・効率計算（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**大規模コードモデルのためのパラメータ効率の良いファインチューニングに関する体系的文献レビュー**](https://doi.org/10.1145/3796522)<br>*A Systematic Literature Review of Parameter-Efficient Fine-Tuning for Large Code Models* | コード生成AIモデルの学習と調整における膨大な計算コストの課題に対処するため、パラメータ効率的ファインチューニング（PEFT）の適用に関する体系的文献レビューを実施した。28本の論文を分析し、タスクの種類や効率性への影響に基づいた包括的な分類体系を構築した。 | IF相当 14.4 (ACM Transactions on Software Engineering and Methodology) / 被引用 19 / 統合スコア 43.3 | 2026-12-16 / ACM Transactions on Software Engineering and Methodology | [本文](https://doi.org/10.1145/3796522) |
| 2 | [**BOXBOX：長期的なパフォーマンス最適化のための再帰的ハーネス自己改善**](https://arxiv.org/pdf/2611.09218)<br>*BOXBOX: Recursive Harness Self-Improvement for Long-Running Performance Optimization* | 長時間のオープンエンドなソフトウェア最適化タスクにおいて、エージェントがタスク固有の経験を活用して自身のハーネスを動的に改善する「BOXBOX」を提案した。実行コンテキストを維持しながらハーネスの改訂とホットリロードを行い、従来手法よりも効率的な高速化を実現した。 | HF Upvotes 27 / 機関: Microsoft Research / 統合スコア 27.7 | 2026-12-14 | [本文PDF](https://arxiv.org/pdf/2611.09218)<br>[詳細](https://arxiv.org/abs/2611.09218) |

### 🔬 ロボティクス・科学AI・実世界応用（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**多ドメインタンパク質および複合体のためのコンフォメーション・アンサンブル予測**](https://doi.org/10.1038/s41586-026-11440-4)<br>*Conformational ensemble prediction for multidomain proteins and complexes* | 深層学習における折り畳み領域と不規則領域の多様性予測の困難さを解決するため、混合専門家アーキテクチャをフローマッチングに統合した生成フレームワーク「IDPFold2」を開発した。これにより、多ドメインタンパク質のコンフォメーション不均一性を正確にモデル化し、実験観測への高い適合性を示した。 | IF相当 21.6 (Nature) / 機関: Shanghai Jiao Tong University / 被引用 14 / 統合スコア 66.6 | 2026-12-16 / Nature | [本文](https://doi.org/10.1038/s41586-026-11440-4) |
| 2 | [**現在の検証慣行が外科用AIの開発を損ねる**](https://www.nature.com/articles/s41551-026-01841-1.pdf)<br>*Current validation practice undermines surgical AI development* | 外科用AIの臨床応用が遅れている原因である不十分な検証手法の問題を解決するため、国際専門家とのDelphi法を通じて検証における落とし穴の包括的なカタログを提示した。時空間データの構造を無視することが誤った結果をもたらすことを示し、厳格な検証のためのベストプラクティスを提案した。 | IF相当 21.6 (Nature Biomedical Engineering) / 機関: German Cancer Research Center / 被引用 14 / 統合スコア 66.6 | 2026-12-16 / Nature Biomedical Engineering | [本文PDF](https://www.nature.com/articles/s41551-026-01841-1.pdf)<br>[詳細](https://doi.org/10.1038/s41551-026-01841-1) |
| 3 | [**生成的人果実的テストは言語神経科学におけるデータ駆動型モデルと科学理論を橋渡しする**](https://www.nature.com/articles/s41593-026-02526-3.pdf)<br>*Generative causal testing bridges data-driven models and scientific theories in language neuroscience* | 大規模言語モデル（LLM）の脳活動予測における不透明性を解決するため、予測モデルから脳の言語選択性の自然言語説明を生成し検証するフレームワーク「Generative Causal Testing (GCT)」を提案した。脳の特定領域における選択性を解釈し、データ駆動型モデルと科学的仮説のギャップを埋めることに成功した。 | IF相当 18.2 (Nature Neuroscience) / 機関: The University of Texas at Austin / 被引用 17 / 統合スコア 64.4 | 2026-12-16 / Nature Neuroscience | [本文PDF](https://www.nature.com/articles/s41593-026-02526-3.pdf)<br>[詳細](https://doi.org/10.1038/s41593-026-02526-3) |

### 🛡️ 安全性・アライメント・評価・社会影響（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**コードインテリジェンスにおける大規模言語モデルのベンチマーク環境の調査**](https://doi.org/10.1145/3800957)<br>*Surveying the Benchmarking Landscape of Large Language Models in Code Intelligence* | コードインテリジェンス分野におけるLLMの急速な発展に伴い、その能力を適切に評価するためのベンチマークの現状を調査した。2020年から2025年までの142本の論文を分析し、タスクの網羅性、データセットの特性、パフォーマンス指標に関する包括的なレビューを提供した。 | IF相当 14.4 (ACM Transactions on Software Engineering and Methodology) / 被引用 18 / 統合スコア 43.3 | 2026-12-16 / ACM Transactions on Software Engineering and Methodology | [本文](https://doi.org/10.1145/3800957) |
| 2 | [**今重要なことは何か？マルチターン型人間・AIインタラクションにおけるアテンションの不整合の解明**](https://arxiv.org/pdf/2612.11568)<br>*What Matters Right Now? Unpacking Attention Misalignment in Multi-Turn Human-AI Interaction* | アシスタントの応答におけるユーザーの即時的な関心の予測の難しさを克服するため、対話のターン数を削減しタスク完了を改善する手法について分析した。予測される焦点をあらかじめ提示することが対話効率の向上につながることを示した。 | HF Upvotes 98 / GitHub ★55 / 統合スコア 33.1 | 2026-12-07 | [本文PDF](https://arxiv.org/pdf/2612.11568)<br>[詳細](https://arxiv.org/abs/2612.11568) |
| 3 | [**Embodied-SafeWorld：身にまとうAIにおける人間中心の安全性に関する包括的ベンチマーク**](https://arxiv.org/pdf/2612.21936)<br>*Embodied-SafeWorld: A Comprehensive Benchmark for Human-Centric Safety in Embodied AI* | ロボット工学の従来の機械中心の安全性評価の限界を克服するため、人間に害を及ぼさないことに焦点を当てた人間中心の安全性を提唱した。危険なシナリオを合成するパイプラインとシミュレーション環境「Embodied-SafeWorld」を構築し、多様なリスクカテゴリに対する包括的な評価を実現した。 | HF Upvotes 192 / 統合スコア 30.0 | 2026-12-14 | [本文PDF](https://arxiv.org/pdf/2612.21936)<br>[詳細](https://arxiv.org/abs/2612.21936) |
