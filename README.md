# Homestay Matching System 🏠

留学生とホストファミリーをAIでマッチングするWebアプリケーション

## 概要

このシステムは、留学生が自分にぴったりのホームステイ先を見つけるためのプラットフォームです。MBTI診断とAI会話を通じて、相性の良いマッチングを実現します。

### 主な機能

1. **MBTI性格診断** - 留学生は最初にMBTI診断を受け、自分の性格タイプを把握
2. **AI会話** - ホストファミリーのAIと会話し、相性を確認
3. **マッチング** - 気に入ったホストに申し込み
4. **ホスト登録** - ホストは自分の情報を登録してAIを自動生成

## 技術スタック

### Backend
- **Python 3.11+**
- **FastAPI** - 高速APIフレームワーク
- **SQLAlchemy** - ORM
- **MariaDB** - データベース
- **LM Studio (gpt-oss-20b)** - AI会話機能
- **JWT** - 認証

### Frontend
- **Vue 3** - プログレッシブJavaScriptフレームワーク
- **TypeScript** - 型安全性
- **Vite** - 高速ビルドツール
- **TailwindCSS** - ユーティリティファーストCSS（緑系配色）
- **Pinia** - 状態管理
- **Axios** - HTTPクライアント

### インフラ
- **Docker** - コンテナ化
- **Docker Compose** - マルチコンテナ管理

## セットアップ

### 前提条件
- Docker & Docker Compose
- LM Studio（ローカルで実行）

### Docker Composeでの起動（推奨）

1. **LM Studioの起動**
   - LM Studioをローカルで起動
   - モデル `gpt-oss-20b` をロード
   - APIサーバーをポート1234で起動

2. **環境変数の設定**
```bash
# backend/.envファイルを作成
cp backend/.env.example backend/.env
# 必要に応じて設定を編集
```

3. **Docker Composeで全サービスを起動**
```bash
docker-compose up -d
```

4. **データベースの初期化**
```bash
# 初回のみ実行
docker-compose exec backend python -c "from database import Base, engine; Base.metadata.create_all(bind=engine)"
```

5. **アクセス**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

6. **停止**
```bash
docker-compose down
```

### 手動セットアップ（開発用）

```bash
# backendディレクトリに移動
cd backend

# 仮想環境を作成
python -m venv venv

# 仮想環境を有効化（Windows PowerShell）
.\venv\Scripts\Activate.ps1

# 依存パッケージをインストール
pip install -r requirements.txt

# 環境変数を設定
cp .env.example .env
# .envファイルを編集してOPENAI_API_KEYなどを設定

# サーバーを起動
python main.py
```

Backend APIは `http://localhost:8000` で起動します。
APIドキュメント: `http://localhost:8000/docs`

### Frontend セットアップ

#### Frontend

```bash
# frontendディレクトリに移動
cd frontend

# 依存パッケージをインストール
npm install

# 開発サーバーを起動
npm run dev
```

Frontendは `http://localhost:5173` で起動します。

## 使い方

### 留学生として利用する場合

1. **アカウント登録**
   - `/register` から学生として新規登録

2. **MBTI診断**
   - ログイン後、MBTI診断を受ける
   - 16の質問に答えて性格タイプを診断

3. **ホスト検索**
   - 場所や予算で絞り込み検索
   - 気になるホストを見つける

4. **AI会話**
   - ホストのAIと会話して相性を確認
   - 質問や相談をして、一緒に生活できそうか判断

5. **マッチング完了**
   - 気に入ったらマッチング完了ボタンをクリック

6. **申し込み**
   - 正式に申し込みをして完了

### ホストとして利用する場合

1. **アカウント登録**
   - `/register` からホストとして新規登録

2. **プロフィール登録**
   - 基本情報（場所、住所、料金など）を入力
   - 性格、好きな食べ物、趣味などを詳しく記入
   - ハウスルールを設定

