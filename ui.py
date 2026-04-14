import tkinter as tk
from tkinter import ttk
from config import config
from main import Dota2Automation
import threading

class Dota2AutomationUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("DOTA2 自动化脚本")
        self.root.geometry("400x300")
        
        self.automation = Dota2Automation()
        self.running = False
        self.thread = None
        self.coord_process = None
        
        # 设置窗口关闭事件处理
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        
        self.create_widgets()
    
    def create_widgets(self):
        # 创建游戏模式选择
        mode_frame = ttk.LabelFrame(self.root, text="游戏模式")
        mode_frame.pack(pady=10, padx=10, fill=tk.X)
        
        ttk.Label(mode_frame, text="选择模式：").pack(side=tk.LEFT, padx=5)
        
        # 游戏模式的显示值列表
        self.mode_values = list(config.GAME_MODES.values())
        # 默认模式的显示值
        default_mode_value = config.DEFAULT_GAME_MODE
        
        self.mode_var = tk.StringVar(value=default_mode_value)
        mode_combo = ttk.Combobox(mode_frame, textvariable=self.mode_var, state="readonly")
        mode_combo['values'] = self.mode_values
        mode_combo.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        # 绑定模式变化事件
        mode_combo.bind("<<ComboboxSelected>>", self.on_mode_change)
        
        # 创建关卡选择
        self.level_frame = ttk.LabelFrame(self.root, text="关卡选择")
        self.level_frame.pack(pady=10, padx=10, fill=tk.X)
        
        ttk.Label(self.level_frame, text="选择关卡：").pack(side=tk.LEFT, padx=5)
        
        # 游戏关卡的显示值列表
        self.level_values = []
        
        self.level_var = tk.StringVar(value=str(config.DEFAULT_LEVEL))
        self.level_combo = ttk.Combobox(self.level_frame, textvariable=self.level_var, state="readonly")
        self.level_combo.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # 初始化关卡列表
        self.update_levels()
        
        # 创建游戏难度选择
        difficulty_frame = ttk.LabelFrame(self.root, text="游戏难度")
        difficulty_frame.pack(pady=10, padx=10, fill=tk.X)
        
        ttk.Label(difficulty_frame, text="选择难度：").pack(side=tk.LEFT, padx=5)
        
        # 游戏难度的显示值列表
        self.difficulty_values = list(config.GAME_DIFFICULTY.values())
        # 默认难度的显示值
        default_difficulty_value = config.GAME_DIFFICULTY[config.DEFAULT_GAME_DIFFICULTY]
        
        self.difficulty_var = tk.StringVar(value=default_difficulty_value)
        difficulty_combo = ttk.Combobox(difficulty_frame, textvariable=self.difficulty_var, state="readonly")
        difficulty_combo['values'] = self.difficulty_values
        difficulty_combo.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # 创建按钮框架
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=20, padx=10, fill=tk.X)
        
        # 开始按钮
        self.start_button = ttk.Button(button_frame, text="开始", command=self.start_automation)
        self.start_button.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # 结束按钮
        self.stop_button = ttk.Button(button_frame, text="结束", command=self.stop_automation, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # 坐标查看器按钮
        self.coord_button = ttk.Button(button_frame, text="打开坐标查看器", command=self.open_coordinate_viewer)
        self.coord_button.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        
        # 状态标签
        self.status_var = tk.StringVar(value="就绪")
        status_label = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_label.pack(pady=10, padx=10, fill=tk.X)
    
    def start_automation(self):
        """开始自动化"""
        if not self.running:
            self.running = True
            self.start_button.config(state=tk.DISABLED)
            self.stop_button.config(state=tk.NORMAL)
            self.status_var.set("运行中...")
            
            # 获取选择的游戏模式、难度和关卡
            selected_mode = self.mode_var.get()
            selected_difficulty_text = self.difficulty_var.get()
            selected_level_text = self.level_var.get()
            
            # 从显示值获取难度键值
            selected_difficulty = None
            for key, value in config.GAME_DIFFICULTY.items():
                if value == selected_difficulty_text:
                    selected_difficulty = key
                    break
            
            # 获取关卡值
            selected_level = None
            if selected_level_text:
                selected_level = int(selected_level_text)
            
            print(f"开始自动化，游戏模式：{selected_mode}，难度：{selected_difficulty} ({selected_difficulty_text})，关卡：{selected_level}")
            
            # 设置游戏模式、难度和关卡
            self.automation.set_game_settings(selected_mode, selected_difficulty, selected_level)
            
            # 直接在主线程中运行自动化（避免线程安全问题）
            self.run_automation()
    
    def stop_automation(self):
        """停止自动化"""
        if self.running:
            self.running = False
            self.automation.stop()
            self.start_button.config(state=tk.NORMAL)
            self.stop_button.config(state=tk.DISABLED)
            self.status_var.set("已停止")
            print("自动化已停止")
    
    def run_automation(self):
        """运行自动化"""
        try:
            print("开始初始化自动化...")
            # 初始化
            if not self.automation.initialize():
                self.status_var.set("初始化失败")
                self.start_button.config(state=tk.NORMAL)
                self.stop_button.config(state=tk.DISABLED)
                print("初始化失败")
                return
            
            print("初始化成功，开始运行自动化...")
            # 运行（在主线程中）
            self.automation.run(is_main_thread=True)
        except Exception as e:
            print(f"自动化运行出错: {e}")
            import traceback
            traceback.print_exc()
        finally:
            if self.running:
                self.running = False
                self.start_button.config(state=tk.NORMAL)
                self.stop_button.config(state=tk.DISABLED)
                self.status_var.set("已停止")
                print("自动化已停止")
    
    def update_levels(self):
        """根据当前选择的游戏模式更新关卡选择"""
        # 获取当前选择的游戏模式
        selected_mode = self.mode_var.get()
        
        # 获取对应模式的关卡列表
        if selected_mode in config.GAME_LEVELS:
            levels = config.GAME_LEVELS[selected_mode]
        else:
            levels = []
        
        # 更新关卡值列表
        self.level_values = [str(level) for level in levels]
        
        # 更新关卡选择框
        self.level_combo['values'] = self.level_values
        
        # 如果有关卡，设置默认值为第一关；否则禁用选择框
        if self.level_values:
            self.level_var.set(self.level_values[0])
            self.level_combo.config(state="readonly")
        else:
            self.level_var.set("")
            self.level_combo.config(state="disabled")
    
    def on_mode_change(self, event):
        """游戏模式变化事件处理"""
        self.update_levels()
    
    def open_coordinate_viewer(self):
        """打开鼠标坐标查看器"""
        import subprocess
        import sys
        self.coord_process = subprocess.Popen([sys.executable, "mouse_coordinates.py"])
    
    def on_close(self):
        """窗口关闭事件处理"""
        # 停止自动化
        if self.running:
            self.stop_automation()
        
        # 关闭坐标查看器进程
        if self.coord_process:
            try:
                self.coord_process.terminate()
                self.coord_process.wait(timeout=2)
            except:
                pass
        
        # 销毁窗口
        self.root.destroy()
    
    def run(self):
        """运行界面"""
        self.root.mainloop()

if __name__ == "__main__":
    ui = Dota2AutomationUI()
    ui.run()
