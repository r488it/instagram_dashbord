# Instagram Analytics Dashboard

Instagram Graph APIを使用した美しいインサイトダッシュボード。投稿のパフォーマンスを追跡し、エンゲージメントを分析します。

## 機能

- 📊 リアルタイムInstagramデータ同期
- 💖 いいね数、コメント数、再生数の追跡
- 📈 エンゲージメントのタイムライン可視化
- 🎨 メディアタイプ別の分布グラフ
- 🏆 トップパフォーマンス投稿の表示
- 💅 モダンでレスポンシブなUI

## 技術スタック

### バックエンド
- **FastAPI** - 高速なPython Webフレームワーク
- **SQLAlchemy** - ORM（Object-Relational Mapping）
- **SQLite** - データベース
- **Instagram Graph API** - データ取得

### フロントエンド
- **React** - UIライブラリ
- **Vite** - 高速ビルドツール
- **Recharts** - データ可視化ライブラリ
- **Lucide React** - アイコンライブラリ

## セットアップ

### 前提条件

- Python 3.8以上
- Node.js 16以上
- Instagramビジネスアカウント
- Facebook Developer App

### Instagram Graph API設定

1. [Facebook Developers](https://developers.facebook.com/)にアクセス
2. アプリを作成
3. Instagram Graph APIを有効化
4. アクセストークンを取得
5. InstagramビジネスアカウントIDを取得

### バックエンドのセットアップ

```bash
# バックエンドディレクトリに移動
cd backend

# 仮想環境の作成（推奨）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 依存関係のインストール
pip install -r requirements.txt

# 環境変数の設定
cp .env.example .env
# .envファイルを編集してAPIトークンとユーザーIDを設定

# サーバーの起動
python -m uvicorn app.main:app --reload
```

バックエンドは http://localhost:8000 で起動します。

API ドキュメント: http://localhost:8000/docs

### フロントエンドのセットアップ

```bash
# フロントエンドディレクトリに移動
cd frontend

# 依存関係のインストール
npm install

# 開発サーバーの起動
npm run dev
```

フロントエンドは http://localhost:5173 で起動します。

## 使い方

1. バックエンドとフロントエンドを起動
2. ブラウザで http://localhost:5173 を開く
3. 「Sync Instagram Data」ボタンをクリックしてデータを同期
4. ダッシュボードでインサイトを確認

## API エンドポイント

### Instagram データ

- `GET /api/instagram/sync` - Instagram APIからデータを同期
- `GET /api/instagram/posts` - 投稿一覧を取得
- `GET /api/instagram/analytics` - 分析サマリーを取得
- `GET /api/instagram/comments/{post_id}` - 投稿のコメントを取得
- `GET /api/instagram/engagement-timeline` - エンゲージメントのタイムラインを取得

## プロジェクト構造

```
instagram_dashbord/
├── backend/
│   ├── app/
│   │   ├── api/           # APIエンドポイント
│   │   ├── models/        # データモデル
│   │   ├── services/      # ビジネスロジック
│   │   ├── core/          # 設定
│   │   └── main.py        # FastAPIアプリ
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/    # Reactコンポーネント
│   │   ├── services/      # APIクライアント
│   │   ├── styles/        # CSS
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 環境変数

### バックエンド (.env)

```env
INSTAGRAM_ACCESS_TOKEN=your_access_token_here
INSTAGRAM_USER_ID=your_instagram_business_account_id_here
API_HOST=0.0.0.0
API_PORT=8000
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
DATABASE_URL=sqlite+aiosqlite:///./instagram_data.db
```

## トラブルシューティング

### データが同期されない

- Instagram Graph APIのアクセストークンが有効か確認
- アクセストークンの権限（`instagram_basic`, `instagram_manage_insights`）を確認
- アカウントがビジネスアカウントまたはクリエイターアカウントか確認

### CORS エラー

- バックエンドの `.env` で `CORS_ORIGINS` が正しく設定されているか確認
- フロントエンドのURLが CORS_ORIGINS に含まれているか確認

### データベースエラー

- `instagram_data.db` ファイルの権限を確認
- データベースを削除して再起動（データは失われます）

## 開発

### バックエンドのテスト

```bash
cd backend
python -m pytest
```

### フロントエンドのビルド

```bash
cd frontend
npm run build
```

## ライセンス

MIT License

## 貢献

プルリクエストを歓迎します！

## サポート

問題が発生した場合は、GitHubのIssuesで報告してください。
