import sys
import win32gui
import logging
import threading
try:
    from pynput import keyboard as pynput_keyboard
except ImportError:
    pynput_keyboard = None

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dota2_automation.log', mode='w', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

from config import config
from modules.game_settings_manager import GameSettingsManager
from modules.main_loop import MainLoop
from modules.window_manager import window_manager

class Dota2Automation:
    def __init__(self):
        self.running = False
        self.game_mode = config.DEFAULT_GAME_MODE
        self.game_difficulty = config.DEFAULT_GAME_DIFFICULTY
        self.game_level = config.DEFAULT_LEVEL
        
        # 初始化各模块
        self.game_settings_manager = GameSettingsManager(
            self.game_mode, 
            self.game_difficulty, 
            self.game_level
        )
        self.main_loop = MainLoop(self.game_settings_manager)
    
    def set_game_settings(self, game_mode, game_difficulty, game_level=None):
        """设置游戏模式、难度和关卡"""
        self.game_mode = game_mode
        self.game_difficulty = game_difficulty
        if game_level is not None:
            self.game_level = game_level
        
        # 更新游戏设置管理器
        self.game_settings_manager = GameSettingsManager(
            self.game_mode, 
            self.game_difficulty, 
            self.game_level
        )
        self.main_loop = MainLoop(self.game_settings_manager)
        
        logger.info(f"游戏设置已更新: 模式={game_mode}, 难度={game_difficulty}, 关卡={game_level}")
    
    def set_ready_region(self, region):
        """设置ready状态的识别区域
        
        Args:
            region: 识别区域 (x1, y1, x2, y2)
        """
        self.ready_region = region
        # 更新主循环中的ready_region
        self.main_loop.ready_region = region
        logger.info(f"Ready状态识别区域已更新: {region}")
    
    def set_loading_region(self, region):
        """设置loading状态的识别区域
        
        Args:
            region: 识别区域 (x1, y1, x2, y2)
        """
        self.loading_region = region
        # 更新主循环中的loading_region
        self.main_loop.loading_region = region
        logger.info(f"Loading状态识别区域已更新: {region}")
    
    def set_game_region(self, region):
        """设置game状态的识别区域
        
        Args:
            region: 识别区域 (x1, y1, x2, y2)
        """
        self.game_region = region
        # 更新主循环中的game_region
        self.main_loop.game_region = region
        logger.info(f"Game状态识别区域已更新: {region}")
    
    def set_ended_region(self, region):
        """设置ended状态的识别区域
        
        Args:
            region: 识别区域 (x1, y1, x2, y2)
        """
        self.ended_region = region
        # 更新主循环中的ended_region
        self.main_loop.ended_region = region
        logger.info(f"Ended状态识别区域已更新: {region}")
    
    def select_game_settings(self):
        """选择游戏模式、关卡和难度"""
        self.game_settings_manager.select_game_settings()
    
    def initialize(self):
        """初始化"""
        logger.info("正在初始化 DOTA2 自动化脚本...")
        
        # 查找 DOTA2 窗口
        if not window_manager.find_dota2_window():
            logger.error("错误: 未找到 DOTA2 窗口")
            return False
        
        # 获取窗口标题
        if window_manager.hwnd:
            window_title = win32gui.GetWindowText(window_manager.hwnd)
            logger.info(f"找到 DOTA2 窗口: {window_title}")
        else:
            logger.info("找到 DOTA2 窗口")
        
        # 设置窗口焦点
        if not window_manager.set_window_focus():
            logger.error("错误: 无法设置窗口焦点")
            return False
        
        logger.info("窗口焦点设置成功")
        
        # 检查窗口状态
        is_fullscreen = window_manager.is_window_fullscreen()
        logger.info(f"窗口状态: {'全屏' if is_fullscreen else '窗口化'}")
        
        return True
    
    def _keyboard_listener(self):
        """键盘监听器，用于停止脚本"""
        if pynput_keyboard is None:
            logger.warning("pynput 库未安装，键盘监听器已禁用")
            return
        
        logger.info("键盘监听器已启动，按 'Esc' 键停止脚本")
        
        def on_press(key):
            try:
                if key == pynput_keyboard.Key.esc:
                    logger.info("检测到 'Esc' 键，正在停止脚本...")
                    # 立即停止脚本
                    self.stop()
                    # 强制退出程序，确保所有线程都停止
                    import os
                    os._exit(0)
                    return False  # 停止监听
            except AttributeError:
                pass
        
        # 开始监听
        try:
            with pynput_keyboard.Listener(on_press=on_press) as listener:
                listener.join()
        except Exception as e:
            logger.error(f"键盘监听器错误: {e}")

    def run(self, is_main_thread=False):
        """运行主循环
        
        Args:
            is_main_thread: 是否在主线程中运行，如果是，则添加事件处理时间
        """
        # 启动键盘监听器线程
        listener_thread = threading.Thread(target=self._keyboard_listener, daemon=True)
        listener_thread.start()
        
        self.main_loop.run(is_main_thread)
    
    def stop(self):
        """停止脚本"""
        self.main_loop.stop()

if __name__ == "__main__":
    # 创建自动化实例
    automation = Dota2Automation()
    
    # 初始化
    if not automation.initialize():
        sys.exit(1)
    
    # 运行
    automation.run()
