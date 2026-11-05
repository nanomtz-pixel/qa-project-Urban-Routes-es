
import data
import json
import re
import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import (
    WebDriverException,
    TimeoutException
)
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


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


class UrbanRoutesPage:

    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    request_taxi_button = (
        By.XPATH,
        "//button[normalize-space()='Pedir un taxi']"
    )

    comfort_tariff = (
        By.XPATH,
        "//div[contains(@class, 'tcard') and .//div[contains(text(), 'Comfort')]]"
    )

    phone_button = (By.CSS_SELECTOR, '.np-button')
    phone_field = (By.ID, 'phone')

    phone_next_button = (
        By.XPATH,
        "//button[contains(@class, 'button') and normalize-space()='Siguiente']"
    )

    code_field = (By.ID, 'code')

    code_confirm_button = (
        By.XPATH,
        "//button[contains(@class, 'button') and normalize-space()='Confirmar']"
    )

    payment_method_button = (
        By.XPATH,
        "//div[contains(@class, 'pp-button') and .//div[normalize-space()='Método de pago']]"
    )

    add_card_option = (
        By.XPATH,
        "//div[contains(@class, 'pp-row') and .//div[normalize-space()='Agregar tarjeta']]"
    )

    card_number_field = (By.ID, 'number')

    card_code_field = (
        By.XPATH,
        "//form[.//input[@id='number']]//input[@id='code']"
    )

    add_card_button = (
        By.XPATH,
        "//form[.//input[@id='number']]//button[@type='submit']"
    )

    comment_field = (By.ID, 'comment')

    payment_method_close = (
        By.XPATH,
        "//div[contains(@class, 'modal')]"
        "//div[contains(@class, 'section') and contains(@class, 'active')]"
        "[.//div[normalize-space()='Método de pago']]"
        "//button[contains(@class, 'section-close')]"
    )

    payment_method_heading = (
        By.XPATH,
        "//div[contains(@class, 'modal')]"
        "//div[contains(@class, 'section') and contains(@class, 'active')]"
        "//div[normalize-space()='Método de pago']"
    )

    blanket_checkbox = (
        By.XPATH,
        "//div[contains(@class, 'r-type-switch') and .//div[normalize-space()='Manta y pañuelos']]//input[@type='checkbox']"
    )

    blanket_slider = (
        By.XPATH,
        "//div[contains(@class, 'r-type-switch') and .//div[normalize-space()='Manta y pañuelos']]//span[contains(@class, 'slider')]"
    )

    ice_cream_counter_value = (
        By.XPATH,
        "//div[contains(@class, 'r-type-group') "
        "and .//div[contains(@class, 'r-group-title') "
        "and normalize-space()='Cubeta de helado']]"
        "//div[contains(@class, 'r-type-counter') "
        "and .//div[contains(@class, 'r-counter-label') "
        "and normalize-space()='Helado']]"
        "//div[contains(@class, 'counter-value')]"
    )

    ice_cream_plus = (
        By.XPATH,
        "//div[contains(@class, 'r-type-group') "
        "and .//div[contains(@class, 'r-group-title') "
        "and normalize-space()='Cubeta de helado']]"
        "//div[contains(@class, 'r-type-counter') "
        "and .//div[contains(@class, 'r-counter-label') "
        "and normalize-space()='Helado']]"
        "//div[contains(@class, 'counter-plus')]"
    )

    ice_cream_minus = (
        By.XPATH,
        "//div[contains(@class, 'r-type-group') "
        "and .//div[contains(@class, 'r-group-title') "
        "and normalize-space()='Cubeta de helado']]"
        "//div[contains(@class, 'r-type-counter') "
        "and .//div[contains(@class, 'r-counter-label') "
        "and normalize-space()='Helado']]"
        "//div[contains(@class, 'counter-minus')]"
    )

    reserve_taxi_button = (
        By.CSS_SELECTOR,
        'button.smart-button'
    )

    order_header_title = (
        By.CSS_SELECTOR,
        '.order-header-title'
    )

    order_body = (
        By.CSS_SELECTOR,
        '.order-body'
    )

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, address):
        field = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.from_field
            )
        )
        field.clear()
        field.send_keys(address)

    def set_to(self, address):
        field = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.to_field
            )
        )
        field.clear()
        field.send_keys(address)

    def get_from(self):
        return self.driver.find_element(
            *self.from_field
        ).get_attribute('value')

    def get_to(self):
        return self.driver.find_element(
            *self.to_field
        ).get_attribute('value')

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.request_taxi_button
            )
        )

    def click_request_taxi(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.request_taxi_button
            )
        ).click()

    def click_comfort(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.comfort_tariff
            )
        ).click()

    def click_phone_button(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.phone_button
            )
        ).click()

    def set_phone(self, phone_number):
        field = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.phone_field
            )
        )

        field.clear()
        field.send_keys(phone_number)
        field.send_keys(Keys.TAB)

        def phone_is_valid(driver):
            current_field = driver.find_element(
                *self.phone_field
            )

            current_value = current_field.get_attribute('value')

            parent_class = current_field.find_element(
                By.XPATH, '..'
            ).get_attribute('class')

            return (
                current_value == phone_number
                and 'error' not in parent_class.split()
            )

        try:
            WebDriverWait(self.driver, 10).until(phone_is_valid)

        except TimeoutException:
            current_field = self.driver.find_element(
                *self.phone_field
            )

            current_value = current_field.get_attribute('value')

            parent_class = current_field.find_element(
                By.XPATH, '..'
            ).get_attribute('class')

            raise Exception(
                'El teléfono no superó la validación. '
                f'Valor introducido: {current_value}. '
                f'Clase del contenedor: {parent_class}'
            )

    def click_phone_next(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.phone_next_button
            )
        ).click()

    def set_phone_code(self, code):
        if not code:
            raise Exception('No se encontró el código SMS.')

        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.code_field
            )
        ).send_keys(code)

    def click_code_confirm(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.code_confirm_button
            )
        ).click()

    def click_payment_method(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method_button
            )
        ).click()

    def click_add_card_option(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_option
            )
        ).click()

    def set_card_number(self, card_number):
        number_input = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.card_number_field
            )
        )
        number_input.send_keys(card_number)

    def set_card_code(self, card_code):
        code_input = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.card_code_field
            )
        )
        code_input.send_keys(card_code)
        code_input.send_keys(Keys.TAB)

    def click_add_card(self):
        button = WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.add_card_button
            )
        )
        button.click()

    def set_comment(self, message):
        comment = WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.comment_field
            )
        )
        comment.clear()
        comment.send_keys(message)

    def close_payment_method(self):
        close_button = WebDriverWait(self.driver, 10).until(
            expected_conditions.element_to_be_clickable(
                self.payment_method_close
            )
        )

        close_button.click()

        WebDriverWait(self.driver, 10).until(
            expected_conditions.invisibility_of_element_located(
                self.payment_method_heading
            )
        )

    def select_blanket_and_tissues(self):
        checkbox = WebDriverWait(self.driver, 15).until(
            expected_conditions.presence_of_element_located(
                self.blanket_checkbox
            )
        )

        if not checkbox.is_selected():
            slider = WebDriverWait(self.driver, 15).until(
                expected_conditions.element_to_be_clickable(
                    self.blanket_slider
                )
            )
            slider.click()

        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.find_element(
                *self.blanket_checkbox
            ).is_selected()
        )

    def select_two_ice_creams(self):
        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.ice_cream_counter_value
            )
        )

        def get_count(driver):
            value = driver.find_element(
                *self.ice_cream_counter_value
            ).text
            return int(value)

        current_count = get_count(self.driver)

        while current_count < 2:
            plus_button = WebDriverWait(self.driver, 10).until(
                expected_conditions.element_to_be_clickable(
                    self.ice_cream_plus
                )
            )

            plus_button.click()

            WebDriverWait(self.driver, 10).until(
                lambda driver: get_count(driver) > current_count
            )

            current_count = get_count(self.driver)

        while current_count > 2:
            minus_button = WebDriverWait(self.driver, 10).until(
                expected_conditions.element_to_be_clickable(
                    self.ice_cream_minus
                )
            )

            minus_button.click()

            WebDriverWait(self.driver, 10).until(
                lambda driver: get_count(driver) < current_count
            )

            current_count = get_count(self.driver)

        if current_count != 2:
            raise Exception(
                f'La cantidad de helados no es 2. '
                f'Cantidad actual: {current_count}'
            )

    def click_reserve_taxi(self):
        button = WebDriverWait(self.driver, 15).until(
            expected_conditions.element_to_be_clickable(
                self.reserve_taxi_button
            )
        )
        button.click()

    def wait_for_driver_information(self, timeout=120):
        """Detecta el cambio del modal de búsqueda a la información del conductor."""

        WebDriverWait(self.driver, 15).until(
            expected_conditions.visibility_of_element_located(
                self.order_header_title
            )
        )

        initial_title = self.driver.find_element(
            *self.order_header_title
        ).text.strip()

        print(f'Estado inicial del modal: {initial_title}')

        try:
            new_title = WebDriverWait(
                self.driver,
                timeout,
                poll_frequency=1
            ).until(
                lambda driver: (
                    title
                    if (
                        title := driver.find_element(
                            *self.order_header_title
                        ).text.strip()
                    ) and title.lower() != 'buscar automóvil'
                    else False
                )
            )

            body_text = self.driver.find_element(
                *self.order_body
            ).text

            print(f'Nuevo estado del modal: {new_title}')
            print('Información del viaje y conductor:')
            print(body_text)

            return True

        except TimeoutException:
            print(
                'No apareció la información del conductor '
                f'dentro de los {timeout} segundos.'
            )
            return False


