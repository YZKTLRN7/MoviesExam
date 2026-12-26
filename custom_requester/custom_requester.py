import json
from pydantic import BaseModel
import os
import logging
from constants.constants import RED, GREEN, RESET


class CustomRequester:
    base_headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    def __init__(self, session, base_url):
        self.session = session
        self.base_url = base_url
        self.headers = self.base_headers.copy()
        self.session.headers = self.base_headers.copy()
        self.logger = logging.getLogger(__name__)

    def send_request(self, method, endpoint, data=None, params=None, expected_status=(200, 201)):
        url = f"{self.base_url}{endpoint}"

        if isinstance(data, BaseModel):
            data = json.loads(data.model_dump_json(exclude_unset=True))

        response = self.session.request(method, url, json=data, params=params)
        self.log_request_and_response(response)

        if isinstance(expected_status, int):
            expected_status = (expected_status,)

        if response.status_code not in expected_status:
            raise ValueError(
                f"Unexpected status code: {response.status_code}. Expected: {expected_status}"
            )

        return response

    def update_session_headers(self, headers: dict):
        self.session.headers.update(headers)

    def log_request_and_response(self, response):
        try:
            request = response.request

            headers = " \\\n".join([
                f"-H '{header}: {'***' if header.lower() == 'authorization' else value}'"
                for header, value in request.headers.items()
            ])

            full_test_name = (
                f"pytest {os.environ.get('PYTEST_CURRENT_TEST', '').replace(' (call)', '')}"
            )

            body = ""
            if hasattr(request, 'body') and request.body is not None:
                if isinstance(request.body, bytes):
                    body = request.body.decode('utf-8')
                elif isinstance(request.body, str):
                    body = request.body

                try:
                    body_data = json.loads(body)

                    if isinstance(body_data, dict):
                        for field in ("password", "passwordRepeat"):
                            if field in body_data:
                                body_data[field] = "***"

                    body = json.dumps(body_data, ensure_ascii=False)

                except (json.JSONDecodeError, TypeError):
                    pass

                if body and body != '{}':
                    body = f"-d '{body}' \n"

            self.logger.info(
                f"{GREEN}{full_test_name}{RESET}\n"
                f"curl -X {request.method} '{request.url}' \\\n"
                f"{headers} \\\n"
                f"{body}"
            )

            response_status = response.status_code
            if not response.ok:
                response_data = response.text
                self.logger.info(
                    f"\tRESPONSE:"
                    f"\nSTATUS_CODE: {RED}{response_status}{RESET}"
                    f"\nDATA: {RED}{response_data}{RESET}"
                )

        except Exception as e:
            self.logger.info(f"\nLogging went wrong: {e.__class__.__name__} - {e}")