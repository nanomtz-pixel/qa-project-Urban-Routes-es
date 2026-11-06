
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

import data
from helpers import retrieve_phone_code
from pages import UrbanRoutesPage


@pytest.fixture
def driver():
    options = Options()
    options.set_capability(
        'goog:loggingPrefs',
        {'performance': 'ALL'}
    )

    browser = webdriver.Chrome(options=options)
    browser.get(data.urban_routes_url)

    yield browser

    browser.quit()


@pytest.fixture
def page(driver):
    return UrbanRoutesPage(driver)


def prepare_route_and_comfort(page):
    page.set_route(
        data.address_from,
        data.address_to
    )
    page.click_request_taxi()
    page.click_comfort()


def register_phone(driver, page):
    page.click_phone_button()
    page.set_phone(data.phone_number)
    page.click_phone_next()

    sms_code = retrieve_phone_code(driver)

    page.set_phone_code(sms_code)
    page.click_code_confirm()


def open_card_form(driver, page):
    prepare_route_and_comfort(page)
    register_phone(driver, page)

    page.click_payment_method()
    page.click_add_card_option()


def add_card(driver, page):
    page.set_card_number(data.card_number)
    page.set_card_code(data.card_code)
    page.click_add_card()

    WebDriverWait(driver, 15).until(
        lambda browser: (
            'filled' in browser.find_element(
                *UrbanRoutesPage.payment_method_button
            ).get_attribute('class').split()
        )
    )


def test_configure_starting_route(page):
    page.set_route(
        data.address_from,
        data.address_to
    )

    assert page.get_from() == data.address_from
    assert page.get_to() == data.address_to


def test_select_comfort_tariff(driver, page):
    prepare_route_and_comfort(page)

    comfort = driver.find_element(
        *UrbanRoutesPage.comfort_tariff
    )

    assert 'active' in comfort.get_attribute('class').split()


def test_register_phone_number(driver, page):
    prepare_route_and_comfort(page)
    page.click_phone_button()
    page.set_phone(data.phone_number)

    phone_value = driver.find_element(
        *UrbanRoutesPage.phone_field
    ).get_attribute('value')

    assert phone_value == data.phone_number


def test_add_bank_card(driver, page):
    open_card_form(driver, page)
    add_card(driver, page)

    payment_method = driver.find_element(
        *UrbanRoutesPage.payment_method_button
    )

    assert 'filled' in payment_method.get_attribute('class').split()
    assert 'Tarjeta' in payment_method.text


def test_confirm_security_code(driver, page):
    open_card_form(driver, page)

    page.set_card_number(data.card_number)
    page.set_card_code(data.card_code)

    security_code = driver.find_element(
        *UrbanRoutesPage.card_code_field
    ).get_attribute('value')

    assert security_code == data.card_code


def test_send_message_to_driver(driver, page):
    prepare_route_and_comfort(page)
    register_phone(driver, page)

    page.set_comment(data.message_for_driver)

    message = driver.find_element(
        *UrbanRoutesPage.comment_field
    ).get_attribute('value')

    assert message == data.message_for_driver


def test_request_blanket_and_tissues(driver, page):
    prepare_route_and_comfort(page)
    register_phone(driver, page)

    page.select_blanket_and_tissues()

    blanket = driver.find_element(
        *UrbanRoutesPage.blanket_checkbox
    )

    assert blanket.is_selected()


def test_order_two_ice_creams(driver, page):
    prepare_route_and_comfort(page)
    register_phone(driver, page)

    page.select_two_ice_creams()

    ice_cream_count = driver.find_element(
        *UrbanRoutesPage.ice_cream_counter_value
    ).text

    assert ice_cream_count == '2'


def test_taxi_search_modal_appears(driver, page):
    prepare_route_and_comfort(page)
    register_phone(driver, page)

    open_card_form_after_phone = False

    page.click_payment_method()
    page.click_add_card_option()
    add_card(driver, page)
    page.close_payment_method()

    page.set_comment(data.message_for_driver)
    page.select_blanket_and_tissues()
    page.select_two_ice_creams()

    page.click_reserve_taxi()

    modal_title = WebDriverWait(driver, 15).until(
        expected_conditions.visibility_of_element_located(
            UrbanRoutesPage.order_header_title
        )
    )

    assert modal_title.text.strip() == 'Buscar automóvil'
