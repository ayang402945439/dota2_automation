import os
import sys
import time

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config import config
from modules.window_manager import window_manager
from modules.vision import vision

class RegionTester:
    def __init__(self):
        self.test_output_dir = os.path.join(os.path.dirname(__file__), 'output')
        os.makedirs(self.test_output_dir, exist_ok=True)
    
    def initialize(self):
        """初始化，查找 DOTA2 窗口"""
        print("正在初始化测试...")
        if not window_manager.find_dota2_window():
            print("错误: 未找到 DOTA2 窗口")
            return False
        
        if not window_manager.set_window_focus():
            print("错误: 无法设置窗口焦点")
            return False
        
        print("初始化成功，找到 DOTA2 窗口")
        return True
    
    def test_ready_region(self):
        """测试 Ready 状态识别区域"""
        print("\n测试 Ready 状态识别区域...")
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
        
        return True
    
    def test_game_mode_regions(self):
        """测试游戏模式区域"""
        print("\n测试游戏模式区域...")
        modes = config.GAME_SELECT_REGIONS.get("modes", {})
        
        for mode_name, region in modes.items():
            print(f"\n测试模式: {mode_name}")
            print(f"区域坐标: {region}")
            
            # 截图
            img = vision.capture_window_region(window_manager.hwnd, region)
            if img is None:
                print(f"错误: 无法截取 {mode_name} 区域图像")
                continue
            
            # 保存截图
            output_path = os.path.join(self.test_output_dir, f'game_mode_{mode_name}.png')
            vision.save_image(img, output_path)
            print(f"截图保存至: {output_path}")
            
            # 识别文字
            text = vision.text_recognition(img)
            print(f"识别结果: '{text}'")
        
        return True
    
    def test_level_regions(self):
        """测试关卡选择区域"""
        print("\n测试关卡选择区域...")
        level_regions = config.GAME_SELECT_REGIONS.get("level", {})
        
        for region_name, region in level_regions.items():
            print(f"\n测试区域: {region_name}")
            print(f"区域坐标: {region}")
            
            # 截图
            img = vision.capture_window_region(window_manager.hwnd, region)
            if img is None:
                print(f"错误: 无法截取 {region_name} 区域图像")
                continue
            
            # 保存截图
            output_path = os.path.join(self.test_output_dir, f'level_{region_name}.png')
            vision.save_image(img, output_path)
            print(f"截图保存至: {output_path}")
            
            # 识别文字
            text = vision.text_recognition(img)
            print(f"识别结果: '{text}'")
        
        return True
    
    def test_difficulty_regions(self):
        """测试难度选择区域"""
        print("\n测试难度选择区域...")
        difficulty_regions = config.GAME_SELECT_REGIONS.get("difficulty", {})
        
        for difficulty, region in difficulty_regions.items():
            print(f"\n测试难度: {difficulty}")
            print(f"区域坐标: {region}")
            
            # 截图
            img = vision.capture_window_region(window_manager.hwnd, region)
            if img is None:
                print(f"错误: 无法截取难度 {difficulty} 区域图像")
                continue
            
            # 保存截图
            output_path = os.path.join(self.test_output_dir, f'difficulty_{difficulty}.png')
            vision.save_image(img, output_path)
            print(f"截图保存至: {output_path}")
            
            # 识别文字
            text = vision.text_recognition(img)
            print(f"识别结果: '{text}'")
        
        return True
    
    def test_confirm_region(self):
        """测试确定按钮区域"""
        print("\n测试确定按钮区域...")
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
        
        return True
    
    def run_all_tests(self):
        """运行所有测试"""
        print("开始运行所有区域测试...")
        
        if not self.initialize():
            return False
        
        # 等待窗口准备就绪
        time.sleep(2)
        
        # 运行各个测试
        tests = [
            self.test_ready_region,
            self.test_game_mode_regions,
            self.test_level_regions,
            self.test_difficulty_regions,
            self.test_confirm_region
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
        return all_passed

if __name__ == "__main__":
    tester = RegionTester()
    tester.run_all_tests()