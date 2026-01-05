import subprocess
import webbrowser
import time
import os
import threading
from flask import Flask, send_from_directory

# 初始化 Flask 伺服器
app = Flask(__name__)
last_heartbeat = time.time()

# 讓 Flask 伺服目前資料夾的檔案 (HTML, CSS, JS, JSON)
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('.', path)

# 接收前端傳來的「我還活著」訊號
@app.route('/heartbeat', methods=['POST'])
def heartbeat():
    global last_heartbeat
    last_heartbeat = time.time()
    return "OK"

def monitor_heartbeat():
    """資工系常用的 Watchdog 邏輯：若 5 秒沒訊號就關機"""
    while True:
        time.sleep(1)
        # 如果最後一次訊號距離現在超過 5 秒
        if time.time() - last_heartbeat > 5:
            print("\n[系統訊息] 偵測到網頁已關閉，正在自動停止伺服器...")
            # os._exit(0) 會強制結束所有執行緒，包含 Flask 伺服器
            os._exit(0)

def main():
    print("=== 啟動週報自動化系統 ===")
    
    # 1. 執行 main.py (更新為上週一到週日邏輯)
    print("步驟 1: 正在抓取上週日曆資料並更新 data.json...")
    subprocess.run(["python", "main.py"])

    # 2. 啟動 Heartbeat 監控執行緒
    # daemon=True 表示主程式關閉時，這個背景工作也會隨之關閉
    monitor_thread = threading.Thread(target=monitor_heartbeat, daemon=True)
    monitor_thread.start()

    # 3. 自動開啟預設瀏覽器
    print("步驟 2: 啟動迷你伺服器並開啟網頁...")
    webbrowser.open("http://127.0.0.1:5000/")

    # 4. 運行伺服器 (這行會卡住主程式，直到 os._exit 被呼叫)
    # debug=False 避免開啟開發者偵錯模式，會跑得比較乾淨
    app.run(port=5000, debug=False, use_reloader=False)

if __name__ == "__main__":
    main()