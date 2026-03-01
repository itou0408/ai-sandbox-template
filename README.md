# 🛡️ AI Sandbox Template

Antigravity / Gemini CLI などの自動化 AI エージェントを **WSL2 + Docker** 上で安全に実行するためのサンドボックス環境テンプレートです。

## アーキテクチャ

```
Windows 11 (ブラウザ)
  │
  │ http://ai.localhost:8080
  │ http://dash.localhost:8080
  │ http://traefik.localhost:8080
  │
  ▼ port 8080
┌─────────────────── WSL2 ───────────────────┐
│  ┌─── Docker Compose ──────────────────┐   │
│  │                                      │   │
│  │  ┌──────────┐   ┌──────────────┐    │   │
│  │  │ Traefik  │──▶│  ai-dev      │    │   │
│  │  │ :80      │   │  :3000       │    │   │
│  │  │          │──▶│──────────────│    │   │
│  │  │          │   │  dashboard   │    │   │
│  │  │          │──▶│  :8000       │    │   │
│  │  └──────────┘   └──────────────┘    │   │
│  │                  ┌──────────────┐    │   │
│  │                  │ gemini-cli   │    │   │
│  │                  │ (CLI only)   │    │   │
│  │                  └──────────────┘    │   │
│  └──────────────────────────────────────┘   │
│  ~/docker/ai-sandbox/                       │
└─────────────────────────────────────────────┘
```

## 前提条件

- **Windows 11** + **WSL2** (Ubuntu 22.04+)
- **Docker Engine** (WSL2 内) または **Docker Desktop**
- **Git**

## クイックスタート

### 1. リポジトリのクローン

```bash
# WSL 内で実行
cd ~/docker
git clone https://github.com/<your-username>/ai-sandbox-template.git ai-sandbox
cd ai-sandbox
```

### 2. 環境変数の設定

```bash
cp .env.example .env
# 必要に応じて .env を編集
```

### 3. Windows hosts ファイルの設定

**管理者権限**で `C:\Windows\System32\drivers\etc\hosts` に以下を追加:

```
127.0.0.1   ai.localhost
127.0.0.1   dash.localhost
127.0.0.1   traefik.localhost
```

> **Note:** `.localhost` ドメインは多くのブラウザで自動的に `127.0.0.1` に解決されます。動作しない場合のみ手動設定してください。

### 4. サービスの起動

```bash
docker compose up -d
```

### 5. アクセス

| サービス | URL | 用途 |
|---------|-----|------|
| AI Dev Container | http://ai.localhost:8080 | AI エージェント開発環境 |
| Dashboard | http://dash.localhost:8080 | ステータスダッシュボード |
| Traefik Dashboard | http://traefik.localhost:8080 | リバースプロキシ管理画面 |

## サービス詳細

### 🔀 Traefik (リバースプロキシ)

- Windows からは **ポート 8080 のみ** を公開
- サブドメインベースでルーティング
- Docker ラベルによる自動サービス検出

### 🤖 AI Dev Container

- DevContainer 対応（VSCode から直接接続可能）
- Python 3 / Node.js (LTS) / Git / ripgrep 等プリインストール
- 非 root ユーザー (`vscode`) で実行

```bash
# コンテナに接続
docker exec -it sandbox-ai-dev bash
```

### 💎 Gemini CLI

- Web 公開なし（CLI 専用）

```bash
# コンテナに接続して Gemini CLI を起動
docker exec -it sandbox-gemini-cli bash
gemini
```

### 📊 Dashboard

- FastAPI ベースのステータスダッシュボード
- http://dash.localhost:8080 でアクセス

## DevContainer で使う

VSCode で DevContainer として開く場合:

1. VSCode で `ai-sandbox` フォルダを開く
2. コマンドパレット → `Dev Containers: Reopen in Container`
3. `ai-dev` コンテナ内で開発を開始

## セキュリティポリシー

| 項目 | 設定 |
|------|------|
| ファイルサーバアクセス | ❌ ブロック（SMB/CIFS クライアント未搭載） |
| Windows ドライブマウント | ❌ 未設定（`/mnt/c` アクセス不可） |
| Web 検索 / HTTP(S) | ✅ 許可 |
| GitHub / Azure API | ✅ 許可 |
| ホスト公開ポート | 1 つのみ（8080） |
| コンテナ権限 | 非 root、`no-new-privileges` |

## カスタマイズ

### Web アプリの追加

`docker-compose.yml` に新しいサービスを追加し、Traefik ラベルを設定:

```yaml
  my-app:
    build: ./apps/my-app
    labels:
      - "traefik.enable=true"
      - "traefik.http.routers.my-app.rule=Host(`myapp.localhost`)"
      - "traefik.http.routers.my-app.entrypoints=web"
      - "traefik.http.services.my-app.loadbalancer.server.port=3000"
    networks:
      - webfront
```

### ツールの追加

`dockerfiles/ai-dev.Dockerfile` を編集して必要なツールを追加してください。

## ライセンス

MIT License
