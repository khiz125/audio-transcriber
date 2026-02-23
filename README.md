# Audio Caption Tool

GPU対応 faster-whisper (large-v2) を使用した、音声ファイルから自動で文字起こし・字幕生成を行うツールです。  
CLI・API・Docker対応で、LPサイトや動画編集向けの字幕生成に活用できます。

---

## 🔹 概要

- **文字起こしモデル**: faster-whisper large-v2
- **言語**: 日本語・英語対応（自動判別可能）
- **GPU対応**: RTX 4060 以上で高速処理
- **機能**
  - CLI でローカル文字起こし
  - API 経由で音声アップロード → JSON/VTT 出力
  - Docker 化で環境構築を簡単に
- **将来の拡張**
  - WhisperX 統合による単語レベルタイムスタンプ
  - 話者分離 / 多言語対応
  - LP・動画サイトへの自動字幕連携

---

## 🔹 ディレクトリ構成（初期）

```text
audio-transcriber/
├── app/                 # FastAPI アプリケーション
│   ├── api/
│   ├── core/
│   ├── services/        # Whisperロジック
│   └── main.py
├── cli/                 # CLI 用コード
├── docker/
├── tests/
├── .gitignore
├── pyproject.toml
├── Dockerfile
├── docker-compose.yml
└── README.md
```
