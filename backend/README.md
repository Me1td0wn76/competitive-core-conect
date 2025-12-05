# Homestay Matching Backend

留学生とホストファミリーをマッチングするシステムのバックエンドAPI

## 技術スタック

- **Python 3.11+**
- **FastAPI** - 高速なWeb APIフレームワーク
- **SQLAlchemy** - ORM
- **MariaDB** - データベース
- **JWT** - 認証
- **LM Studio (gpt-oss-20b)** - AI会話機能

## セットアップ

### 1. 仮想環境の作成と有効化

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows PowerShell
```

### 2. 依存パッケージのインストール

```bash
pip install -r requirements.txt
```

### 3. 環境変数の設定

`.env.example`を`.env`にコピーして、必要な値を設定してください:

```bash
cp .env.example .env
```

`.env`ファイルを編集:
```
DATABASE_URL=mysql+pymysql://homestay:homestay_password@localhost:3306/homestay_db
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
LM_STUDIO_API_BASE=http://localhost:1234/v1
LM_STUDIO_MODEL=gpt-oss-20b
```

### 4. サーバーの起動

```bash
python main.py
```

または

```bash
uvicorn main:app --reload
```

サーバーは `http://localhost:8000` で起動します。

## API ドキュメント

サーバー起動後、以下のURLでインタラクティブなAPIドキュメントを確認できます:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API エンドポイント

### 認証 (`/api/auth`)

- `POST /api/auth/register` - 新規ユーザー登録
- `POST /api/auth/login` - ログイン
- `GET /api/auth/me` - 現在のユーザー情報取得

### MBTI診断 (`/api/mbti`)

- `GET /api/mbti/questions` - MBTI診断の質問一覧取得
- `POST /api/mbti/submit` - MBTI診断の回答を送信
- `GET /api/mbti/result` - MBTI診断結果取得

### ホスト (`/api/hosts`)

- `POST /api/hosts/profile` - ホストプロフィール作成
- `GET /api/hosts/profile/me` - 自分のプロフィール取得
- `PUT /api/hosts/profile` - プロフィール更新
- `GET /api/hosts/search` - ホスト検索
- `GET /api/hosts/{host_id}` - 特定のホスト情報取得

### マッチング (`/api/matching`)

- `POST /api/matching/create` - マッチング開始
- `GET /api/matching/my-matchings` - 自分のマッチング一覧
- `GET /api/matching/{matching_id}` - マッチング詳細
- `POST /api/matching/{matching_id}/complete` - マッチング完了
- `POST /api/matching/{matching_id}/apply` - ホームステイ申し込み

### チャット (`/api/chat`)

- `GET /api/chat/{matching_id}/messages` - チャット履歴取得
- `POST /api/chat/{matching_id}/send` - メッセージ送信（AI応答を含む)

## データベース構造

- **users** - ユーザー情報（学生・ホスト共通）
- **host_profiles** - ホストの詳細プロフィール
- **mbti_questions** - MBTI診断の質問
- **matchings** - マッチング情報
- **chat_messages** - チャット履歴

## 開発ノート

- JWT認証を使用しており、保護されたエンドポイントには`Authorization: Bearer <token>`ヘッダーが必要
- LM Studio (gpt-oss-20b) を使用してホストのAIペルソナを生成し、留学生との会話を実現
- ホストの詳細情報（性格、趣味、好きな食べ物など）をプロンプトに含めることで、よりパーソナライズされた会話が可能
- MariaDBを使用（Docker Composeで簡単にセットアップ可能）
