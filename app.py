from flask import Flask, send_from_directory, render_template_string
import os

app = Flask(__name__)
APP_DIR = os.path.dirname(os.path.abspath(__file__))

# 页面标题映射
PAGES = {
    'noise': {'title': '芯片电流噪声计算器', 'file': 'noise.html', 'icon': '🔌'},
    'acoustic': {'title': '声学参数自动计算器', 'file': 'acoustic.html', 'icon': '🔊'},
    'timer': {'title': '硬件定时器定时时间计算器', 'file': 'timer.html', 'icon': '⏱️'},
    'signal': {'title': '换能器信号分析Web上位机', 'file': 'signal.html', 'icon': '📡'},
}

# 导航页模板
NAV_TEMPLATE = '''<!DOCTYPE html>
<html lang="zh">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LDY工具箱</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%); min-height: 100vh; padding: 40px 20px; color: #fff; }
        .container { max-width: 900px; margin: 0 auto; }
        h1 { text-align: center; font-size: 2.5rem; margin-bottom: 10px; }
        .subtitle { text-align: center; color: #888; margin-bottom: 50px; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px; }
        .card { background: rgba(255,255,255,0.05); border-radius: 16px; padding: 30px; text-decoration: none; color: #fff; transition: all 0.3s; border: 1px solid rgba(255,255,255,0.1); }
        .card:hover { background: rgba(255,255,255,0.1); transform: translateY(-5px); box-shadow: 0 20px 40px rgba(0,0,0,0.3); }
        .card-icon { font-size: 3rem; margin-bottom: 15px; display: block; }
        .card h2 { font-size: 1.3rem; margin-bottom: 10px; }
        .card p { color: #aaa; font-size: 0.95rem; line-height: 1.5; }
        .card-btn { display: inline-block; margin-top: 15px; padding: 8px 20px; background: #4A90D9; border-radius: 20px; font-size: 0.9rem; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🔧 LDY工具箱</h1>
        <p class="subtitle">硬件工程师专用工具集</p>
        <div class="grid">
            <a href="/noise" class="card">
                <span class="card-icon">🔌</span>
                <h2>芯片电流噪声计算器</h2>
                <p>计算芯片的电流噪声特性，适用于硬件电路设计分析</p>
                <span class="card-btn">打开 →</span>
            </a>
            <a href="/acoustic" class="card">
                <span class="card-icon">🔊</span>
                <h2>声学参数自动计算器</h2>
                <p>自动计算声学相关的核心参数，提高设计效率</p>
                <span class="card-btn">打开 →</span>
            </a>
            <a href="/timer" class="card">
                <span class="card-icon">⏱️</span>
                <h2>硬件定时器计算器</h2>
                <p>计算硬件定时器的定时时间，支持多种定时模式</p>
                <span class="card-btn">打开 →</span>
            </a>
            <a href="/signal" class="card">
                <span class="card-icon">📡</span>
                <h2>换能器信号分析</h2>
                <p>36通道换能器信号分析Web上位机，支持数据可视化</p>
                <span class="card-btn">打开 →</span>
            </a>
        </div>
    </div>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(NAV_TEMPLATE)

@app.route('/<page>')
def tool_page(page):
    if page not in PAGES:
        return "页面不存在", 404
    info = PAGES[page]
    return send_from_directory(APP_DIR, info['file'])

@app.route('/background.jpg')
def background():
    return send_from_directory(APP_DIR, 'background.jpg')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
