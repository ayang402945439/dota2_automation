import mss
import numpy as np
import cv2
import pytesseract
import subprocess
import logging
from config import config
from modules.window_manager import window_manager

logger = logging.getLogger(__name__)

# 检查Tesseract是否可用
tesseract_available = False
try:
    # 尝试运行tesseract命令
    subprocess.run(['tesseract', '--version'], capture_output=True, check=True)
    tesseract_available = True
except (subprocess.SubprocessError, FileNotFoundError):
    print("警告: Tesseract OCR 引擎未安装或不在PATH中，将使用EasyOCR")

# 尝试导入EasyOCR
easylabel_available = False
try:
    import easyocr
    # 初始化EasyOCR读取器
    reader = easyocr.Reader(['ch_sim', 'en'])
    easylabel_available = True
    print("EasyOCR 初始化成功")
except ImportError:
    print("警告: EasyOCR 未安装，将使用Tesseract")
except Exception as e:
    print(f"警告: EasyOCR 初始化失败: {e}，将使用Tesseract")

class Vision:
    def __init__(self):
        self.sct = mss.mss()
    
    def screenshot(self, region=None):
        """截取屏幕图像"""
        if region:
            # 如果指定了区域，使用指定区域
            monitor = {
                "left": region[0],
                "top": region[1],
                "width": region[2] - region[0],
                "height": region[3] - region[1]
            }
        else:
            # 否则截取整个屏幕
            monitor = self.sct.monitors[1]
        
        # 截图
        img = np.array(self.sct.grab(monitor))
        # 转换为RGB格式（mss返回的是BGRA格式）
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img
    
    def screenshot_window(self, region=None):
        """截取指定窗口的图像"""
        window_rect = window_manager.get_window_rect()
        if not window_rect:
            return None
        
        if region:
            # 如果指定了区域，使用相对窗口的区域
            monitor = {
                "left": window_rect[0] + region[0],
                "top": window_rect[1] + region[1],
                "width": region[2] - region[0],
                "height": region[3] - region[1]
            }
        else:
            # 否则截取整个窗口
            monitor = {
                "left": window_rect[0],
                "top": window_rect[1],
                "width": window_rect[2] - window_rect[0],
                "height": window_rect[3] - window_rect[1]
            }
        
        # 截图
        img = np.array(self.sct.grab(monitor))
        # 转换为RGB格式
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img
    
    def capture_window_region(self, hwnd, region):
        """截取指定窗口的指定区域图像
        
        Args:
            hwnd: 窗口句柄
            region: 区域坐标 (x1, y1, x2, y2)
            
        Returns:
            numpy.ndarray: 截取的图像
        """
        # 获取窗口位置
        window_rect = window_manager.get_window_rect()
        if not window_rect:
            return None
        
        # 计算区域在屏幕上的位置
        x1, y1, x2, y2 = region
        screen_x1 = window_rect[0] + x1
        screen_y1 = window_rect[1] + y1
        screen_x2 = window_rect[0] + x2
        screen_y2 = window_rect[1] + y2
        
        # 计算区域大小
        width = screen_x2 - screen_x1
        height = screen_y2 - screen_y1
        
        # 使用mss截取指定区域
        monitor = {
            "top": screen_y1,
            "left": screen_x1,
            "width": width,
            "height": height
        }
        
        # 截图
        img = np.array(self.sct.grab(monitor))
        # 转换为RGB格式
        img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        return img
    
    def match_template(self, img, template_path, threshold=None):
        """模板匹配"""
        if threshold is None:
            threshold = config.TEMPLATE_MATCH_THRESHOLD
        
        # 加载模板
        template = cv2.imread(template_path)
        if template is None:
            return None
        
        # 模板匹配
        result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
        
        # 查找匹配结果
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        
        if max_val >= threshold:
            # 计算模板中心位置
            template_height, template_width = template.shape[:2]
            center_x = max_loc[0] + template_width // 2
            center_y = max_loc[1] + template_height // 2
            return (center_x, center_y, max_val)
        return None
    
    def color_detection(self, img, lower_color, upper_color):
        """颜色检测"""
        # 转换为HSV格式
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        
        # 创建颜色掩码
        mask = cv2.inRange(hsv, lower_color, upper_color)
        
        # 查找轮廓
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        if contours:
            # 找到最大的轮廓
            largest_contour = max(contours, key=cv2.contourArea)
            
            # 计算轮廓中心
            M = cv2.moments(largest_contour)
            if M["m00"] > 0:
                center_x = int(M["m10"] / M["m00"])
                center_y = int(M["m01"] / M["m00"])
                return (center_x, center_y)
        return None
    
    def preprocess_image(self, img):
        """图像预处理"""
        # 转换为灰度图
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # 高斯模糊
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # 边缘检测
        edges = cv2.Canny(blurred, 50, 150)
        
        return edges
    
    def show_image(self, img, title="Image"):
        """显示图像（调试用）"""
        if config.DEBUG_SHOW_IMAGE:
            cv2.imshow(title, img)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    
    def text_recognition(self, img, region=None):
        """图像文字识别
        
        Args:
            img: 输入图像
            region: 可选，指定识别区域 (x1, y1, x2, y2)
            
        Returns:
            识别到的文字，如果所有OCR引擎都不可用则返回空字符串
        """
        # 如果指定了区域，裁剪图像
        if region:
            x1, y1, x2, y2 = region
            # 确保区域在图像范围内
            x1 = max(0, x1)
            y1 = max(0, y1)
            x2 = min(img.shape[1], x2)
            y2 = min(img.shape[0], y2)
            # 裁剪图像
            img = img[y1:y2, x1:x2]
        
        # 优先使用EasyOCR
        if easylabel_available:
            try:
                # 使用EasyOCR进行文字识别
                result = reader.readtext(img)
                # 提取识别结果
                text = ' '.join([item[1] for item in result])
                # 去除空白字符
                text = text.strip()
                if config.DEBUG:
                    logger.debug(f"EasyOCR 识别结果: '{text}'")
                return text
            except Exception as e:
                if config.DEBUG:
                    logger.debug(f"EasyOCR 识别错误: {e}")
                # 如果EasyOCR失败，尝试使用Tesseract
        
        # 尝试使用Tesseract
        if tesseract_available:
            try:
                # 图像预处理
                # 对于中文识别，直接使用原始图像效果更好
                # 转换为灰度图
                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                
                # 文字识别（使用中文语言包，直接使用灰度图像）
                text = pytesseract.image_to_string(gray, lang='chi_sim')
                
                # 去除空白字符
                text = text.strip()
                if config.DEBUG:
                    logger.debug(f"Tesseract 识别结果: '{text}'")
                return text
            except Exception as e:
                if config.DEBUG:
                    logger.debug(f"Tesseract 识别错误: {e}")
        
        return ""
    
    def detect_popup(self, img):
        """检测游戏内弹窗区域
        
        Args:
            img: 输入图像
            
        Returns:
            弹窗区域坐标 (x1, y1, x2, y2)，如果没有检测到返回None
        """
        # 图像预处理
        # 转换为灰度图
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # 高斯模糊
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        
        # 边缘检测
        edges = cv2.Canny(blurred, 50, 150)
        
        # 查找轮廓
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # 过滤轮廓
        for contour in contours:
            # 计算轮廓面积
            area = cv2.contourArea(contour)
            
            # 过滤面积过小的轮廓
            if area < 10000:
                continue
            
            # 计算轮廓边界矩形
            x, y, w, h = cv2.boundingRect(contour)
            
            # 计算宽高比
            aspect_ratio = w / h
            
            # 过滤不符合弹窗比例的轮廓
            if aspect_ratio < 0.5 or aspect_ratio > 2:
                continue
            
            # 计算轮廓的坚实度（面积与边界矩形面积的比值）
            solidity = area / (w * h)
            
            # 过滤坚实度不符合的轮廓
            if solidity < 0.5:
                continue
            
            # 认为找到弹窗
            return (x, y, x + w, y + h)
        
        return None
    
    def save_image(self, img, path):
        """保存图像到指定路径
        
        Args:
            img: 要保存的图像
            path: 保存路径
        """
        try:
            cv2.imwrite(path, img)
            return True
        except Exception as e:
            if config.DEBUG:
                logger.debug(f"保存图像失败: {e}")
            return False

# 导出视觉识别实例
vision = Vision()
