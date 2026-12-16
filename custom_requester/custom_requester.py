class CustomRequester:
    base_headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    def __init__(self, session, base_url):
        self.session = session
        self.base_url = base_url
        self.headers = self.base_headers.copy()
        self.session.headers.update(self.base_headers)

    def send_request(self, method, endpoint, data=None, params=None, expected_status=(200, 201)):
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, json=data, params=params)

        if isinstance(expected_status, int):
            expected_status = (expected_status,)

        if response.status_code not in expected_status:
            raise ValueError(
                f"Unexpected status code: {response.status_code}. Expected: {expected_status}"
            )

        return response

    def update_session_headers(self, headers: dict):
        self.session.headers.update(headers)