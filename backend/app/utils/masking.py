"""
Masking utilities for sensitive data
"""


def mask_api_key(api_key: str, visible_chars: int = 4) -> str:
    """
    Маскирует API ключ, оставляя видимыми только последние символы.
    
    Args:
        api_key: Исходный API ключ
        visible_chars: Количество видимых символов в конце
        
    Returns:
        Замаскированный ключ вида sk-********abcd
    """
    if not api_key:
        return ""
    
    if len(api_key) <= visible_chars:
        return "*" * len(api_key)
    
    prefix = api_key[:-visible_chars]
    suffix = api_key[-visible_chars:]
    
    return f"{prefix[:2]}{'*' * (len(prefix) - 2)}{suffix}"