class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        options = Options()
        options.set_capability(
            'goog:loggingPrefs',
            {'performance': 'ALL'}
        )

        cls.driver = webdriver.Chrome(options=options)
        cls.driver.get(data.urban_routes_url)
        cls.routes_page = UrbanRoutesPage(cls.driver)

    def test_set_route(self):
        self.routes_page.set_route(
            data.address_from,
            data.address_to
        )

    def test_select_comfort(self):
        self.routes_page.click_request_taxi()
        self.routes_page.click_comfort()

        self.routes_page.click_phone_button()
        self.routes_page.set_phone(data.phone_number)

        self.routes_page.click_phone_next()

        code = retrieve_phone_code(self.driver)

        self.routes_page.set_phone_code(code)
        self.routes_page.click_code_confirm()

        self.routes_page.click_payment_method()
        self.routes_page.click_add_card_option()

        self.routes_page.set_card_number(data.card_number)
        self.routes_page.set_card_code(data.card_code)

        self.routes_page.click_add_card()
        self.routes_page.close_payment_method()

        self.routes_page.set_comment(data.message_for_driver)

        self.routes_page.select_blanket_and_tissues()
        self.routes_page.select_two_ice_creams()

        self.routes_page.click_reserve_taxi()

        driver_information_found = (
            self.routes_page.wait_for_driver_information(timeout=120)
        )

        if driver_information_found:
            print('Paso opcional: información del conductor detectada.')
        else:
            print(
                'Paso opcional: no se detectó información del conductor '
                'en esta ejecución.'
            )

    @classmethod
    def teardown_class(cls):
        if cls.driver:
            cls.driver.quit()
