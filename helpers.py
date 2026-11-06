import json
import re
import time

from selenium.common.exceptions import WebDriverException


def retrieve_phone_code(driver) -> str:
    """Recupera el código SMS desde los registros de rendimiento de Chrome."""
    for attempt in range(10):
        logs = driver.get_log('performance')

        for log in reversed(logs):
            try:
                message = json.loads(log['message'])['message']

                if message['method'] != 'Network.responseReceived':
                    continue

                url = message['params']['response']['url']

                if 'api/v1/number?number' not in url:
                    continue

                request_id = message['params']['requestId']

                response = driver.execute_cdp_cmd(
                    'Network.getResponseBody',
                    {'requestId': request_id}
                )

                response_body = response['body']
                digits = re.findall(r'\d+', response_body)

                if digits:
                    return digits[0]

            except (
                WebDriverException,
                KeyError,
                ValueError,
                TypeError
            ):
                continue

        if attempt < 9:
            time.sleep(1)

    raise Exception(
        'No se pudo recuperar el código SMS desde los registros '
        'de rendimiento de Chrome.'
    )