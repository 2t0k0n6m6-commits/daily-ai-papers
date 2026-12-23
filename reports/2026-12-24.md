# 📚 毎朝のAI論文ダイジェスト（2026-12-24）

- **選定本数**: 15本（候補総数: 高IF査読誌 76件 [RSS 41 / OpenAlex 35] / HF Daily Papers 136件 / arXiv 60件）
- **ランキング基準**: 統合インパクトスコア順（高IF査読誌IF ＋ HF Upvotes / GitHub Stars ＋ トップ学会・研究機関評価）

## 🏆 総合インパクト TOP 3 ハイライト

| 順位 | 分野 | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | 🎨 マルチモーダル・画像・動画・音声 | [**テキストの視覚的読解：テキストのトークン化から入力側のビジュアルリーディングへ**](https://arxiv.org/pdf/2510.18840)<br>*See the Text: From Text Tokenization to Input-Side Visual Reading* | 大規模言語モデル（LLM）のテキスト入力におけるサブワードトークン化の過剰分割問題を解決するため、テキストを画像として視覚的に処理する手法「SEETOK」を提案しました。ビジョンエンコーダーを活用することで、計算量を大幅に削減しつつ、マルチモーダル指示への追従性能を向上させました。 | IF相当 29.3 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 被引用 17 / 統合スコア 60.0 | [本文PDF](https://arxiv.org/pdf/2510.18840)<br>[詳細](https://doi.org/10.1109/tpami.2026.3766086) |
| 2 | 🧠 LLM・推論・基盤モデル | [**「誰もがPIになり得る」：AIが科学をどう変えるかについてのGoogleリサーチチーフの見解**](https://www.nature.com/articles/d41586-026-04157-x)<br>*‘Everybody could become a PI’: Google research chief on how AI is changing science* | AIが科学的発見をどのように加速させているか、またそれによってアカデミアのシステムがどのように適応していく必要があるかについて、Googleのリサーチ責任者であるYossi Matias氏が語った展望を伝えています。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | [本文](https://www.nature.com/articles/d41586-026-04157-x) |
| 3 | 🔬 ロボティクス・科学AI・実世界応用 | [**存在しない記事を引用する論文が増加中 — その原因はAIにある**](https://www.nature.com/articles/d41586-026-03957-5)<br>*An increasing number of papers are citing articles that don’t exist — and AI is to blame* | 科学論文における存在しない文献の幻覚（ハルシネーション）引用が増加している現状を取り上げ、論文執筆におけるAIの広範な利用と、ジャーナルやモデレーターの対応の遅れが原因であることを指摘しています。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | [本文](https://www.nature.com/articles/d41586-026-03957-5) |

## 📂 分野別 AI論文一覧（各分野内・インパクト順）

### 🧠 LLM・推論・基盤モデル（4本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**「誰もがPIになり得る」：AIが科学をどう変えるかについてのGoogleリサーチチーフの見解**](https://www.nature.com/articles/d41586-026-04157-x)<br>*‘Everybody could become a PI’: Google research chief on how AI is changing science* | AIが科学的発見をどのように加速させているか、またそれによってアカデミアのシステムがどのように適応していく必要があるかについて、Googleのリサーチ責任者であるYossi Matias氏が語った展望を伝えています。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-23 / Nature | [本文](https://www.nature.com/articles/d41586-026-04157-x) |
| 2 | [**AIはスマートウォッチの信号を用いて高血圧を検出できる**](https://www.nature.com/articles/d41586-026-03871-w)<br>*AI can use smartwatch signals to detect high blood pressure* | 日常使用の一般的なスマートウォッチに搭載された光センサーと加速度センサーのデータから、高血圧を検出するAIシステムを開発しました。医師の診察室で行うカフ式血圧測定と同等の精度で高血圧を検出できることを示しました。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-23 / Nature | [本文](https://www.nature.com/articles/d41586-026-03871-w) |
| 3 | [**BeyondDRC：アナログICレイアウトにおける人間専門家に対するLLMエージェントのストレステスト**](https://arxiv.org/pdf/2612.35410)<br>*BeyondDRC: Stress-Testing LLM Agents Against Human Experts in Analog IC Layout* | LLMが生成したアナログ回路レイアウトを検証する新しいベンチマークを構築し、多くの合格レイアウトが物理的ストレステストで劣化することを明らかにしました。また、視覚的フィードバックよりも簡潔なガイドラインの方が性能低下を防ぐのに効果的であることを示しました。 | HF Upvotes 35 / GitHub ★44 / 機関: Tsinghua University / 統合スコア 32.3 | 2026-12-21 | [本文PDF](https://arxiv.org/pdf/2612.35410)<br>[詳細](https://arxiv.org/abs/2612.35410) |
| 4 | [**Nested-MoE：1つの事前学習済みMixture-of-Expertsから複数メモリ予算に対応するモデルファミリを学習する**](https://arxiv.org/pdf/2612.37744)<br>*Nested-MoE: Learning a Model Family Across Memory Budgets from One Pretrained MoE* | 単一のMixture-of-Experts（MoE）チェックポイントを、メモリ予算が異なる厳密に入れ子構造になったサブモデル群に適応させる軽量な2段階フレームワーク「Nested-MoE」を提案しました。専門家の順序付け再校正と検証器による共同蒸留により、様々なメモリ予算において高い精度を維持しました。 | HF Upvotes 37 / GitHub ★38 / 統合スコア 30.6 | 2026-12-22 | [本文PDF](https://arxiv.org/pdf/2612.37744)<br>[詳細](https://arxiv.org/abs/2612.37744) |

### 🤖 AIエージェント・コーディング・ツール活用（3本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**人間の科学者とAIエージェントのダイナミクスはどのように展開しているのか**](https://www.nature.com/articles/s41592-026-03408-z)<br>*How is the dynamic between human scientists and AI agents unfolding?* | スタンフォード大学の計算機科学者ジェームズ・ゾウ氏に対するインタビューを通じて、人間とAIエージェントの協働関係やその進化の動向について探求しています。 | IF相当 36.1 (Nature Methods) / 統合スコア 57.0 | 2026-12-23 / Nature Methods | [本文](https://www.nature.com/articles/s41592-026-03408-z) |
| 2 | [**SIMONの指示に従え：ヒューマノイドロボットのためのエージェント型・自己改善型モーション合成**](https://arxiv.org/pdf/2612.35514)<br>*Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots* | コード生成エージェントの推論と継続的学習を活用し、ヒューマノイドロボットの自己改善型モーション合成を実現する「SIMON」を提案しました。物理的検証器を用いた失敗の診断とスキルの蒸留により、事前のモーションプライや歩行ポリシーなしで多様なシミュレーションシーンを高精度に解決しました。 | HF Upvotes 76 / 機関: Amazon Frontier AI & Robotics / 統合スコア 34.2 | 2026-12-21 | [本文PDF](https://arxiv.org/pdf/2612.35514)<br>[詳細](https://arxiv.org/abs/2612.35514) |
| 3 | [**MiniSkydive：リアルタイムのコンピュータ操作とインタラクションに向けたオープンソース全二重エージェントの探索**](https://arxiv.org/pdf/2612.35593)<br>*MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction* | デスクトップでの人間とAIのリアルタイム協働を実現するため、トレーニング不要の全二重エージェント「MiniSkydive」を提案しました。連続的なオーディオビジュアル知覚とアクション実行を分離し、高速な実行と低遅延なGUI制御を可能にしました。 | HF Upvotes 84 / GitHub ★851 / 統合スコア 33.9 | 2026-12-21 | [本文PDF](https://arxiv.org/pdf/2612.35593)<br>[詳細](https://arxiv.org/abs/2612.35593) |

### 🎨 マルチモーダル・画像・動画・音声（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**テキストの視覚的読解：テキストのトークン化から入力側のビジュアルリーディングへ**](https://arxiv.org/pdf/2510.18840)<br>*See the Text: From Text Tokenization to Input-Side Visual Reading* | 大規模言語モデル（LLM）のテキスト入力におけるサブワードトークン化の過剰分割問題を解決するため、テキストを画像として視覚的に処理する手法「SEETOK」を提案しました。ビジョンエンコーダーを活用することで、計算量を大幅に削減しつつ、マルチモーダル指示への追従性能を向上させました。 | IF相当 29.3 (IEEE Transactions on Pattern Analysis and Machine Intelligence) / 被引用 17 / 統合スコア 60.0 | 2026-12-21 / IEEE Transactions on Pattern Analysis and Machine Intelligence | [本文PDF](https://arxiv.org/pdf/2510.18840)<br>[詳細](https://doi.org/10.1109/tpami.2026.3766086) |

### ⚡ 推論最適化・ハードウェア・効率計算（2本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**生物学的知識に基づく変分推論により、解釈可能な細胞表現型解析と発見が可能に**](https://www.nature.com/articles/s42256-026-01346-1)<br>*Biologically informed variational inference enables interpretable cell phenotyping and discovery* | 単一細胞マルチオミクスデータを統合するために生物学的知識をアーキテクチャに組み込んだ深層学習モデル「NetworkVI」を提案しました。免疫細胞のサブ状態や老化の署名、CRISPR変異の効果を解釈可能に明らかにすることを示しました。 | IF相当 18.8 (Nature Machine Intelligence) / 統合スコア 53.8 | 2026-12-23 / Nature Machine Intelligence | [本文](https://www.nature.com/articles/s42256-026-01346-1) |
| 2 | [**WorkX：プライバシーファーストで費用対効果の高いAIアシスタント**](https://arxiv.org/pdf/2612.36899)<br>*WorkX: A Privacy-first and Cost-efficient AI Assistant* | デスクトップエージェント向けにオンデバイス推論とクラウド推論を組み合わせた「WorkX」を提案しました。ターンごとにモデルを選択し、共有コンテキストとデバイス最適化を活用することで、タスク性能を維持しつつクラウド利用コストの削減と高速化を実現しました。 | HF Upvotes 94 / GitHub ★89 / 機関: alibaba / 統合スコア 39.2 | 2026-12-22 | [本文PDF](https://arxiv.org/pdf/2612.36899)<br>[詳細](https://arxiv.org/abs/2612.36899) |

### 🔬 ロボティクス・科学AI・実世界応用（4本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**存在しない記事を引用する論文が増加中 — その原因はAIにある**](https://www.nature.com/articles/d41586-026-03957-5)<br>*An increasing number of papers are citing articles that don’t exist — and AI is to blame* | 科学論文における存在しない文献の幻覚（ハルシネーション）引用が増加している現状を取り上げ、論文執筆におけるAIの広範な利用と、ジャーナルやモデレーターの対応の遅れが原因であることを指摘しています。 | IF相当 50.5 (Nature) / 統合スコア 57.0 | 2026-12-23 / Nature | [本文](https://www.nature.com/articles/d41586-026-03957-5) |
| 2 | [**AlienLab：視覚的に根拠に基づいた実験を通じた反実仮想的な科学法則の発見**](https://arxiv.org/pdf/2612.37602)<br>*AlienLab: Discovering Counterfactual Scientific Laws through Visually Grounded Experimentation* | AIエージェントが自らの実験を通じて新しい科学法則を発見できるかを評価するベンチマーク「AlienLab」を提案しました。エージェントが未知の「エイリアン法則」を実際の実験室のように機器を操作して発見し、その仮説が未見のテストを予測できるかを厳密に評価できることを示しました。 | HF Upvotes 29 / GitHub ★1 / 統合スコア 26.7 | 2026-12-22 | [本文PDF](https://arxiv.org/pdf/2612.37602)<br>[詳細](https://arxiv.org/abs/2612.37602) |
| 3 | [**AstraBrain-Agent：並行する人間とのインタラクションと常時稼働の役割を担うリアルタイムのエージェント型ロボティクス**](https://arxiv.org/pdf/2612.30173)<br>*AstraBrain-Agent: Real-Time Agentic Robotics for Concurrent Human Interaction and Standing Roles* | オープンな空間で人間と協働しながら常時立ち回りを行うロボットに向けた、リアルタイムのエージェント型ロボティクスアーキテクチャ「AstraBrain-Agent」を提案しました。音声インタラクションを処理するシステム1と非同期の役割管理を行うシステム2を組み合わせ、自律的な継続稼働を実現しました。 | HF Upvotes 55 / 統合スコア 26.2 | 2026-12-18 | [本文PDF](https://arxiv.org/pdf/2612.30173)<br>[詳細](https://arxiv.org/abs/2612.30173) |
| 4 | [**CoSiT：実世界・シミュレーション間を往還するロボットマニピュレーションのための構築・シミュレーション・転移フレームワーク**](https://arxiv.org/pdf/2612.34071)<br>*CoSiT: Construct, Simulate, and Transfer for Real-to-Sim-to-Real Robot Manipulation* | ビジョン言語エージェントと自己回帰型動画拡散レンダラーを用いて、フォトリアルなシミュレーション体験を生成する実世界・シミュレーション間フレームワークを提案しました。アクションセグメントと実行時間を削減することで、実ロボットでのポリシー実行性能を向上させました。 | HF Upvotes 40 / GitHub ★12 / 統合スコア 26.2 | 2026-12-21 | [本文PDF](https://arxiv.org/pdf/2612.34071)<br>[詳細](https://arxiv.org/abs/2612.34071) |

### 🛡️ 安全性・アライメント・評価・社会影響（1本）

| # | タイトル（クリックで本文へ） | 要点 | インパクト根拠 | 公開日 / 掲載誌 | リンク |
| :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | [**おおむね近似的に正しい連合学習**](http://jmlr.org/papers/v27/24-1799.html)<br>*Probably Approximately Correct Federated Learning* | 連合学習におけるプライバシー、有用性、効率性のトレードオフを最適化する問題に対し、PAC学習に基づくフレームワーク「FedPAC」を導入しました。クライアントのサンプルサイズを適切に設定することで、プライバシー保護と学習精度のバランスを理論的に保証しました。 | IF相当 5.1 (JMLR) / 統合スコア 34.3 | 2026-12-24 / JMLR | [本文](http://jmlr.org/papers/v27/24-1799.html) |
