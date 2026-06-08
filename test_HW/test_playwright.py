from typing import Literal

from playwright.sync_api import Page, expect
import pytest


@pytest.mark.only
def test_current_page(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    page.wait_for_timeout(3*1000)
    subscription_title = page.locator("[class='subscription-title']")
    grace_title = page.locator('.period-section')

    expect(page).to_have_url(url)
    expect(subscription_title).to_be_visible()
    expect(grace_title).to_be_visible()


@pytest.mark.only
def test_valid_promo_always(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    expect(page.locator('.promo-section')).to_be_visible()
    promo = "ALWAYS"
    page.get_by_test_id("promo-input").fill(promo)
    page.get_by_test_id("promo-apply-btn").click()
    page.wait_for_timeout(3*1000)
    
    expect(page.get_by_test_id("promo-message")).to_be_visible()


@pytest.mark.only
def test_valid_promo_basic(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    expect(page.locator('.promo-section')).to_be_visible()
    promo = "BASIC199"
    page.get_by_test_id("tariff-basic").click()
    page.get_by_test_id("promo-input").fill(promo)
    page.get_by_test_id("promo-apply-btn").click()
    page.wait_for_timeout(3*1000)
    
    expect(page.get_by_test_id("promo-message")).to_be_visible()    


@pytest.mark.only
@pytest.mark.parametrize("promo", ["BASIC199", "WELCOME10"])
def test_not_valid_promo(page: Page, promo: Literal['BASIC199'] | Literal['WELCOME10']):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    expect(page.locator('.promo-section')).to_be_visible()
    page.get_by_test_id("promo-input").fill(promo)
    page.get_by_test_id("promo-apply-btn").click()
    page.wait_for_timeout(3*1000)
    
    expect(page.locator("text= Промокод применён")).to_be_visible()


@pytest.mark.only
def test_valid_card(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    card_number = "4111 1111 1111 1111"
    expiry_date = "1126"
    CVV = "333"
    page.get_by_test_id("card-number").fill(card_number)
    page.get_by_test_id("card-expiry").fill(expiry_date)
    page.get_by_test_id("card-cvv").fill(CVV)
    page.get_by_test_id("pay-button").click()
    page.wait_for_timeout(3*1000)   
    
    expect(page.get_by_test_id("success-modal")).to_be_visible()              

@pytest.mark.only
def test_valid_mastercard(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    card_number = "5555 5555 5555 4444"
    expiry_date = "1126"
    CVV = "333"
    page.get_by_test_id("card-number").fill(card_number)
    page.get_by_test_id("card-expiry").fill(expiry_date)
    page.get_by_test_id("card-cvv").fill(CVV)
    expect(page.locator(".card-brand")).to_be_visible()
    page.get_by_test_id("pay-button").click()
    page.wait_for_timeout(3*1000)   
    
    expect(page.get_by_test_id("success-modal")).to_be_visible()


@pytest.mark.only
def test_valid_xfrek_card(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    card_number = "3782 822463 10005"
    expiry_date = "1126"
    CVV = "3333"
    page.get_by_test_id("card-number").fill(card_number)
    page.get_by_test_id("card-expiry").fill(expiry_date)
    page.get_by_test_id("card-cvv").fill(CVV)
    expect(page.locator(".card-brand")).to_be_visible()
    page.get_by_test_id("pay-button").click()
    page.wait_for_timeout(3*1000)   
    
    expect(page.get_by_test_id("success-modal")).to_be_visible()    


@pytest.mark.only
def test_no_valid_card(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    card_number = "4000 0000 0000 0002"
    expiry_date = "1126"
    CVV = "333"
    page.get_by_test_id("card-number").fill(card_number)
    page.get_by_test_id("card-expiry").fill(expiry_date)
    page.get_by_test_id("card-cvv").fill(CVV)
    expect(page.locator(".card-brand")).to_be_visible()
    page.get_by_test_id("pay-button").click()
    page.wait_for_timeout(3*1000)   
    
    expect(page.locator("text= Карта отклонена")).to_be_visible()       


@pytest.mark.only1
def test_no_money_card(page: Page):
    url = "http://localhost:3000/automation-lab/subscription"
    page.goto(url)
    card_number = "4000 0000 0000 9995"
    expiry_date = "1126"
    CVV = "333"
    page.get_by_test_id("card-number").fill(card_number)
    page.get_by_test_id("card-expiry").fill(expiry_date)
    page.get_by_test_id("card-cvv").fill(CVV)
    expect(page.locator(".card-brand")).to_be_visible()
    page.get_by_test_id("pay-button").click()
    page.wait_for_timeout(3*1000)   
    
    expect(page.locator("text= Недостаточно средств на карте")).to_be_visible()