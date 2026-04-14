import tkinter as tk
from pynput import mouse

class MouseCoordinates:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("鼠标坐标查看器")
        self.root.geometry("300x100")
        self.root.resizable(False, False)
        
        # 创建标签显示坐标
        self.coord_label = tk.Label(self.root, text="鼠标坐标: (0, 0)", font=("Arial", 12))
        self.coord_label.pack(pady=20)
        
        # 创建说明标签
        self.info_label = tk.Label(self.root, text="移动鼠标查看坐标，点击鼠标复制坐标")
        self.info_label.pack()
        
        # 启动鼠标监听器
        self.listener = mouse.Listener(on_move=self.on_move, on_click=self.on_click)
        self.listener.start()
    
    def on_move(self, x, y):
        """鼠标移动时更新坐标"""
        self.coord_label.config(text=f"鼠标坐标: ({x}, {y})")
        self.root.update()
    
    def on_click(self, x, y, button, pressed):
        """鼠标点击时复制坐标到剪贴板"""
        if pressed:
            # 复制坐标到剪贴板
            coord_text = f"({x}, {y})"
            self.root.clipboard_clear()
            self.root.clipboard_append(coord_text)
            self.root.update()
            print(f"坐标已复制到剪贴板: {coord_text}")
    
    def run(self):
        """运行窗口"""
        try:
            self.root.mainloop()
        finally:
            self.listener.stop()

if __name__ == "__main__":
    app = MouseCoordinates()
    app.run()
