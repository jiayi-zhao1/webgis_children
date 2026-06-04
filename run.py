# ────────────────────────────────────────────────────────────
# 文件: run.py
# 启动入口
# ────────────────────────────────────────────────────────────
from app import create_app

app = create_app()

if __name__ == '__main__':
    # debug=True 仅用于开发环境，生产环境用 gunicorn 启动
    app.run(host='0.0.0.0', port=5000, debug=True)