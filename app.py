import tkinter as tk
from tkinter import ttk, messagebox
import os
import sys

def get_resource_path(relative_path):
    """获取资源的绝对路径，兼容打包后和开发环境"""
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

class MyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("我的 tkinter 应用")
        
        # 设置图标（开发时和打包后都有效）
        try:
            icon_path = get_resource_path("icon.ico")
            self.root.iconbitmap(icon_path)
        except:
            pass
        
        # 创建界面
        self.setup_ui()
    
    def setup_ui(self):
        # 加载背景图片
        try:
            bg_path = get_resource_path("images/bg.jpg")
            # 这里使用 PIL 加载图片，如果不需要可以注释
            # from PIL import Image, ImageTk
            # self.bg_image = ImageTk.PhotoImage(Image.open(bg_path))
        except:
            pass
        
        # 创建控件
        ttk.Label(self.root, text="欢迎使用 tkinter 应用").pack(pady=10)
        ttk.Button(self.root, text="点击我", command=self.on_click).pack(pady=5)
        ttk.Button(self.root, text="退出", command=self.root.quit).pack(pady=5)

    def on_click(self):
        messagebox.showinfo("提示", "按钮被点击了！")

if __name__ == "__main__":
    root = tk.Tk()
    app = MyApp(root)
    root.mainloop()

    