"""
CSV utilities for analytics import
"""

import csv
from io import StringIO
from typing import List, Dict, Any, Optional


def parse_csv_file(content: str) -> List[Dict[str, Any]]:
    """
    Парсит CSV контент и возвращает список словарей.
    
    Args:
        content: Строка с CSV данными
        
    Returns:
        Список словарей, где ключи - заголовки столбцов
    """
    if not content.strip():
        return []
    
    reader = csv.DictReader(StringIO(content))
    return list(reader)


def validate_csv_structure(
    data: List[Dict[str, Any]], 
    required_columns: List[str]
) -> tuple[bool, Optional[str]]:
    """
    Проверяет структуру CSV данных на наличие требуемых колонок.
    
    Args:
        data: Распарсенные CSV данные
        required_columns: Список обязательных колонок
        
    Returns:
        Кортеж (валидно, сообщение об ошибке)
    """
    if not data:
        return False, "CSV файл пуст"
    
    available_columns = set(data[0].keys())
    missing_columns = set(required_columns) - available_columns
    
    if missing_columns:
        return False, f"Отсутствуют колонки: {', '.join(missing_columns)}"
    
    return True, None
