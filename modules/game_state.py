import time
import logging
from config import config
from modules.vision import vision
from modules.window_manager import window_manager

logger = logging.getLogger(__name__)

class GameState:
    def __init__(self):
        self.last_state = None
        self.state_start_time = None
        self.ready_region = config.GAME_STATE_REGIONS.get("ready")
        self.loading_region = config.GAME_STATE_REGIONS.get("loading")
        self.game_region = config.GAME_STATE_REGIONS.get("game")
        self.ended_region = config.GAME_STATE_REGIONS.get("ended")
    
    def is_loading_screen(self, region=None):
        """判断是否为加载界面
        
        Args:
            region: 可选，指定识别区域 (x1, y1, x2, y2)
            
        Returns:
            bool: 是否为加载界面
        """
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return False
        
        # 默认区域（如果未指定）
        if region is None:
            region = self.loading_region
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, region)
        
        # 检查是否包含"取消"（模糊匹配）
        import re
        if re.search(r'取.*消', text):
            return True
        logger.info("未检测到loading状态")
        return False
    
    def is_game_started(self, region=None):
        """判断游戏是否开始
        
        Args:
            region: 可选，指定识别区域 (x1, y1, x2, y2)
            
        Returns:
            bool: 游戏是否开始
        """
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return False
        
        # 默认区域（如果未指定）
        if region is None:
            region = self.game_region
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, region)
        
        # 检查是否包含"转动"（模糊匹配）
        import re
        if re.search(r'转.*动', text):
            return True
        logger.info("未检测到game状态")
        return False
    
    def is_game_ended(self, region=None):
        """判断游戏是否结束
        
        Args:
            region: 可选，指定识别区域 (x1, y1, x2, y2)
            
        Returns:
            bool: 游戏是否结束
        """
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return False
        
        # 默认区域（如果未指定）
        if region is None:
            region = self.ended_region
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, region)
        
        # 检查是否包含"返回关卡"（模糊匹配）
        import re
        if re.search(r'返.*回.*关.*卡', text):
            return True
        logger.info("未检测到ended状态")
        return False
    
    def is_ready(self, region=None):
        """判断是否为ready状态（游戏主界面）
        
        Args:
            region: 可选，指定识别区域 (x1, y1, x2, y2)
            
        Returns:
            bool: 是否为ready状态
        """
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return False
        
        # 默认区域（如果未指定）
        if region is None:
            # 这里可以根据实际游戏界面调整默认区域
            # 例如：游戏主界面的标题区域
            logger.info(f"默认区域: {region}")
            height, width = img.shape[:2]
            region = (width // 4, height // 4, width * 3 // 4, height * 3 // 4)
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, region)
        
        # 检查是否包含"确定"（模糊匹配）
        import re
        if re.search(r'确.*定', text):
            return True
        logger.info("未检测到ready状态")
        return False
    
    def wait_for_game_start(self, timeout=None):
        """等待游戏开始"""
        if timeout is None:
            timeout = config.GAME_START_TIMEOUT
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            if self.is_game_started(self.game_region):
                return True
            time.sleep(config.SCREENSHOT_INTERVAL)
        return False
    
    def wait_for_game_end(self, timeout=None):
        """等待游戏结束"""
        if timeout is None:
            timeout = config.GAME_START_TIMEOUT  # 使用配置中的超时时间
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            if self.is_game_ended(self.ended_region):
                return True
            time.sleep(config.SCREENSHOT_INTERVAL)
        return False
    
    def wait_for_loading_completion(self, timeout=None):
        """等待加载完成"""
        if timeout is None:
            timeout = config.LOADING_TIMEOUT
        
        start_time = time.time()
        while time.time() - start_time < timeout:
            if not self.is_loading_screen(self.loading_region):
                return True
            time.sleep(config.SCREENSHOT_INTERVAL)
        return False
    
    def get_current_state(self):
        """获取当前游戏状态
        
        Args:
            
        Returns:
            str: 当前游戏状态
        """
        if self.is_ready(self.ready_region):
            return "ready"
        elif self.is_loading_screen(self.loading_region):
            return "loading"
        elif self.is_game_started(self.game_region):
            return "game"
        elif self.is_game_ended(self.ended_region):
            return "ended"
        else:
            return "unknown"
    
    def update_state(self):
        """更新游戏状态
        
        Args:
            
        Returns:
            str: 当前游戏状态
        """
        current_state = self.get_current_state()
        
        if current_state != self.last_state:
            self.last_state = current_state
            self.state_start_time = time.time()
        
        return current_state

# 导出游戏状态实例
game_state = GameState()
