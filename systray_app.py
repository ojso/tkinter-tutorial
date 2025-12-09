# systray_app.py - 系统托盘应用
import sys
import pystray
from PIL import Image
import threading
import time

def create_image():
    # 创建托盘图标
    image = Image.new('RGB', (64, 64), color='red')
    return image

def on_quit(icon, item):
    icon.stop()
    sys.exit()

def background_task():
    while True:
        print("后台任务运行中...")  # 这个输出不会显示
        time.sleep(10)

# 创建菜单
menu = pystray.Menu(
    pystray.MenuItem('退出', on_quit)
)

# 启动后台线程
thread = threading.Thread(target=background_task, daemon=True)
thread.start()

# 创建系统托盘图标
icon = pystray.Icon("my_app", create_image(), "我的应用", menu)
icon.run()