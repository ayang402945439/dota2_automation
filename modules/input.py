from pynput.mouse import Controller as MouseController, Button
from pynput.keyboard import Controller as KeyboardController
import time
import random
import math
from config import config

class Input:
    def __init__(self):
        self.mouse = MouseController()
        self.keyboard = KeyboardController()
    
    def smooth_move(self, x, y, duration=None):
        """鼠标平滑移动"""
        if duration is None:
            duration = config.MOUSE_MOVE_SPEED
        
        # 获取当前鼠标位置
        current_x, current_y = self.mouse.position
        
        # 计算移动距离
        distance = math.sqrt((x - current_x)**2 + (y - current_y)**2)
        
        # 计算移动步数
        steps = max(int(distance / 10), 10)
        
        # 计算每步移动的距离
        step_x = (x - current_x) / steps
        step_y = (y - current_y) / steps
        
        # 计算每步的时间间隔
        step_duration = duration / steps
        
        # 执行平滑移动
        for i in range(steps):
            # 添加随机抖动
            jitter_x = random.uniform(-config.MOUSE_MOVE_JITTER, config.MOUSE_MOVE_JITTER)
            jitter_y = random.uniform(-config.MOUSE_MOVE_JITTER, config.MOUSE_MOVE_JITTER)
            
            # 计算当前步骤的位置
            new_x = current_x + step_x * (i + 1) + jitter_x
            new_y = current_y + step_y * (i + 1) + jitter_y
            
            # 移动鼠标
            self.mouse.position = (new_x, new_y)
            
            # 等待
            time.sleep(step_duration)
        
        # 最终定位到目标位置
        self.mouse.position = (x, y)
    
    def click(self, x=None, y=None, button=None):
        """鼠标点击"""
        # 如果指定了位置，先移动到该位置
        if x is not None and y is not None:
            self.smooth_move(x, y)
        
        # 随机点击延迟
        click_delay = random.uniform(*config.CLICK_DELAY)
        time.sleep(click_delay)
        
        # 执行点击
        if button:
            self.mouse.click(button)
        else:
            self.mouse.click(Button.left)
        
        # 随机释放延迟
        release_delay = random.uniform(*config.CLICK_DELAY)
        time.sleep(release_delay)
    
    def press_key(self, key):
        """按下键盘按键"""
        # 随机按下延迟
        press_delay = random.uniform(*config.KEY_PRESS_DELAY)
        time.sleep(press_delay)
        
        # 按下按键
        self.keyboard.press(key)
        
        # 随机释放延迟
        release_delay = random.uniform(*config.KEY_PRESS_DELAY)
        time.sleep(release_delay)
        
        # 释放按键
        self.keyboard.release(key)
    
    def press_keys(self, keys):
        """按下多个键盘按键"""
        for key in keys:
            self.keyboard.press(key)
        
        # 随机延迟
        delay = random.uniform(*config.KEY_PRESS_DELAY)
        time.sleep(delay)
        
        for key in reversed(keys):
            self.keyboard.release(key)
    
    def get_mouse_position(self):
        """获取当前鼠标位置"""
        return self.mouse.position

# 导出输入控制实例
input_controller = Input()
