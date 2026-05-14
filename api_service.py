from typing import Dict
import requests
from requests.auth import HTTPBasicAuth


class ApiService:

    def __init__(self, url: str, username: str, password: str):
        self.url = url
        self.auth = HTTPBasicAuth(username, password)

    def post(self, body: Dict):
        return requests.post(
            self.url,
            json=body,
            auth=self.auth
        )