3. **AI自動生成**
   - 入力した情報からAIが自動生成される
   - このAIが留学生と会話します

4. **マッチング管理**
   - 留学生からのマッチングリクエストを確認
   - チャット履歴を確認

## プロジェクト構造

```
competitive-core-conect/
├── backend/
│   ├── main.py              # FastAPIアプリケーションのエントリーポイント
│   ├── models.py            # データベースモデル
│   ├── schemas.py           # Pydanticスキーマ
│   ├── database.py          # データベース接続
│   ├── auth.py              # 認証ロジック
│   ├── config.py            # 設定管理
│   ├── requirements.txt     # Python依存パッケージ
│   └── routes/
│       ├── auth.py          # 認証API
│       ├── mbti.py          # MBTI診断API
│       ├── hosts.py         # ホスト管理API
│       ├── matching.py      # マッチングAPI
│       └── chat.py          # チャットAPI
│
└── frontend/
    ├── src/
    │   ├── main.ts          # アプリケーションエントリーポイント
    │   ├── App.vue          # ルートコンポーネント
    │   ├── api/             # API通信
    │   ├── stores/          # Pinia状態管理
    │   ├── router/          # Vue Router設定
    │   └── views/           # ページコンポーネント
    │       ├── Home.vue
    │       ├── Login.vue
    │       ├── Register.vue
    │       ├── MBTITest.vue
    │       ├── HostSearch.vue
    │       ├── Chat.vue
    │       ├── HostProfile.vue
    │       └── MyMatchings.vue
    ├── package.json
    └── tailwind.config.js
```

## API エンドポイント

### 認証
- `POST /api/auth/register` - 新規登録
- `POST /api/auth/login` - ログイン
- `GET /api/auth/me` - 現在のユーザー情報

### MBTI診断
- `GET /api/mbti/questions` - 質問一覧
- `POST /api/mbti/submit` - 回答送信
- `GET /api/mbti/result` - 診断結果

### ホスト
- `POST /api/hosts/profile` - プロフィール作成
- `GET /api/hosts/profile/me` - 自分のプロフィール
- `PUT /api/hosts/profile` - プロフィール更新
- `GET /api/hosts/search` - ホスト検索
- `GET /api/hosts/{host_id}` - ホスト詳細

### マッチング
- `POST /api/matching/create` - マッチング開始
- `GET /api/matching/my-matchings` - マッチング一覧
- `POST /api/matching/{id}/complete` - マッチング完了
- `POST /api/matching/{id}/apply` - 申し込み

### チャット
- `GET /api/chat/{matching_id}/messages` - メッセージ履歴
- `POST /api/chat/{matching_id}/send` - メッセージ送信

## デザインコンセプト

自然で落ち着いた緑を基調としたデザイン:
- クリーンでミニマルなレイアウト
- 自然な緑色の配色（プライマリカラー: グリーン系）
- 大きくて読みやすいフォント
- スムーズなアニメーション
- レスポンシブデザイン
- カード型のUI
- 絵文字不使用、SVGアイコン使用

## 開発ノート

### セキュリティ
- JWT認証でAPIを保護
- パスワードはbcryptでハッシュ化
- CORS設定済み

### AI機能
- LM Studio (gpt-oss-20b) を使用
- ホストの情報（性格、趣味、好きな食べ物など）から自動的にプロンプトを生成
- 会話履歴を保持してコンテキストを維持
- ローカルで実行されるため、プライバシー保護

### データベース
- MariaDB 11.2を使用
- Docker Composeで簡単にセットアップ
- SQLAlchemyによるORM

### Docker構成
- **db**: MariaDBコンテナ
- **backend**: FastAPI アプリケーション
- **frontend**: Vite開発サーバー
- **lmstudio**: LM Studio（外部で起動する場合はコメントアウト）

## ライセンス

MIT License

## 作成者

Homestay Matching Development Team
