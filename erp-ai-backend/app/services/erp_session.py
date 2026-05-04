import requests
from app.core.config import ERP_BASE_URL, ERP_USERNAME, ERP_PASSWORD


class ERPSession:
    

    def __init__(self):
        self.base_url = ERP_BASE_URL
        self.username = ERP_USERNAME
        self.password = ERP_PASSWORD
        self.logged_in = False
        self.session = requests.Session()
        self.login()

    def login(self):
        url = f"{self.base_url}/api/method/login"

        payload = {
            "usr": self.username,
            "pwd": self.password
        }

        response = self.session.post(url, data=payload)
        if response.status_code == 200:
            self.logged_in = True
        if response.status_code != 200:
            raise Exception(f"ERP login failed: {response.text}")

    def get(self, endpoint: str, params=None):
        if not self.logged_in:
            self.login()
        response = self.session.get(f"{ERP_BASE_URL}{endpoint}", params=params)
        print(f"GET {endpoint} - Status: {response.status_code}")
        return response


erp_session = ERPSession()