import win32gui
import win32con
import win32api
import time
from config import config
import logging

logger = logging.getLogger(__name__)

class WindowManager:
    def __init__(self):
        self.hwnd = None
        self.window_title = config.WINDOW_TITLE
    
    def find_dota2_window(self):
        """查找DOTA2窗口"""
        def callback(hwnd, extra):
            if win32gui.IsWindowVisible(hwnd):
                title = win32gui.GetWindowText(hwnd)
                # 尝试不同的窗口标题匹配
                if (self.window_title in title or 
                    "dota" in title.lower() or 
                    "DOTA" in title):
                    extra.append((hwnd, title))
        
        windows = []
        win32gui.EnumWindows(callback, windows)
        
        if windows:
            # 打印找到的窗口
            for hwnd, title in windows:
                logger.info(f"找到窗口: {title}")
            
            # 优先选择标题为 "Dota 2" 的窗口
            for hwnd, title in windows:
                if title == "Dota 2":
                    self.hwnd = hwnd
                    logger.info(f"选择 DOTA2 游戏窗口: {title}")
                    return True
            
            # 如果没有找到完全匹配的，使用第一个找到的窗口
            self.hwnd = windows[0][0]
            logger.info(f"选择窗口: {windows[0][1]}")
            return True
        return False
    
    def get_window_rect(self):
        """获取窗口矩形区域"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return None
        return win32gui.GetWindowRect(self.hwnd)
    
    def set_window_focus(self):
        """设置窗口焦点"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return False
        try:
            # 激活窗口
            # 尝试不同的方法来设置窗口焦点
            # 方法1: 直接设置前台窗口
            try:
                win32gui.SetForegroundWindow(self.hwnd)
            except Exception as e1:
                logger.error(f"方法1设置窗口焦点失败: {e1}")
                # 方法2: 先最小化再还原
                try:
                    win32gui.ShowWindow(self.hwnd, win32con.SW_MINIMIZE)
                    time.sleep(0.1)
                    win32gui.ShowWindow(self.hwnd, win32con.SW_RESTORE)
                    time.sleep(0.1)
                    win32gui.SetForegroundWindow(self.hwnd)
                except Exception as e2:
                    logger.error(f"方法2设置窗口焦点失败: {e2}")
                    # 方法3: 发送键盘事件
                    try:
                        # 发送一个无害的键盘事件来激活窗口
                        win32api.keybd_event(win32con.VK_SHIFT, 0, 0, 0)
                        time.sleep(0.05)
                        win32api.keybd_event(win32con.VK_SHIFT, 0, win32con.KEYEVENTF_KEYUP, 0)
                        time.sleep(0.05)
                        win32gui.SetForegroundWindow(self.hwnd)
                    except Exception as e3:
                        logger.error(f"方法3设置窗口焦点失败: {e3}")
                        # 所有方法都失败，但仍然返回True，因为即使焦点设置失败，截图可能仍然可以工作
                        logger.warning("警告: 无法设置窗口焦点，但将继续尝试截图")
                        return True
            
            # 确保窗口可见
            win32gui.ShowWindow(self.hwnd, win32con.SW_RESTORE)
            time.sleep(0.5)
            return True
        except Exception as e:
            logger.error(f"设置窗口焦点失败: {e}")
            # 即使失败，也返回True，因为截图可能仍然可以工作
            logger.warning("警告: 无法设置窗口焦点，但将继续尝试截图")
            return True
    
    def is_window_maximized(self):
        """检查窗口是否最大化"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return False
        return win32gui.IsIconic(self.hwnd) == 0 and win32gui.GetWindowPlacement(self.hwnd)[1] == win32con.SW_SHOWMAXIMIZED
    
    def is_window_fullscreen(self):
        """检查窗口是否全屏"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return False
        
        # 获取屏幕尺寸
        screen_width = win32api.GetSystemMetrics(0)
        screen_height = win32api.GetSystemMetrics(1)
        
        # 获取窗口尺寸
        rect = win32gui.GetWindowRect(self.hwnd)
        window_width = rect[2] - rect[0]
        window_height = rect[3] - rect[1]
        
        # 检查窗口尺寸是否与屏幕尺寸一致
        return (window_width == screen_width and 
                window_height == screen_height)
    
    def get_window_size(self):
        """获取窗口尺寸"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return None
        rect = win32gui.GetWindowRect(self.hwnd)
        return (rect[2] - rect[0], rect[3] - rect[1])
    
    def get_window_position(self):
        """获取窗口位置"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return None
        rect = win32gui.GetWindowRect(self.hwnd)
        return (rect[0], rect[1])
    
    def convert_window_to_screen_coords(self, x, y):
        """将窗口坐标转换为屏幕坐标"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return None
        rect = win32gui.GetWindowRect(self.hwnd)
        return (rect[0] + x, rect[1] + y)
    
    def convert_screen_to_window_coords(self, x, y):
        """将屏幕坐标转换为窗口坐标"""
        if not self.hwnd:
            if not self.find_dota2_window():
                return None
        rect = win32gui.GetWindowRect(self.hwnd)
        return (x - rect[0], y - rect[1])

# 导出窗口管理器实例
window_manager = WindowManager()
