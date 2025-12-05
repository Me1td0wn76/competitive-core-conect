# Homestay Matching System - Quick Start Guide

## LM Studioの準備

1. LM Studioをダウンロードしてインストール
2. モデル `gpt-oss-20b` をダウンロード
3. LM Studioを起動し、「Local Server」タブを開く
4. ポート1234でサーバーを起動

## Dockerでの起動

### 全サービスを起動
```powershell
docker-compose up -d
```

### ログを確認
```powershell
docker-compose logs -f
```

### データベース初期化（初回のみ）
```powershell
docker-compose exec backend python -c "from database import Base, engine; Base.metadata.create_all(bind=engine)"
```

### サービス停止
```powershell
docker-compose down
```

### データベースも削除して完全にクリーンアップ
```powershell
docker-compose down -v
```

## アクセスURL

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- MariaDB: localhost:3306

## トラブルシューティング

### ポートが既に使用されている
```powershell
# ポートを確認
netstat -ano | findstr :5173
netstat -ano | findstr :8000
netstat -ano | findstr :3306

# プロセスを停止
Stop-Process -Id <PID>
```

### LM Studioに接続できない
- LM Studioが起動しているか確認
- ポート1234が開いているか確認
- `docker-compose.yml`の`LM_STUDIO_API_BASE`設定を確認

### データベース接続エラー
```powershell
# MariaDBコンテナの状態を確認
docker-compose ps

# MariaDBのログを確認
docker-compose logs db

# データベースに直接接続してテスト
docker-compose exec db mysql -u homestay -phomestay_password homestay_db
```

### Frontendのビルドエラー
```powershell
# node_modulesを再インストール
cd frontend
Remove-Item -Recurse -Force node_modules
npm install
```

## 開発モード

### Backendのみ起動
```powershell
cd backend
.\venv\Scripts\Activate.ps1
python main.py
```

### Frontendのみ起動
```powershell
cd frontend
npm run dev
```

## 本番環境への移行

1. `.env`ファイルの`SECRET_KEY`を変更
2. データベースのパスワードを変更
3. `docker-compose.yml`の環境変数を更新
4. `--reload`オプションを削除してビルド
