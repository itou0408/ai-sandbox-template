"""
AI Sandbox Dashboard
=====================
サンドボックス環境のステータスを表示するダッシュボード
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import subprocess
import os
from datetime import datetime

app = FastAPI(
    title="AI Sandbox Dashboard",
    description="AI Sandbox 環境ステータスダッシュボード",
    version="1.0.0",
)


@app.get("/", response_class=HTMLResponse)
async def dashboard():
    """メインダッシュボード"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    hostname = os.environ.get("HOSTNAME", "unknown")
    tz = os.environ.get("TZ", "UTC")

    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI Sandbox Dashboard</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: linear-gradient(135deg, #0f0c29 0%, #1a1a3e 50%, #24243e 100%);
            color: #e0e0e0;
            min-height: 100vh;
            padding: 2rem;
        }}

        .header {{
            text-align: center;
            margin-bottom: 3rem;
        }}

        .header h1 {{
            font-size: 2.5rem;
            font-weight: 700;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 0.5rem;
        }}

        .header p {{
            color: #8b8ba7;
            font-size: 1rem;
        }}

        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 1.5rem;
            max-width: 1200px;
            margin: 0 auto;
        }}

        .card {{
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 16px;
            padding: 1.8rem;
            transition: all 0.3s ease;
        }}

        .card:hover {{
            transform: translateY(-4px);
            border-color: rgba(102, 126, 234, 0.3);
            box-shadow: 0 8px 32px rgba(102, 126, 234, 0.15);
        }}

        .card-header {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
            margin-bottom: 1.2rem;
        }}

        .card-icon {{
            width: 40px;
            height: 40px;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.3rem;
        }}

        .card-icon.proxy {{ background: linear-gradient(135deg, #667eea, #764ba2); }}
        .card-icon.ai {{ background: linear-gradient(135deg, #f093fb, #f5576c); }}
        .card-icon.cli {{ background: linear-gradient(135deg, #4facfe, #00f2fe); }}
        .card-icon.info {{ background: linear-gradient(135deg, #43e97b, #38f9d7); }}

        .card h3 {{
            font-size: 1.1rem;
            font-weight: 600;
            color: #fff;
        }}

        .status {{
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 500;
            background: rgba(67, 233, 123, 0.1);
            color: #43e97b;
            margin-bottom: 1rem;
        }}

        .status::before {{
            content: '';
            width: 8px;
            height: 8px;
            border-radius: 50%;
            background: #43e97b;
            animation: pulse 2s infinite;
        }}

        @keyframes pulse {{
            0%, 100% {{ opacity: 1; }}
            50% {{ opacity: 0.4; }}
        }}

        .info-row {{
            display: flex;
            justify-content: space-between;
            padding: 0.6rem 0;
            border-bottom: 1px solid rgba(255, 255, 255, 0.05);
            font-size: 0.9rem;
        }}

        .info-row:last-child {{
            border-bottom: none;
        }}

        .info-label {{
            color: #8b8ba7;
        }}

        .info-value {{
            color: #c9c9e0;
            font-weight: 500;
        }}

        .footer {{
            text-align: center;
            margin-top: 3rem;
            color: #5a5a7a;
            font-size: 0.85rem;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🛡️ AI Sandbox Dashboard</h1>
        <p>安全な AI エージェント実行環境</p>
    </div>

    <div class="grid">
        <div class="card">
            <div class="card-header">
                <div class="card-icon proxy">🔀</div>
                <h3>Traefik Proxy</h3>
            </div>
            <div class="status">Running</div>
            <div class="info-row">
                <span class="info-label">エントリポイント</span>
                <span class="info-value">:80 (→ host:8080)</span>
            </div>
            <div class="info-row">
                <span class="info-label">ダッシュボード</span>
                <span class="info-value">traefik.localhost</span>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <div class="card-icon ai">🤖</div>
                <h3>AI Dev Container</h3>
            </div>
            <div class="status">Running</div>
            <div class="info-row">
                <span class="info-label">ホスト</span>
                <span class="info-value">ai.localhost</span>
            </div>
            <div class="info-row">
                <span class="info-label">ワークスペース</span>
                <span class="info-value">/workspace</span>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <div class="card-icon cli">💎</div>
                <h3>Gemini CLI</h3>
            </div>
            <div class="status">Running</div>
            <div class="info-row">
                <span class="info-label">モード</span>
                <span class="info-value">CLI専用（Web公開なし）</span>
            </div>
            <div class="info-row">
                <span class="info-label">作業DIR</span>
                <span class="info-value">/work</span>
            </div>
        </div>

        <div class="card">
            <div class="card-header">
                <div class="card-icon info">ℹ️</div>
                <h3>環境情報</h3>
            </div>
            <div class="info-row">
                <span class="info-label">ホスト名</span>
                <span class="info-value">{hostname}</span>
            </div>
            <div class="info-row">
                <span class="info-label">タイムゾーン</span>
                <span class="info-value">{tz}</span>
            </div>
            <div class="info-row">
                <span class="info-label">更新時刻</span>
                <span class="info-value">{now}</span>
            </div>
        </div>
    </div>

    <div class="footer">
        AI Sandbox Template &mdash; Secure Environment for AI Agents
    </div>
</body>
</html>"""
    return HTMLResponse(content=html)


@app.get("/health")
async def health():
    """ヘルスチェックエンドポイント"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "ai-sandbox-dashboard",
    }
