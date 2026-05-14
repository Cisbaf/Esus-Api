from typing import Dict
from api_service import ApiService

class EsusController:
    _instance = None

    def __new__(cls, api_service: ApiService = None):
        if cls._instance is None:
            if api_service is None:
                raise ValueError("api_service é obrigatório na primeira instanciação")
            
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False

        return cls._instance

    def __init__(self, api_service: ApiService = None):
        if self._initialized:
            return
        
        self.service = api_service
        self._initialized = True
        
    def get_json(self, body: Dict):
        response = self.service.post(body)
        if response.ok:
            return response.json()
        
        return None