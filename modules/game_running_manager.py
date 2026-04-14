import os
import re
import time
import logging

logger = logging.getLogger(__name__)

from config import config
from modules.vision import vision
from modules.input import input_controller

class GameRunningManager:
    def __init__(self):
        """初始化游戏运行管理器"""
        # 初始化回合数
        self.current_round = 1
        self.total_rounds = 30
        
        # 初始化游戏状态
        self.game_started = False
        
        logger.info("GameRunningManager 初始化成功")
    
    def check_and_close_event_popup(self):
        """检测并关闭活动弹窗"""
        # 获取活动弹窗区域和关闭按钮区域
        event_popup_region = config.GAME_INTERFACE_REGIONS.get("event_popup")
        close_event_popup_region = config.GAME_INTERFACE_REGIONS.get("close_event_popup")
        
        if event_popup_region and close_event_popup_region:
            # 截取窗口图像
            img = vision.screenshot_window()
            if img is not None:
                # 识别活动弹窗区域的文字
                popup_text = vision.text_recognition(img, event_popup_region)
                # 模糊匹配文字"活动"中的任何一个字
                if re.search(r'[活动]', popup_text, re.IGNORECASE):
                    logger.info("检测到活动弹窗，正在关闭...")
                    # 计算关闭按钮区域中心点
                    x = (close_event_popup_region[0] + close_event_popup_region[2]) // 2
                    y = (close_event_popup_region[1] + close_event_popup_region[3]) // 2
                    # 点击关闭按钮的中心点
                    logger.info(f"点击关闭活动弹窗区域中心点: ({x}, {y})")
                    input_controller.click(x, y)
                    time.sleep(0.5)  # 等待弹窗关闭
                    return True
        return False
    
    def check_and_select_rune(self):
        """检查是否需要选择符文并执行选择（多次检测防止符文选择页面再次出现）"""
        # 获取符文选择区域
        select_rune_region = config.GAME_INTERFACE_REGIONS.get("select_rune")
        if not select_rune_region:
            logger.error("错误: 未找到 select_rune 区域配置")
            return
        
        # 获取符文选项 3 区域
        rune_option_3 = config.GAME_INTERFACE_REGIONS.get("rune_option_3")
        if not rune_option_3:
            logger.error("错误: 未找到 rune_option_3 区域配置")
            return
        
        # 持续检测符文选择，最多检测 3 次
        max_attempts = 3
        consecutive_no_rune = 0
        
        while consecutive_no_rune < max_attempts:
            # 截取窗口图像
            img = vision.screenshot_window()
            if img is None:
                logger.error("错误: 无法截取窗口图像")
                time.sleep(0.5)
                consecutive_no_rune += 1
                continue
            
            # 在指定区域进行文字识别
            text = vision.text_recognition(img, select_rune_region)
            
            # 检查是否包含"符文"（模糊匹配）
            if re.search(r'符.*文', text):
                logger.info("检测到符文选择，选择符文选项 3")
                # 计算区域中心点
                x = (rune_option_3[0] + rune_option_3[2]) // 2
                y = (rune_option_3[1] + rune_option_3[3]) // 2
                # 点击符文选项 3 的中心点
                logger.info(f"点击符文选项 3 区域中心点: ({x}, {y})")
                input_controller.click(x, y)
                time.sleep(0.5)
                # 重置连续未检测到符文的计数
                consecutive_no_rune = 0
            else:
                consecutive_no_rune += 1
                if consecutive_no_rune < max_attempts:
                    logger.info(f"未检测到符文选择，继续检测... ({consecutive_no_rune}/{max_attempts})")
                    time.sleep(0.5)
        
        if consecutive_no_rune >= max_attempts:
            logger.info("符文选择检测完成")
    
    def check_and_select_reward(self):
        """检查是否需要选择奖励并执行选择"""
        # 获取奖励选择区域
        select_reward_region = config.GAME_INTERFACE_REGIONS.get("select_reward")
        if not select_reward_region:
            logger.error("错误: 未找到 select_reward 区域配置")
            return
        
        # 获取奖励选项 2 区域
        reward_option_2 = config.GAME_INTERFACE_REGIONS.get("reward_option_2")
        if not reward_option_2:
            logger.error("错误: 未找到 reward_option_2 区域配置")
            return
        
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, select_reward_region)
        
        # 检查是否包含"奖励"（模糊匹配）
        if re.search(r'奖.*励', text):
            logger.info("检测到奖励选择，选择奖励选项 2")
            # 计算区域中心点
            x = (reward_option_2[0] + reward_option_2[2]) // 2
            y = (reward_option_2[1] + reward_option_2[3]) // 2
            # 点击奖励选项 2 的中心点
            logger.info(f"点击奖励选项 2 区域中心点: ({x}, {y})")
            input_controller.click(x, y)
            time.sleep(0.5)
        else:
            logger.info("未检测到奖励选择，跳过")
    
    def synthesize_mythic_hero(self):
        """合成神话英雄"""
        logger.info("开始合成神话英雄")
        
        # 依次点击 gold_challenge, diamond_challenge, pet_skill, hero_select_1
        regions_to_click = [
            ("gold_challenge", "金币挑战"),
            ("diamond_challenge", "钻石挑战"),
            ("pet_skill", "宠物技能"),
            ("hero_select_1", "英雄选择 1")
        ]
        
        # 点击所有区域，每个区域只点击一次
        for region_name, region_desc in regions_to_click:
            region = config.GAME_INTERFACE_REGIONS.get(region_name)
            if region:
                # 计算区域中心点
                x = (region[0] + region[2]) // 2
                y = (region[1] + region[3]) // 2
                # 点击区域
                logger.info(f"点击 {region_desc} 区域中心点: ({x}, {y})")
                input_controller.click(x, y)
                time.sleep(0.1)  # 减少点击间隔到 0.1s
            else:
                logger.error(f"错误: 未找到 {region_name} 区域配置")
        
        logger.info("神话英雄合成完成")
    
    def manage_resources(self):
        """管理游戏资源（金币和钻石）"""
        # 获取金币和钻石区域
        gold_region = config.GAME_INTERFACE_REGIONS.get("gold_amount")
        diamond_region = config.GAME_INTERFACE_REGIONS.get("diamond_amount")
        
        if not gold_region or not diamond_region:
            logger.error("错误: 未找到金币或钻石区域配置")
            return
        
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像") 
            return
        
        # 识别金币数量
        gold_text = vision.text_recognition(img, gold_region)
        gold_amount = self._extract_number(gold_text)
        logger.info(f"当前金币数量: {gold_amount}")
        
        # 识别钻石数量
        diamond_text = vision.text_recognition(img, diamond_region)
        diamond_amount = self._extract_number(diamond_text)
        logger.info(f"当前钻石数量: {diamond_amount}")    
        
        # 如果钻石数量不为 0，则点击钻石商店
        if diamond_amount > 0:
            logger.info("钻石数量不为 0，打开钻石商店")
            # 获取钻石商店区域
            open_diamond_shop = config.GAME_INTERFACE_REGIONS.get("open_diamond_shop")
            if open_diamond_shop:
                # 计算区域中心点
                x = (open_diamond_shop[0] + open_diamond_shop[2]) // 2
                y = (open_diamond_shop[1] + open_diamond_shop[3]) // 2
                # 点击钻石商店
                logger.info(f"点击钻石商店区域中心点: ({x}, {y})")
                input_controller.click(x, y)
                time.sleep(1)
                
                # 检测钻石商店是否已经打开
                if self._is_diamond_shop_opened():
                    logger.info("钻石商店已打开")
                    # 检查钻石数量是否大于 add_epic_hero 区域中检测到的数字
                    # self._buy_heroes(diamond_amount)

                    # 直接购买英雄
                    logger.info("直接购买英雄")
                    self._buy_heroes_directly()
                else:
                    logger.info("钻石商店未打开，跳过购买英雄")
            else:
                logger.error("错误: 未找到 open_diamond_shop 区域配置")
    
    def _extract_number(self, text):
        """从文本中提取数字"""
        # 使用正则表达式提取数字
        numbers = re.findall(r'\d+', text)
        if numbers:
            return int(numbers[0])
        return 0
    
    def _is_diamond_shop_opened(self):
        """检测钻石商店是否已经打开"""
        # 获取钻石商店打开状态区域
        diamond_shop_opened_region = config.GAME_INTERFACE_REGIONS.get("diamond_shop_opened")
        if not diamond_shop_opened_region:
            logger.error("错误: 未找到 diamond_shop_opened 区域配置")
            return False
        
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return False
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, diamond_shop_opened_region)
        
        # 检查是否包含"钻石商店"（模糊匹配）
        if re.search(r'钻.*石.*商.*店', text):
            logger.info(f"检测到钻石商店: {text}")
            return True
        else:
            logger.warning(f"未检测到钻石商店: {text}")
            return False
    
    def _close_diamond_shop(self):
        """关闭钻石商店并检测其是否已经关闭"""
        # 获取关闭钻石商店区域
        close_diamond_shop = config.GAME_INTERFACE_REGIONS.get("close_diamond_shop")
        if not close_diamond_shop:
            logger.error("错误: 未找到 close_diamond_shop 区域配置")
            return
        
        # 计算区域中心点
        x = (close_diamond_shop[0] + close_diamond_shop[2]) // 2
        y = (close_diamond_shop[1] + close_diamond_shop[3]) // 2
        # 点击关闭钻石商店
        logger.info(f"点击关闭钻石商店区域中心点: ({x}, {y})")
        input_controller.click(x, y)
        time.sleep(1)
        
        # 检测钻石商店是否已经关闭
        if not self._is_diamond_shop_closed():
            logger.info("钻石商店未关闭，再次尝试关闭")
            # 再次点击关闭按钮
            input_controller.click(x, y)
            time.sleep(1)
            # 再次检测
            if not self._is_diamond_shop_closed():
                logger.warning("警告: 钻石商店未能关闭")
        else:
            logger.info("钻石商店已关闭")
    
    def _is_diamond_shop_closed(self):
        """检测钻石商店是否已经关闭"""
        # 获取钻石商店按钮区域
        open_diamond_shop = config.GAME_INTERFACE_REGIONS.get("open_diamond_shop")
        if not open_diamond_shop:
            logger.error("错误: 未找到 open_diamond_shop 区域配置")
            return True
        
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return True
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, open_diamond_shop)
        
        # 检查是否包含"钻石商店"（模糊匹配）
        if re.search(r'钻.*石.*商.*店', text):
            logger.info(f"检测到钻石商店按钮: {text}")
            return True
        else:
            logger.info(f"未检测到钻石商店按钮: {text}")
            return False
    
    def _is_battle_button_visible(self):
        """检查战斗按钮是否可见"""
        # 获取开始战斗区域
        start_battle_region = config.GAME_INTERFACE_REGIONS.get("start_battle")
        if not start_battle_region:
            logger.error("错误: 未找到 start_battle 区域配置")
            return False
        
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return False
        
        # 在指定区域进行文字识别
        text = vision.text_recognition(img, start_battle_region)
        
        # 检查是否包含"战斗"、"开始"、"拜"、"斗"等关键词（模糊匹配）
        # 处理文字识别错误的情况，如"拜始d斗"
        if re.search(r'战|斗|开|始|拜', text):
            logger.info(f"检测到战斗按钮: {text}")
            return True
        else:
            logger.info(f"未检测到战斗按钮: {text}")
            return False
    
    def _buy_heroes(self, diamond_amount):
        """购买英雄"""
        # 获取 add_epic_hero 区域
        add_epic_hero = config.GAME_INTERFACE_REGIONS.get("add_epic_hero")
        if not add_epic_hero:
            logger.error("错误: 未找到 add_epic_hero 区域配置")
            return
        
        # 截取窗口图像
        img = vision.screenshot_window()
        if img is None:
            logger.error("错误: 无法截取窗口图像")
            return
        
        # 识别 add_epic_hero 区域的数字
        epic_text = vision.text_recognition(img, add_epic_hero)
        epic_cost = self._extract_number(epic_text)
        logger.info(f"史诗英雄价格: {epic_cost}")
        
        # 购买史诗英雄直到钻石不足、价格为 0 或达到最大点击次数
        max_clicks = 3
        click_count = 0
        while diamond_amount >= epic_cost and epic_cost > 0 and click_count < max_clicks:
            logger.info(f"购买史诗英雄，消耗 {epic_cost} 钻石 (第 {click_count+1}/{max_clicks} 次)")
            # 计算区域中心点
            x = (add_epic_hero[0] + add_epic_hero[2]) // 2
            y = (add_epic_hero[1] + add_epic_hero[3]) // 2
            # 点击添加史诗英雄按钮
            input_controller.click(x, y)
            # 鼠标下移20个坐标，防止遮挡文字识别
            input_controller.smooth_move(x, y + 20)
            time.sleep(0.2)
            
            # 重新检查钻石数量（使用 total_diamond 区域）
            diamond_region = config.GAME_INTERFACE_REGIONS.get("total_diamond")
            if diamond_region:
                img = vision.screenshot_window()
                if img is not None:
                    diamond_text = vision.text_recognition(img, diamond_region)
                    diamond_amount = self._extract_number(diamond_text)
                    logger.info(f"当前钻石数量: {diamond_amount}")
                    # 检查钻石数量是否不足
                    if diamond_amount < epic_cost:
                        logger.info("钻石数量不足，停止购买史诗英雄")
                        break
            
            # 增加点击次数
            click_count += 1
            if click_count >= max_clicks:
                logger.info(f"达到最大点击次数 ({max_clicks}次)，停止购买史诗英雄")
                break
            
        # 检查钻石数量是否大于 add_rare_hero 区域检测到的数字
        add_rare_hero = config.GAME_INTERFACE_REGIONS.get("add_rare_hero")
        if add_rare_hero:
            # 识别 add_rare_hero 区域的数字
            rare_text = vision.text_recognition(img, add_rare_hero)
            rare_cost = self._extract_number(rare_text)
            logger.info(f"稀有英雄价格: {rare_cost}")
            
            # 购买稀有英雄直到钻石不足、价格为 0 或达到最大点击次数
            max_clicks = 3
            click_count = 0
            while diamond_amount >= rare_cost and rare_cost > 0 and click_count < max_clicks:
                logger.info(f"购买稀有英雄，消耗 {rare_cost} 钻石 (第 {click_count+1}/{max_clicks} 次)")
                # 计算区域中心点
                x = (add_rare_hero[0] + add_rare_hero[2]) // 2
                y = (add_rare_hero[1] + add_rare_hero[3]) // 2
                # 点击添加稀有英雄按钮
                input_controller.click(x, y)
                # 鼠标下移20个坐标，防止遮挡文字识别
                input_controller.smooth_move(x, y + 20)
                time.sleep(0.2)
                
                # 重新检查钻石数量（使用 total_diamond 区域）
                diamond_region = config.GAME_INTERFACE_REGIONS.get("total_diamond")
                if diamond_region:
                    img = vision.screenshot_window()
                    if img is not None:
                        diamond_text = vision.text_recognition(img, diamond_region)
                        diamond_amount = self._extract_number(diamond_text)
                        logger.info(f"当前钻石数量: {diamond_amount}")
                        # 检查钻石数量是否不足
                        if diamond_amount < rare_cost:
                            logger.info("钻石数量不足，停止购买稀有英雄")
                            break
                
                # 增加点击次数
                click_count += 1
                if click_count >= max_clicks:
                    logger.info(f"达到最大点击次数 ({max_clicks}次)，停止购买稀有英雄")
                    break
        else:
            logger.error("错误: 未找到 add_rare_hero 区域配置")
            
    def _buy_heroes_directly(self):
        """直接购买英雄（不检查钻石数量）"""
        # 获取 add_epic_hero 区域
        add_epic_hero = config.GAME_INTERFACE_REGIONS.get("add_epic_hero")
        if not add_epic_hero:
            logger.error("错误: 未找到 add_epic_hero 区域配置")
            return
        
        # 点击 add_epic_hero 5次
        logger.info("开始点击 add_epic_hero 5次")
        for i in range(5):
            # 计算区域中心点
            x = (add_epic_hero[0] + add_epic_hero[2]) // 2
            y = (add_epic_hero[1] + add_epic_hero[3]) // 2
            # 点击添加史诗英雄按钮
            input_controller.click(x, y)
            logger.info(f"点击 add_epic_hero 第 {i+1}/5 次")
            time.sleep(0.1)
        
        # 获取 add_rare_hero 区域
        add_rare_hero = config.GAME_INTERFACE_REGIONS.get("add_rare_hero")
        if not add_rare_hero:
            logger.error("错误: 未找到 add_rare_hero 区域配置")
            return
        
        # 点击 add_rare_hero 3次
        logger.info("开始点击 add_rare_hero 3次")
        for i in range(3):
            # 计算区域中心点
            x = (add_rare_hero[0] + add_rare_hero[2]) // 2
            y = (add_rare_hero[1] + add_rare_hero[3]) // 2
            # 点击添加稀有英雄按钮
            input_controller.click(x, y)
            logger.info(f"点击 add_rare_hero 第 {i+1}/3 次")
            time.sleep(0.1)
        
        logger.info("直接购买英雄操作完成")
        
        # 关闭钻石商店
        self._close_diamond_shop()
    
    def start_battle(self):
        """开始战斗并管理回合"""
        # 获取开始战斗区域
        start_battle_region = config.GAME_INTERFACE_REGIONS.get("start_battle")
        if not start_battle_region:
            logger.error("错误: 未找到 start_battle 区域配置")
            return
        
        # 检测战斗按钮是否存在
        if not self._is_battle_button_visible():
            logger.error("错误: 未检测到战斗按钮")
            return
        
        logger.info(f"第 {self.current_round} 回合，开始战斗")
        # 计算区域中心点
        x = (start_battle_region[0] + start_battle_region[2]) // 2
        y = (start_battle_region[1] + start_battle_region[3]) // 2
        # 点击开始战斗
        logger.info(f"点击开始战斗区域中心点: ({x}, {y})")
        input_controller.click(x, y)
        # 鼠标下移20个坐标，防止遮挡文字识别
        input_controller.smooth_move(x, y + 20)
        time.sleep(1)
        
        # 检测战斗按钮是否消失
        if self._is_battle_button_visible():
            logger.warning("警告: 战斗按钮未消失，可能点击未生效")
        else:
            logger.info("战斗按钮已消失，点击生效")
        
        # 检测回合是否结束
        self._wait_for_round_end()
        
        # 回合结束后回合数加 1
        self.current_round += 1
        logger.info(f"第 {self.current_round - 1} 回合结束，进入第 {self.current_round} 回合")
    
    def _wait_for_round_end(self):
        """等待回合结束"""
        # 获取开始战斗区域
        start_battle_region = config.GAME_INTERFACE_REGIONS.get("start_battle")
        if not start_battle_region:
            logger.error("错误: 未找到 start_battle 区域配置")
            return
        
        # 检测回合结束条件
        start_time = time.time()
        timeout = 80  # 80秒超时
        
        while time.time() - start_time < timeout:
            # 截取窗口图像
            img = vision.screenshot_window()
            if img is None:
                time.sleep(1)
                continue
            
            # 在指定区域进行文字识别
            text = vision.text_recognition(img, start_battle_region)
            
            # 第 30 回合的特殊情况
            if self.current_round == 30:
                # 获取返回关卡选择区域
                back_to_level_select_region = config.GAME_INTERFACE_REGIONS.get("back_to_level_select")
                if back_to_level_select_region:
                    # 在指定区域进行文字识别
                    back_text = vision.text_recognition(img, back_to_level_select_region)
                    # 检查是否包含"返回关卡选择"中的任何一个字（模糊匹配）
                    if re.search(r'[返|回|关|卡|选|择]', back_text):
                        logger.info("检测到游戏结束，点击返回关卡选择")
                        # 计算区域中心点
                        x = (back_to_level_select_region[0] + back_to_level_select_region[2]) // 2
                        y = (back_to_level_select_region[1] + back_to_level_select_region[3]) // 2
                        # 点击返回关卡选择
                        input_controller.click(x, y)
                        time.sleep(1)
                        return
            
            # 检查是否包含"转动"（模糊匹配）
            if re.search(r'战|斗|开|始|拜', text):
                logger.info("检测到回合结束")
                return
            
            time.sleep(1)
        
        logger.info("超时: 未检测到回合结束")
    
    def run_game(self):
        """运行游戏流程"""
        logger.info("开始游戏流程")
        
        # 重置回合数，确保每次游戏开始时都从第 1 回合开始
        self.current_round = 1
        logger.info("回合数已重置为 1")
        
        # 执行 30 回合的游戏
        while self.current_round <= self.total_rounds:
            logger.info(f"\n===== 第 {self.current_round} 回合 =====")
            # 0. 检测是否有活动弹窗并关闭（只在第一回合执行）
            if self.current_round == 1:
                self.check_and_close_event_popup()
            
            # 1. 检查是否需要选择符文（在指定回合执行）
            rune_rounds = config.ROUND_EXECUTION.get("check_and_select_rune", [])
            if not rune_rounds or self.current_round in rune_rounds:
                self.check_and_select_rune()
                logger.info(f"第 {self.current_round} 回合跳过符文选择")
            
            # 2. 检查是否需要选择奖励（在指定回合执行）
            reward_rounds = config.ROUND_EXECUTION.get("check_and_select_reward", [])
            if not reward_rounds or self.current_round in reward_rounds:
                self.check_and_select_reward()
            else:
                logger.info(f"第 {self.current_round} 回合跳过奖励选择")
            
            # 3. 管理资源（在指定回合执行）
            resources_rounds = config.ROUND_EXECUTION.get("manage_resources", [])
            if not resources_rounds or self.current_round in resources_rounds:
                self.manage_resources()
                logger.info(f"第 {self.current_round} 回合跳过资源管理")

            # 4. 合成神话英雄（默认所有回合都执行）
            self.synthesize_mythic_hero()
            
            # 5. 开始战斗
            self.start_battle()
        
        logger.info("\n===== 游戏结束 =====")
        logger.info(f"完成了 {self.total_rounds} 回合的游戏")
        
        # 重置回合数，以便下一轮游戏开始时重新从第 1 回合开始
        self.current_round = 1
        logger.info("回合数已重置，准备开始下一轮游戏")

# 导出游戏运行管理器实例
game_running_manager = GameRunningManager()