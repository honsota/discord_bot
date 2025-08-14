# Discord Bot

Python製のDiscordボットです。

## 機能

### 基本コマンド
- `!ping` - ボットの応答速度を確認
- `!hello` - 挨拶
- `!info` - ボットの情報を表示

### ユーティリティコマンド
- `!roll [dice]` - サイコロを振る（例: `!roll 2d6`）
- `!choose [選択肢...]` - 選択肢からランダムに選択
- `!user [ユーザー]` - ユーザー情報を表示
- `!server` - サーバー情報を表示

### 自動機能
- 新メンバー参加時の歓迎メッセージ
- メンバー退出時の通知
- 特定キーワードへのリアクション（おはよう、おやすみ、ありがとう）

## セットアップ

### 1. 必要なソフトウェア
- Python 3.8以上
- pip

### 2. インストール

```bash
# リポジトリをクローンまたはダウンロード
git clone <repository-url>
cd discord_bot

# 仮想環境を作成（推奨）
python3 -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate

# 依存関係をインストール
pip install -r requirements.txt
```

### 3. Discord Bot の作成

1. [Discord Developer Portal](https://discord.com/developers/applications) にアクセス
2. 「New Application」をクリックしてアプリケーションを作成
3. 左サイドバーの「Bot」をクリック
4. 「Add Bot」をクリック
5. トークンをコピー（後で使用）
6. 必要に応じてPrivileged Gateway Intentsを有効化:
   - Message Content Intent
   - Server Members Intent
   - Presence Intent

### 4. 環境設定

1. `.env.example`を`.env`にコピー
2. `.env`ファイルを編集してDiscordボットトークンを設定:

```env
DISCORD_TOKEN=your_bot_token_here
```

### 5. ボットを実行

```bash
python bot.py
```

### 6. ボットをサーバーに招待

1. Discord Developer Portalの「OAuth2」→「URL Generator」
2. Scopes: `bot`と`applications.commands`を選択
3. Bot Permissions: 必要な権限を選択
4. 生成されたURLでボットをサーバーに招待

## ファイル構成

```
discord_bot/
├── bot.py              # メインボットファイル
├── requirements.txt    # 依存関係
├── .env.example       # 環境変数テンプレート
├── .env              # 環境変数（作成必要）
├── .gitignore        # Git無視ファイル
└── cogs/             # 機能拡張
    ├── __init__.py
    ├── utils.py      # ユーティリティコマンド
    └── events.py     # イベントハンドラー
```

## 開発

新しい機能を追加する場合は、`cogs/`ディレクトリに新しいファイルを作成し、`bot.py`でロードしてください。

```python
# bot.py内でcogをロード
await bot.load_extension('cogs.your_new_cog')
```

## トラブルシューティング

### よくあるエラー

1. **DISCORD_TOKENが設定されていません**
   - `.env`ファイルが存在し、正しいトークンが設定されているか確認

2. **権限エラー**
   - ボットに必要な権限が付与されているか確認
   - Privileged Gateway Intentsが有効になっているか確認

3. **コマンドが反応しない**
   - プレフィックス（`!`）が正しいか確認
   - ボットがオンラインになっているか確認