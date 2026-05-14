from typing import Dict
from fastapi import APIRouter
from controller import EsusController

router = APIRouter()
esus_controller = EsusController()

@router.post("/json")
async def response_for_json(body: Dict):
    json = esus_controller.get_json(body)
    if json:
        return json
    

