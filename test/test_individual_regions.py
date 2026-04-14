import os
import sys
import time

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import config
from modules.window_manager import window_manager
from modules.vision import vision

class IndividualRegionTester:
    def __init__(self):
        self.test_output_dir = os.path.join(os.path.dirname(__file__), 'output')
        os.makedirs(self.test_output_dir, exist_ok=True)
        self.initialized = False
    
    def initialize(self):
        """初始化，查找 DOTA2 窗口"""
        if self.initialized:
            return True
        
        print("正在初始化测试...")
        if not window_manager.find_dota2_window():
            print("错误: 未找到 DOTA2 窗口")
            return False
        
        if not window_manager.set_window_focus():
            print("错误: 无法设置窗口焦点")
            return False
        
        print("初始化成功，找到 DOTA2 窗口")
        self.initialized = True
        # 等待窗口准备就绪
        time.sleep(2)
        return True
    
    def test_ready_region(self):
        """测试 Ready 状态识别区域"""
        print("\n=== 测试 Ready 状态识别区域 ===")
        if not self.initialize():
            return False
        
        region = config.GAME_STATE_REGIONS.get("ready")
        if not region:
            print("错误: 未找到 Ready 状态区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'ready_region.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        # 提取数字
        import re
        numbers = re.findall(r'\d+', text)
        if numbers:
            print(f"提取的数字: {numbers}")
        
        print("Ready 状态识别区域测试完成")
        return True
    
    def test_game_mode_幽暗森林(self):
        """测试游戏模式 - 幽暗森林"""
        print("\n=== 测试游戏模式 - 幽暗森林 ===")
        if not self.initialize():
            return False
        
        modes = config.GAME_SELECT_REGIONS.get("modes", {})
        region = modes.get("幽暗森林")
        if not region:
            print("错误: 未找到幽暗森林模式区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'game_mode_幽暗森林.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        print("幽暗森林模式测试完成")
        return True
    
    def test_game_mode_挂机模式(self):
        """测试游戏模式 - 挂机模式"""
        print("\n=== 测试游戏模式 - 挂机模式 ===")
        if not self.initialize():
            return False
        
        modes = config.GAME_SELECT_REGIONS.get("modes", {})
        region = modes.get("挂机模式")
        if not region:
            print("错误: 未找到挂机模式区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'game_mode_挂机模式.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        print("挂机模式测试完成")
        return True
    
    def test_game_mode_渔人码头(self):
        """测试游戏模式 - 渔人码头"""
        print("\n=== 测试游戏模式 - 渔人码头 ===")
        if not self.initialize():
            return False
        
        modes = config.GAME_SELECT_REGIONS.get("modes", {})
        region = modes.get("渔人码头")
        if not region:
            print("错误: 未找到渔人码头模式区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'game_mode_渔人码头.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        print("渔人码头模式测试完成")
        return True
    
    def test_level_view(self):
        """测试关卡查看区域"""
        print("\n=== 测试关卡查看区域 ===")
        if not self.initialize():
            return False
        
        level_regions = config.GAME_SELECT_REGIONS.get("level", {})
        region = level_regions.get("view")
        if not region:
            print("错误: 未找到关卡查看区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'level_view.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        # 提取数字
        import re
        numbers = re.findall(r'\d+', text)
        if numbers:
            print(f"提取的数字: {numbers}")
        
        print("关卡查看区域测试完成")
        return True
    
    def test_level_left(self):
        """测试关卡左移区域"""
        print("\n=== 测试关卡左移区域 ===")
        if not self.initialize():
            return False
        
        level_regions = config.GAME_SELECT_REGIONS.get("level", {})
        region = level_regions.get("left")
        if not region:
            print("错误: 未找到关卡左移区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'level_left.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        print("关卡左移区域测试完成")
        return True
    
    def test_level_right(self):
        """测试关卡右移区域"""
        print("\n=== 测试关卡右移区域 ===")
        if not self.initialize():
            return False
        
        level_regions = config.GAME_SELECT_REGIONS.get("level", {})
        region = level_regions.get("right")
        if not region:
            print("错误: 未找到关卡右移区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'level_right.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        print("关卡右移区域测试完成")
        return True
    
    def test_difficulty(self, difficulty):
        """测试指定难度区域"""
        print(f"\n=== 测试难度 {difficulty} ===")
        if not self.initialize():
            return False
        
        difficulty_regions = config.GAME_SELECT_REGIONS.get("difficulty", {})
        region = difficulty_regions.get(difficulty)
        if not region:
            print(f"错误: 未找到难度 {difficulty} 区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print(f"错误: 无法截取难度 {difficulty} 区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, f'difficulty_{difficulty}.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        # 提取数字
        import re
        numbers = re.findall(r'\d+', text)
        if numbers:
            print(f"提取的数字: {numbers}")
        
        print(f"难度 {difficulty} 测试完成")
        return True
    
    def test_confirm_region(self):
        """测试确定按钮区域"""
        print("\n=== 测试确定按钮区域 ===")
        if not self.initialize():
            return False
        
        region = config.GAME_SELECT_REGIONS.get("confirm")
        if not region:
            print("错误: 未找到确定按钮区域配置")
            return False
        
        print(f"区域坐标: {region}")
        
        # 截图
        img = vision.capture_window_region(window_manager.hwnd, region)
        if img is None:
            print("错误: 无法截取确定按钮区域图像")
            return False
        
        # 保存截图
        output_path = os.path.join(self.test_output_dir, 'confirm_region.png')
        vision.save_image(img, output_path)
        print(f"截图保存至: {output_path}")
        
        # 识别文字
        text = vision.text_recognition(img)
        print(f"识别结果: '{text}'")
        
        print("确定按钮区域测试完成")
        return True

if __name__ == "__main__":
    tester = IndividualRegionTester()
    
    # 解析命令行参数，执行指定的测试
    if len(sys.argv) > 1:
        test_name = sys.argv[1]
        
        # 执行指定的测试
        if hasattr(tester, test_name):
            test_method = getattr(tester, test_name)
            test_method()
        elif test_name.startswith('test_difficulty_'):
            # 处理难度测试
            try:
                difficulty = int(test_name.split('_')[-1])
                tester.test_difficulty(difficulty)
            except ValueError:
                print(f"无效的难度测试参数: {test_name}")
        else:
            print(f"未找到测试方法: {test_name}")
    else:
        # 执行所有测试
        print("执行所有测试...")
        tests = [
            tester.test_ready_region,
            tester.test_game_mode_幽暗森林,
            tester.test_game_mode_挂机模式,
            tester.test_game_mode_渔人码头,
            tester.test_level_view,
            tester.test_level_left,
            tester.test_level_right,
            lambda: tester.test_difficulty(0),
            lambda: tester.test_difficulty(1),
            lambda: tester.test_difficulty(2),
            lambda: tester.test_difficulty(3),
            lambda: tester.test_difficulty(4),
            lambda: tester.test_difficulty(5),
            tester.test_confirm_region
        ]
        
        all_passed = True
        for test in tests:
            try:
                if not test():
                    all_passed = False
            except Exception as e:
                print(f"测试执行出错: {e}")
                all_passed = False
            
            # 测试间隔
            time.sleep(1)
        
        print(f"\n所有测试完成，{'全部通过' if all_passed else '部分失败'}")