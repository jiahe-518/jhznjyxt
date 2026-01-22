
"""工具函数模块"""
import os
import logging
from typing import List, Dict, Any, Optional
from datetime import datetime
import json


def setup_logging(log_level: str = 'INFO', log_file: Optional[str] = None):
    """配置日志记录
    
    Args:
        log_level: 日志级别
        log_file: 日志文件路径
    """
    level = getattr(logging, log_level.upper())
    
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    handlers = [logging.StreamHandler()]
    
    if log_file:
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        handlers.append(logging.FileHandler(log_file, encoding='utf-8'))
    
    logging.basicConfig(
        level=level,
        handlers=handlers,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )


def ensure_directory(path: str) -> str:
    """确保目录存在
    
    Args:
        path: 目录路径
        
    Returns:
        目录路径
    """
    os.makedirs(path, exist_ok=True)
    return path


def save_json(data: Dict, file_path: str) -> bool:
    """保存数据为JSON格式
    
    Args:
        data: 要保存的数据
        file_path: 文件路径
        
    Returns:
        是否成功
    """
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        logging.error(f'保存JSON失败: {e}')
        return False


def load_json(file_path: str) -> Optional[Dict]:
    """加载JSON文件
    
    Args:
        file_path: 文件路径
        
    Returns:
        加载的数据或None
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        logging.error(f'加载JSON失败: {e}')
        return None


def format_diff_report(differences: List[Dict]) -> str:
    """格式化差异报告
    
    Args:
        differences: 差异列表
        
    Returns:
        格式化的报告文本
    """
    if not differences:
        return '✅ 未发现差异'
    
    report = '发现的差异:
'
    report += '='*50 + '
'
    
    for i, diff in enumerate(differences, 1):
        report += f'{i}. {diff["field"]}
'
        report += f"   房产证: {diff['source']}
"
        report += f"   预评报告: {diff['target']}
"
        report += f"   差异类型: {diff['difference_type']}

"
    
    return report


def calculate_match_rate(source: Dict, target: Dict) -> float:
    """计算匹配率
    
    Args:
        source: 源数据
        target: 目标数据
        
    Returns:
        匹配率 (0-1)
    """
    source_fields = source.get('fields', {})
    target_fields = target.get('fields', {})
    
    all_fields = set(list(source_fields.keys()) + list(target_fields.keys()))
    if not all_fields:
        return 1.0
    
    matched = 0
    for field in all_fields:
        source_value = source_fields.get(field, '')
        target_value = target_fields.get(field, '')
        
        # 清理并比较
        source_clean = str(source_value).strip().replace(' ', '')
        target_clean = str(target_value).strip().replace(' ', '')
        
        if source_clean == target_clean:
            matched += 1
    
    return matched / len(all_fields)
