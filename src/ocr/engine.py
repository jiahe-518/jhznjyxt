
"""Tesseract OCR引擎集成模块
用于房产证等图片的文字识别和提取
"""
import os
import cv2
import pytesseract
from PIL import Image
import numpy as np
from typing import Dict, List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)

class TesseractOCREngine:
    """Tesseract OCR引擎封装类"""
    
    def __init__(self, tesseract_path: str = None, lang: str = 'chi_sim+eng'):
        """初始化OCR引擎
        
        Args:
            tesseract_path: Tesseract可执行文件路径
            lang: 识别语言，默认为简体中文+英文
        """
        if tesseract_path:
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
        self.lang = lang
        self._verify_installation()
    
    def _verify_installation(self):
        """验证Tesseract是否正确安装"""
        try:
            version = pytesseract.get_tesseract_version()
            logger.info(f"Tesseract version: {version}")
        except Exception as e:
            logger.error(f"Tesseract未正确安装: {e}")
            raise RuntimeError("请确保已安装Tesseract OCR引擎")
    
    def preprocess_image(self, image_path: str) -> np.ndarray:
        """图像预处理，提高OCR识别率
        
        Args:
            image_path: 图像文件路径
            
        Returns:
            处理后的图像数组
        """
        img = cv2.imread(image_path)
        if img is None:
            raise ValueError(f"无法读取图像: {image_path}")
        
        # 转为灰度图
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # 去噪
        denoised = cv2.fastNlMeansDenoising(gray, None, 10, 7, 21)
        
        # 二值化
        _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        return binary
    
    def recognize_text(self, image_path: str, preprocess: bool = True) -> str:
        """识别图像中的文字
        
        Args:
            image_path: 图像文件路径
            preprocess: 是否进行图像预处理
            
        Returns:
            识别出的文本内容
        """
        if preprocess:
            processed_img = self.preprocess_image(image_path)
            pil_img = Image.fromarray(processed_img)
        else:
            pil_img = Image.open(image_path)
        
        # OCR识别
        custom_config = r'--oem 3 --psm 6'
        text = pytesseract.image_to_string(pil_img, lang=self.lang, config=custom_config)
        
        return text.strip()
    
    def recognize_with_boxes(self, image_path: str, preprocess: bool = True) -> List[Dict]:
        """识别文字并返回位置信息
        
        Args:
            image_path: 图像文件路径
            preprocess: 是否进行图像预处理
            
        Returns:
            包含文字和位置信息的字典列表
        """
        if preprocess:
            processed_img = self.preprocess_image(image_path)
            pil_img = Image.fromarray(processed_img)
        else:
            pil_img = Image.open(image_path)
        
        custom_config = r'--oem 3 --psm 6'
        data = pytesseract.image_to_data(pil_img, lang=self.lang, config=custom_config, output_type=pytesseract.Output.DICT)
        
        results = []
        n_boxes = len(data['text'])
        for i in range(n_boxes):
            text = data['text'][i].strip()
            if text and int(data['conf'][i]) > 30:
                result = {
                    'text': text,
                    'confidence': int(data['conf'][i]),
                    'bbox': {
                        'left': data['left'][i],
                        'top': data['top'][i],
                        'width': data['width'][i],
                        'height': data['height'][i]
                    }
                }
                results.append(result)
        
        return results
    
    def extract_property_info(self, image_path: str) -> Dict:
        """从房产证图片中提取关键信息
        
        Args:
            image_path: 房产证图片路径
            
        Returns:
            提取的房产信息字典
        """
        text = self.recognize_text(image_path)
        results = self.recognize_with_boxes(image_path)
        
        info = {
            'raw_text': text,
            'confidence_scores': [r['confidence'] for r in results],
            'average_confidence': np.mean([r['confidence'] for r in results]) if results else 0,
            'word_count': len(results)
        }
        
        return info

def create_ocr_engine(tesseract_path: str = None) -> TesseractOCREngine:
    """创建OCR引擎实例
    
    Args:
        tesseract_path: Tesseract可执行文件路径
        
    Returns:
        TesseractOCREngine实例
    """
    return TesseractOCREngine(tesseract_path=tesseract_path)
