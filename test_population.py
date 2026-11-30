
import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_world_population():

    # Launch Chrome in incognito mode
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)

    wait = WebDriverWait(driver, 30)

    url = (
        "https://www.theworldcounts.com/challenges/"
        "planet-earth/state-of-the-planet/"
        "world-population-clock-live"
    )

    try:
        # Step 1: Open the website
        driver.get(url)
        print("\nWebsite opened successfully")

        # Step 2: Locate population count using XPath
        population_xpath = (
            "//*[contains(@class,'counter') "
            "and string-length(normalize-space(text())) > 9]"
        )

        # Explicit wait
        wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, population_xpath)
            )
        )

        print("Population counter is displayed")
        print("Press CTRL+C to stop the execution\n")

        # Step 3: Extract live population continuously
        while True:
            population = wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, population_xpath)
                )
            ).text.strip()

            assert population, "Population count is empty"

            print(f"World Population Count: {population}", flush=True)

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nCTRL+C pressed by the user")
        print("Population monitoring stopped successfully")

    finally:
        driver.quit()
        print("Browser closed successfully")
