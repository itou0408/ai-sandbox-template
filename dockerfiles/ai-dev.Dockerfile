# AI 開発コンテナ (Antigravity / DevContainer 対応)
# ============================================================
FROM mcr.microsoft.com/devcontainers/base:ubuntu

# タイムゾーン設定（対話的プロンプトを回避）
ENV DEBIAN_FRONTEND=noninteractive
ENV TZ=Asia/Tokyo

# 基本ツールのインストール
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    wget \
    jq \
    ripgrep \
    fd-find \
    tree \
    htop \
    python3 \
    python3-pip \
    python3-venv \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Node.js (LTS) のインストール
RUN curl -fsSL https://deb.nodesource.com/setup_lts.x | bash - \
    && apt-get install -y nodejs \
    && rm -rf /var/lib/apt/lists/*

# セキュリティ: SMB/CIFS クライアントが入っていないことを確認
# （ファイルサーバへのアクセスを防止）
RUN apt-get purge -y smbclient cifs-utils 2>/dev/null || true

# 非rootユーザー (vscode) で実行
USER vscode
WORKDIR /workspace

# Python 仮想環境のセットアップ
RUN python3 -m venv /home/vscode/.venv
ENV PATH="/home/vscode/.venv/bin:$PATH"

# よく使う Python パッケージのプリインストール
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn[standard] \
    httpx \
    pydantic

# デフォルトシェル
CMD ["bash"]
