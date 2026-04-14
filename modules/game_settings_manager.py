import time
import logging

logger = logging.getLogger(__name__)

from config import config
from modules.window_manager import window_manager
from modules.input import input_controller
from modules.vision import vision

class GameSettingsManager:
    def __init__(self, game_mode, game_difficulty, game_level):
        self.game_mode = game_mode
        self.game_difficulty = game_difficulty
        self.game_level = game_level
    
    def select_game_settings(self):
        """选择游戏模式、关卡和难度"""
        logger.info(f"开始选择游戏设置: 模式={self.game_mode}, 关卡={self.game_level}, 难度={self.game_difficulty}")
        
        # 获取游戏选择界面的区域坐标
        mode_regions = config.GAME_SELECT_REGIONS.get("modes")
        level_regions = config.GAME_SELECT_REGIONS.get("level")
        difficulty_regions = config.GAME_SELECT_REGIONS.get("difficulty")
        confirm_region = config.GAME_SELECT_REGIONS.get("confirm")
        
        # 1. 选择游戏模式
        self._select_game_mode(mode_regions)
        
        # 2. 选择关卡（如果有）
        self._select_level(level_regions)
        
        # 3. 选择难度
        self._select_difficulty(difficulty_regions)
        
        # 4. 点击确定按钮
        self._click_confirm_button(confirm_region)
        
        logger.info("游戏设置选择完成，等待进入loading状态...")
    
    def _select_game_mode(self, mode_regions):
        """选择游戏模式"""
        if mode_regions and self.game_mode in mode_regions:
            logger.info(f"选择游戏模式: {self.game_mode}...")
            mode_region = mode_regions[self.game_mode]
            center_x = (mode_region[0] + mode_region[2]) // 2
            center_y = (mode_region[1] + mode_region[3]) // 2
            screen_coords = window_manager.convert_window_to_screen_coords(center_x, center_y)
            if screen_coords:
                input_controller.smooth_move(screen_coords[0], screen_coords[1])
                input_controller.click()
                time.sleep(1)
    
    def _select_level(self, level_regions):
        """选择关卡"""
        if level_regions and self.game_level:
            logger.info(f"选择关卡: {self.game_level}...")
            view_region = level_regions.get("view")
            left_region = level_regions.get("left")
            right_region = level_regions.get("right")
            
            if view_region and left_region and right_region:
                # 获取当前关卡值
                current_level = self.get_current_level(view_region)
                logger.info(f"当前关卡: {current_level}")
                
                # 调整关卡
                while current_level != self.game_level:
                    if current_level > self.game_level:
                        # 点击左移按钮
                        logger.info("点击关卡左移按钮...")
                        center_x = (left_region[0] + left_region[2]) // 2
                        center_y = (left_region[1] + left_region[3]) // 2
                    else:
                        # 点击右移按钮
                        logger.info("点击关卡右移按钮...")
                        center_x = (right_region[0] + right_region[2]) // 2
                        center_y = (right_region[1] + right_region[3]) // 2
                    
                    screen_coords = window_manager.convert_window_to_screen_coords(center_x, center_y)
                    if screen_coords:
                        input_controller.smooth_move(screen_coords[0], screen_coords[1])
                        input_controller.click()
                        time.sleep(0.5)
                    
                    # 重新获取当前关卡值
                    current_level = self.get_current_level(view_region)
                    logger.info(f"当前关卡: {current_level}")
    
    def _select_difficulty(self, difficulty_regions):
        """选择难度"""
        if difficulty_regions and self.game_difficulty in difficulty_regions:
            logger.info(f"选择难度: {self.game_difficulty}...")
            difficulty_region = difficulty_regions[self.game_difficulty]
            center_x = (difficulty_region[0] + difficulty_region[2]) // 2
            center_y = (difficulty_region[1] + difficulty_region[3]) // 2
            screen_coords = window_manager.convert_window_to_screen_coords(center_x, center_y)
            if screen_coords:
                input_controller.smooth_move(screen_coords[0], screen_coords[1])
                input_controller.click()
                time.sleep(0.5)
    
    def _click_confirm_button(self, confirm_region):
        """点击确定按钮"""
        if confirm_region:
            logger.info("点击确定按钮...")
            center_x = (confirm_region[0] + confirm_region[2]) // 2
            center_y = (confirm_region[1] + confirm_region[3]) // 2
            screen_coords = window_manager.convert_window_to_screen_coords(center_x, center_y)
            if screen_coords:
                input_controller.smooth_move(screen_coords[0], screen_coords[1])
                input_controller.click()
                time.sleep(0.5)
    
    def get_current_level(self, region):
        """获取当前关卡值
        
        Args:
            region: 关卡查看区域 (x1, y1, x2, y2)
            
        Returns:
            int: 当前关卡值
        """
        # 截取关卡查看区域的图像
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            return 1
        
        # 识别图像中的文字
        text = vision.text_recognition(img)
        logger.info(f"关卡区域识别结果: '{text}'")
        
        # 提取数字
        import re
        numbers = re.findall(r'\d+', text)
        if numbers:
            return int(numbers[0])
        return 1