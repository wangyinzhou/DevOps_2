import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.mark.skip(reason="需要本机安装 ChromeDriver 并运行 Flask 服务")
def test_login_page_title():
    options = Options()
    options.add_argument("--headless=new")
    driver = webdriver.Chrome(options=options)
    driver.get("http://127.0.0.1:5000/login")
    assert "Mock CPE" in driver.title
    driver.quit()
