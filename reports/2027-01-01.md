# 📚 毎朝のAI論文ダイジェスト（2027-01-01）

- **選定本数**: 15本（候補総数: 高IF査読誌 72件 [RSS 38 / OpenAlex 34] / HF Daily Papers 125件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🎨 マルチモーダル・画像・動画・音声 | [**SPROUT: 3Dボリューム画像の多クラスセグメンテーションのためのユーザーフレンドリーでスケーラブルなツールキット**](https://www.nature.com/articles/s41467-026-80285-2_reference.pdf)<br>*SPROUT: a user-friendly and scalable toolkit for multi-class segmentation of volumetric images* | 学習データを必要とせずに3Dボリューム画像の高精度なセグメンテーションを実現する解釈可能なフレームワークSPROUTを提案しました。専門知識に基づく画像強度や形態の情報を活用することで、多様なモダリティにおいて再現性の高いセグメンテーションを可能にし、手動アノテーションの課題を解決しました。様々なタスクでの定量的なベンチマーク評価により、従来手法との精度と手動作業量のトレードオフを明確に示しました。 | IF相当 20.9 (Nature Communications) / 機関: Natural History Museum / 被引用 12 / 統合スコア 66.2 | [本文PDF](https://www.nature.com/articles/s41467-026-80285-2_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41467-026-80285-2) |
| 2 | 🔬 ロボティクス・科学AI・実世界応用 | [**NMRPeak: 分子構造解明のためのクロスモーダル学習システム**](https://www.nature.com/articles/s41467-026-79806-w_reference.pdf)<br>*NMRPeak: a cross-modal learning system for molecular structure elucidation* | 分子構造とNMRスペクトルの関係を学習し、スペクトル予測・データベース検索・構造生成を統合したシステム「NMRPeak」を開発しました。スペクトルピークの適応的表現とピークを個別の原子に割り当てずに比較する手法により、シミュレーションと実データのギャップを克服しました。実験条件下において、分子検索で95%以上のトップ1精度を達成し、従来手法を大幅に上回る性能を示しました。 | IF相当 20.9 (Nature Communications) / 機関: Xiamen University / 被引用 14 / 統合スコア 66.2 | [本文PDF](https://www.nature.com/articles/s41467-026-79806-w_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41467-026-79806-w) |
| 3 | 🔬 ロボティクス・科学AI・実世界応用 | [**医療画像AIにおけるスケーラブルなデータドリフトモニタリング**](https://www.nature.com/articles/s41746-026-03301-1_reference.pdf)<br>*Scalable drift monitoring in medical imaging AI* | 医療画像AIの長期的な信頼性を維持するためのモジュール型フレームワーク「MMC+」を提案しました。マルチモーダルデータの合意性や基盤モデルの埋め込み、不確実性の定量化を活用することで、コスト効率の高いリアルタイムのパフォーマンス監視を実現しました。コロナ禍のマサチューセッツ総合病院のデータを用いた検証により、性能変化と相関する重要なデータシフトの検出に成功しました。 | IF相当 28.6 (npj Digital Medicine) / 機関: Microsoft (United States) / 被引用 18 / 統合スコア 56.0 | [本文PDF](https://www.nature.com/articles/s41746-026-03301-1_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41746-026-03301-1) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**段階的事前学習による解剖学から疾患表現型までの普遍的なCT表現学習**](https://www.nature.com/articles/s41746-026-03343-5_reference.pdf)<br>*Universal CT representations from anatomy to disease phenotype through stage-wise pretraining* | 多様なCTタスクに向けた大規模な基盤モデルファミリー「FlexiCT」を提案しました。2D軸位、3D解剖学的、レポート誘導型セマンティックアライメントを組み合わせた段階的な事前学習戦略により、セグメンテーションや検索などの多様な下流タスクにおいて従来の個別モデルと同等以上の性能を達成し、腫瘍ステージに関連する画像特徴を捉えることに成功しました。 | IF相当 28.6 (npj Digital Medicine) / 被引用 17 / 統合スコア 50.0 | 2026-12-30 / npj Digital Medicine | [本文PDF](https://www.nature.com/articles/s41746-026-03343-5_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41746-026-03343-5) |

### 🤖 AIエージェント・コーディング・ツール活用（5本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**El Agente Gráfico: 科学エージェントのためのセマンティック実行ランタイム**](https://pubs.rsc.org/sc/article-pdf/doi/10.1039/D6SC06851K/15292326/d6sc06851k.pdf)<br>*El Agente Gráfico: a semantic execution runtime for scientific agents* | 大規模言語モデル（LLM）に基づく科学エージェントの状態管理を改善するため、型付きグラフを用いて許可された遷移を強制する実行ランタイム「El Agente Gráfico」を提案しました。量子化学のベンチマークにおいて、LLMルーティングによるグラフを活用することで、マルチエージェント構造と同等以上の成功率を維持しつつ、APIコストを71〜81%削減し、実行時間を29〜53%短縮しました。 | IF相当 8.4 (Chemical Science) / 機関: University of Toronto / 被引用 37 / 統合スコア 54.4 | 2027-01-01 / Chemical Science | [本文PDF](https://pubs.rsc.org/sc/article-pdf/doi/10.1039/D6SC06851K/15292326/d6sc06851k.pdf)<br>[詳細](https://doi.org/10.1039/d6sc06851k) |
| 2 | [**Reelvolve: 再帰的に自己進化するコード・ビデオエージェント**](https://arxiv.org/pdf/2612.45391)<br>*Reelvolve: Recursively Self-Evolving Code-Video Agents* | 制御された実験と階層的なプログラム進化を用いて時空間制御と動画品質を向上させる、再帰的に自己進化するコード・ビデオエージェントフレームワーク「Reelvolve」を提案しました。新しい評価ベンチマークであるCVRSI-Benchを通じて、その有効性と性能を示しました。 | HF Upvotes 78 / GitHub ★18 / 機関: Tencent / 統合スコア 36.8 | 2026-12-28 | [本文PDF](https://arxiv.org/pdf/2612.45391)<br>[詳細](https://arxiv.org/abs/2612.45391) |
| 3 | [**Youtu-VL-GUI: 高性能なコンピュータ操作を実現するコンパクトなGUI専用エージェント**](https://arxiv.org/pdf/2612.48633)<br>*Youtu-VL-GUI: A Compact GUI-Only Agent Toward High-Performance Computer Use* | シェルやAPIに頼らず、スクリーンショット、マウス、キーボードのみでmacOS、Windows、Ubuntuを操作するオープンなGUI専用コンピュータ操作エージェント「Youtu-VL-GUI」を提案しました。検証済みのデモを用いた教師あり微調整や、強化学習と接頭辞木（プレフィックスツリー）によるターンごとのクレジット割り当てにより、コンパクトなモデルでありながら高パフォーマンスな操作を実現しました。 | HF Upvotes 42 / 機関: Tencent / 統合スコア 30.4 | 2026-12-30 | [本文PDF](https://arxiv.org/pdf/2612.48633)<br>[詳細](https://arxiv.org/abs/2612.48633) |
| 4 | [**SkyCUA: リアルタイムなコンピュータ操作エージェントに向けて**](https://arxiv.org/pdf/2612.48821)<br>*SkyCUA: Towards Real-Time Computer-Use Agents* | コンピュータ操作エージェントの推論遅延を解消するため、明示的な推論を維持しつつ直接的なアクション予測を学習するデュアルスピードフレームワーク「SkyCUA」を提案しました。思考スロットや高速ポリシーを用いた1フォワードパスでの予測や、教師モデルからの知識蒸留により、多様なデスクトップ・ウェブタスクにおいて応答時間を大幅に短縮しつつ性能を向上させました。 | HF Upvotes 50 / GitHub ★78 / 統合スコア 29.1 | 2026-12-30 | [本文PDF](https://arxiv.org/pdf/2612.48821)<br>[詳細](https://arxiv.org/abs/2612.48821) |
| 5 | [**WorldBind: 永続的なワールド生成のためのサーフェル固定型メモリ**](https://arxiv.org/pdf/2612.47186)<br>*WorldBind: Surfel-Anchored Memory for Persistent World Generation* | ビデオワールドモデルにおいて視点変更にまたがって永続的なシーンを生成するため、明確な3Dサーフェル幾何学と履歴キーフレームのテクスチャを組み合わせたハイブリッドメモリ「WorldBind」を提案しました。2D空間での表面対応追跡と幾何学的に整合した条件付けビューの合成により、従来の3Dメモリや検索ベースのメモリで問題となっていたドリフトや破綻を抑制し、長期的なシーン生成を実現しました。 | HF Upvotes 14 / GitHub ★7 / 機関: ARC Lab, Tencent / 統合スコア 25.3 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.47186)<br>[詳細](https://arxiv.org/abs/2612.47186) |

### 🎨 マルチモーダル・画像・動画・音声（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**SPROUT: 3Dボリューム画像の多クラスセグメンテーションのためのユーザーフレンドリーでスケーラブルなツールキット**](https://www.nature.com/articles/s41467-026-80285-2_reference.pdf)<br>*SPROUT: a user-friendly and scalable toolkit for multi-class segmentation of volumetric images* | 学習データを必要とせずに3Dボリューム画像の高精度なセグメンテーションを実現する解釈可能なフレームワークSPROUTを提案しました。専門知識に基づく画像強度や形態の情報を活用することで、多様なモダリティにおいて再現性の高いセグメンテーションを可能にし、手動アノテーションの課題を解決しました。様々なタスクでの定量的なベンチマーク評価により、従来手法との精度と手動作業量のトレードオフを明確に示しました。 | IF相当 20.9 (Nature Communications) / 機関: Natural History Museum / 被引用 12 / 統合スコア 66.2 | 2026-12-30 / Nature Communications | [本文PDF](https://www.nature.com/articles/s41467-026-80285-2_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41467-026-80285-2) |
| 2 | [**オムニエージェントの最終試験：専門的な視聴覚ワークフローの評価**](https://arxiv.org/pdf/2612.48994)<br>*Omni Agents' Last Exam* | 現実世界の複雑なプロフェッショナル向け視聴覚ワークフローをエージェントが自律的に遂行できるかを評価する新しいベンチマーク「OmniALE」を提案しました。8分野の88に及ぶ長期的なタスクを用いて最先端のマルチモーダルモデルを評価した結果、現状のモデルでは視覚と音声の統合的な理解や制作基準の充足に大きな課題があることを明らかにしました。 | HF Upvotes 93 / GitHub ★16 / 統合スコア 35.8 | 2026-12-30 | [本文PDF](https://arxiv.org/pdf/2612.48994)<br>[詳細](https://arxiv.org/abs/2612.48994) |
| 3 | [**PreciseGen: 統合マルチモーダルモデルにおける高精度な画像生成と編集の実現**](https://arxiv.org/pdf/2612.47191)<br>*PreciseGen: Enabling Precise Image Generation and Editing in Unified Multimodal Models* | 既存の統合マルチモーダルモデルにおける細粒度な画像生成や編集の困難さを解決するため、計画・実行フレームワーク「PreciseGen」を提案しました。理解タワーでバウンディングボックスの計画を立て、領域認識ルーティング注意機構や境界整合RoPEを用いることで、生成タワーへの正確な空間情報の伝達と高精度な合成を実現しました。 | HF Upvotes 46 / GitHub ★26 / 統合スコア 27.7 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.47191)<br>[詳細](https://arxiv.org/abs/2612.47191) |

### ⚡ 推論最適化・ハードウェア・効率計算（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**AIファクトリー：クラウドとHPCの境界を再考する時機**](https://doi.org/10.1145/3815123)<br>*AI Factories: It’s Time to Rethink the Cloud-HPC Divide* | AIワークロードの多様化に伴い、HPC（高性能計算）とクラウド環境の分断によって生じるリソースの断片化や非効率性を解決するため、統合されたデュアルスタックアーキテクチャを提案しました。共有された計算・ストレージ・ネットワークリソース上で両者の実行モデルを共存させ、ハイブリッドなスケジュール管理と統一データサービスを通じてAIインフラの利用効率と柔軟性を向上させます。 | IF相当 5.5 (Communications of the ACM) / 機関: Universitat Rovira i Virgili / 被引用 12 / 統合スコア 37.2 | 2026-12-29 / Communications of the ACM | [本文](https://doi.org/10.1145/3815123) |

### 🔬 ロボティクス・科学AI・実世界応用（4本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**NMRPeak: 分子構造解明のためのクロスモーダル学習システム**](https://www.nature.com/articles/s41467-026-79806-w_reference.pdf)<br>*NMRPeak: a cross-modal learning system for molecular structure elucidation* | 分子構造とNMRスペクトルの関係を学習し、スペクトル予測・データベース検索・構造生成を統合したシステム「NMRPeak」を開発しました。スペクトルピークの適応的表現とピークを個別の原子に割り当てずに比較する手法により、シミュレーションと実データのギャップを克服しました。実験条件下において、分子検索で95%以上のトップ1精度を達成し、従来手法を大幅に上回る性能を示しました。 | IF相当 20.9 (Nature Communications) / 機関: Xiamen University / 被引用 14 / 統合スコア 66.2 | 2026-12-30 / Nature Communications | [本文PDF](https://www.nature.com/articles/s41467-026-79806-w_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41467-026-79806-w) |
| 2 | [**医療画像AIにおけるスケーラブルなデータドリフトモニタリング**](https://www.nature.com/articles/s41746-026-03301-1_reference.pdf)<br>*Scalable drift monitoring in medical imaging AI* | 医療画像AIの長期的な信頼性を維持するためのモジュール型フレームワーク「MMC+」を提案しました。マルチモーダルデータの合意性や基盤モデルの埋め込み、不確実性の定量化を活用することで、コスト効率の高いリアルタイムのパフォーマンス監視を実現しました。コロナ禍のマサチューセッツ総合病院のデータを用いた検証により、性能変化と相関する重要なデータシフトの検出に成功しました。 | IF相当 28.6 (npj Digital Medicine) / 機関: Microsoft (United States) / 被引用 18 / 統合スコア 56.0 | 2026-12-30 / npj Digital Medicine | [本文PDF](https://www.nature.com/articles/s41746-026-03301-1_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41746-026-03301-1) |
| 3 | [**WoRV-0: シミュレーション実証からの記憶と推論を備えたネイティブロボット制御**](https://arxiv.org/pdf/2612.47164)<br>*WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations* | シミュレーション環境で訓練されたコンパクトな9Bサイズの視覚言語モデルにより、高いロボット制御成功率を実現しました。Adaptive Keyposeを用いた記憶・推論・行動の統合により、従来の訓練コストを大幅に削減しつつ効率的な制御を可能にしました。 | HF Upvotes 107 / GitHub ★9 / 統合スコア 31.8 | 2026-12-29 | [本文PDF](https://arxiv.org/pdf/2612.47164)<br>[詳細](https://arxiv.org/abs/2612.47164) |
| 4 | [**入院中の臨床軌跡のダイナミクスの学習**](https://arxiv.org/pdf/2612.47620)<br>*Learning the dynamics of clinical trajectories during hospitalization* | 大規模な入院臨床イベントデータを用いて事前学習された医療用ワールドモデル「LYNIC」を提案しました。次のイベントのタイミングや埋め込みの自己教師あり予測を通じて統一的な患者表現を学習し、汎用的な臨床予測や検索タスクにおいて優れた性能を実現しました。 | HF Upvotes 67 / 統合スコア 27.4 | 2026-12-30 | [本文PDF](https://arxiv.org/pdf/2612.47620)<br>[詳細](https://arxiv.org/abs/2612.47620) |

### 🛡️ 安全性・アライメント・評価・社会影響（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**LeMat-GenBench: 結晶生成モデルのための統合評価フレームワーク**](https://www.nature.com/articles/s41524-026-02342-0_reference.pdf)<br>*LeMat-GenBench: a unified evaluation framework for crystal generative models* | 無機結晶の逆設計における生成AIモデルの標準的な評価が欠如している課題を解決するため、統合ベンチマーク「LeMat-GenBench」を構築しました。オープンソースの評価スイートと公開リーダーボードを提供し、12の最新生成モデルを評価しました。その結果、安定性の向上には新規性や多様性の低下が伴うことなど、今後のモデル開発に向けた重要な知見を明らかにしました。 | IF相当 15.7 (npj Computational Materials) / 機関: Harvey Mudd College / 被引用 56 / 統合スコア 50.4 | 2026-12-30 / npj Computational Materials | [本文PDF](https://www.nature.com/articles/s41524-026-02342-0_reference.pdf)<br>[詳細](https://doi.org/10.1038/s41524-026-02342-0) |
