import time
import sys
import logging

logger = logging.getLogger(__name__)

from config import config
from modules.window_manager import window_manager
from modules.input import input_controller
from modules.game_state import game_state
from modules.game_settings_manager import GameSettingsManager
from modules.game_running_manager import game_running_manager

class MainLoop:
    def __init__(self, game_settings_manager):
        self.running = False
        self.game_settings_manager = game_settings_manager
    
    def run(self, is_main_thread=False):
        """运行主循环
        
        Args:
            is_main_thread: 是否在主线程中运行，如果是，则添加事件处理时间
        """
        logger.info("开始运行 DOTA2 自动化脚本...")
        self.running = True
        
        try:
            while self.running:
                # 更新游戏状态
                current_state = game_state.update_state()
                logger.info(f"当前游戏状态: {current_state}")
                
                # 根据游戏状态执行不同的操作
                if current_state == "ready":
                    logger.info("检测到游戏主界面，开始选择游戏模式和游戏难度...")
                    # 调用选择游戏设置的方法
                    self.game_settings_manager.select_game_settings()
                
                elif current_state == "loading":
                    logger.info("检测到加载界面，等待加载完成...")
                    game_state.wait_for_loading_completion()
                
                elif current_state == "game":
                    logger.info("检测到游戏开始，执行游戏操作...")
                    # 调用游戏运行管理器的 run_game 方法
                    game_running_manager.run_game()
                
                elif current_state == "ended":
                    logger.info("检测到游戏结束，等待重新开始...")
                    # 这里可以添加游戏结束后的操作逻辑
                
                else:
                    logger.info("未知状态，继续检测...")
                
                # 等待一段时间后再次检测
                time.sleep(config.SCREENSHOT_INTERVAL)
                
                # 如果在主线程中运行，处理事件
                if is_main_thread:
                    import tkinter as tk
                    root = tk._default_root
                    if root:
                        root.update()
                        
        except KeyboardInterrupt:
            logger.info("脚本被用户中断")
        except Exception as e:
            logger.error(f"脚本运行出错: {e}")
            import traceback
            traceback.print_exc()
        finally:
            self.running = False
            logger.info("脚本已停止")
    
    def stop(self):
        """停止脚本"""
        self.running = False