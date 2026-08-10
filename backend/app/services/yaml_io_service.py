"""
Сервис для импорта/экспорта YAML конфигураций
"""
from typing import Dict, Any
import yaml


class YamlIOService:
    """Сервис для работы с YAML файлами (импорт/экспорт без секретов)"""

    def export_config(self, data: Dict[str, Any]) -> str:
        """Экспортировать конфигурацию в YAML (без API ключей)"""
        # Удаляем секреты перед экспортом
        clean_data = self._remove_secrets(data)
        return yaml.dump(clean_data, allow_unicode=True, default_flow_style=False)

    def import_config(self, yaml_content: str) -> Dict[str, Any]:
        """Импортировать конфигурацию из YAML"""
        return yaml.safe_load(yaml_content)

    def _remove_secrets(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Удалить секреты из данных"""
        if not isinstance(data, dict):
            return data
        
        result = {}
        for key, value in data.items():
            if key in ["api_key", "encrypted_api_key", "secret", "password"]:
                continue
            elif isinstance(value, dict):
                result[key] = self._remove_secrets(value)
            elif isinstance(value, list):
                result[key] = [self._remove_secrets(item) if isinstance(item, dict) else item for item in value]
            else:
                result[key] = value
        return result
