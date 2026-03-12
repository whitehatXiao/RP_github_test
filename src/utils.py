"""
工具函数模块

提供常用的辅助函数
"""

import json
from datetime import datetime
from typing import Any, Dict, Optional


def format_timestamp(timestamp: Optional[float] = None) -> str:
    """
    格式化时间戳为可读字符串
    
    Args:
        timestamp: Unix 时间戳，默认为当前时间
        
    Returns:
        格式化的时间字符串
    """
    if timestamp is None:
        timestamp = datetime.now().timestamp()
    dt = datetime.fromtimestamp(timestamp)
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def pretty_print_json(data: Dict[str, Any], indent: int = 2) -> str:
    """
    美化输出 JSON 数据
    
    Args:
        data: 要格式化的字典数据
        indent: 缩进空格数，默认为 2
        
    Returns:
        格式化后的 JSON 字符串
    """
    return json.dumps(data, ensure_ascii=False, indent=indent)


def truncate_string(text: str, max_length: int = 50, suffix: str = "...") -> str:
    """
    截断字符串到指定长度
    
    Args:
        text: 原始字符串
        max_length: 最大长度
        suffix: 截断后缀
        
    Returns:
        截断后的字符串
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


if __name__ == "__main__":
    # 测试代码
    print(format_timestamp())
    print(pretty_print_json({"name": "测试", "value": 123}))
    print(truncate_string("这是一个很长的字符串，需要被截断"))
