# Daily AI Papers (`daily-ai-papers`)

毎朝 **07:30 JST** に国内外の最新AI研究論文を自動収集し、**統合インパクトスコア順 × 6分野別** で約15本をダイジェスト化するリポジトリです。

## 特徴
- **ハイブリッド収集（Python 3.12 標準ライブラリのみ）**:
  - **OpenAlex API**: 査読済み高IFジャーナル（Nature / Science / TPAMI 等）の新着AI論文と `2yr_mean_citedness`（IF相当値）を自動取得
  - **Hugging Face Daily Papers API**: コミュニティ注目の最新AIプレプリント（Upvotes / GitHub Stars / AI要約）を取得
  - **arXiv API**: `cs.AI`, `cs.LG`, `cs.CL`, `cs.CV`, `cs.RO` の最新論文を補完収集
- **透明な統合インパクトスコア（0〜100）**:
  - OpenAlex ジャーナルIF相当値（最大45点）＋ HF Upvotes / GitHub Stars（最大35点）＋ トップ学会・研究機関・被引用・複数ソース一致ボーナス（最大20点）
  - 各論文に「インパクト根拠」を明記
- **6分野自動分類**:
  1. 🧠 LLM・推論・基盤モデル
  2. 🤖 AIエージェント・コーディング・ツール活用
  3. 🎨 マルチモーダル・画像・動画・音声
  4. ⚡ 推論最適化・ハードウェア・効率計算
  5. 🔬 ロボティクス・科学AI・実世界応用
  6. 🛡️ 安全性・アライメント・評価・社会影響
- **出力と保存**:
  - 冒頭に **総合インパクト TOP 3 ハイライト**、続けて **6分野ごとのインパクト順一覧**（計15本前後）
  - GitHub Actions 成果物（`daily-ai-papers-report`）の保存に加え、`reports/YYYY-MM-DD.md` および `reports/latest.md` へ日次コミット蓄積
  - 任意で GitHub Secrets に `GEMINI_API_KEY` または `OPENAI_API_KEY` を設定すると、自動日本語タイトル・要約生成にも対応

## ローカル実行
```bash
python3 daily_ai_papers.py --max-items 15 --reports-dir reports
```

## テスト実行
```bash
python3 -m unittest discover -s tests
```
