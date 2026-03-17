# Python Automation Framework (Web, API, Mobile)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.x-green?style=for-the-badge&logo=selenium&logoColor=white)
![Appium](https://img.shields.io/badge/Appium-Mobile-blue?style=for-the-badge&logo=appium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Framework-blueviolet?style=for-the-badge&logo=pytest&logoColor=white)
![Applitools](https://img.shields.io/badge/Visual_AI-Applitools-orange?style=for-the-badge)
![Allure](https://img.shields.io/badge/Reporting-Allure-yellow?style=for-the-badge)

## About The Project
This is a personal portfolio project demonstrating a multi-platform test automation framework built with Python. 
The goal of this project is to showcase a clean, modular architecture that handles Web, API, and Mobile testing within the same infrastructure. 

The web and API tests are running against a local instance of **Grafana** (using REST calls for the API), and the mobile tests are running against a sample **Mortgage Calculator** Android app.

## Key Features & Architecture
The framework is built with simplicity and maintainability in mind:
* **Page Object Model (POM):** UI elements and interactions are separated from the test logic.
* **Reusable Action Wrappers:** Custom extensions for Selenium and Appium actions (like clicks, waits, and swipes) to include error handling and automatic Allure reporting.
* **Data-Driven Testing:** Test configurations and data are managed externally using XML and CSV files.
* **Visual AI Testing:** Integration with Applitools Eyes for automated visual validation.
* **Unified Reporting:** All modules (Web, API, Mobile) generate visual reports using Allure, including screenshots on test failures.

## Project Structure
* `test_cases/` - Contains the actual Pytest classes (`test_web.py`, `test_api.py`, `test_mobile.py`).
* `page_objects/` - Web and Mobile page definitions mapping the UI elements.
* `workflows/` - Business logic sequences (e.g., login flow, create team flow) to keep tests short and readable.
* `extensions/` - Wrappers for UI actions, Mobile actions, API requests, and Assertions.
* `utilities/` - Generic helpers (configuration, waits, data handling, and enums).

## How to Run

1. **Clone & Install:**
   ```bash
   git clone https://github.com/avimo91/automation-infrastructure-python-selenium.git
   cd automation-infrastructure-python-selenium
   pip install -r requirements.txt
   ```

2. **Setup Environment:**
   * **Web & API:** Download Grafana from the [Official Website](https://grafana.com/grafana/download). Ensure the Grafana service/process is **up and running**.
   * **Mobile:** Ensure Appium Server is running (`http://localhost:4723/wd/hub`) and an Android emulator is active.
   * **Configuration:** Locate `data.example.xml`, rename it to `data.xml`, and ensure the URL matches your running server (default: `http://localhost:3000`).

3. **Run the Tests:**
   ```bash
   # Run Web Tests
   pytest test_cases/test_web.py --alluredir=./allure-results
   
   # Run Mobile Tests
   pytest test_cases/test_mobile.py --alluredir=./allure-results
   
   # Run API Tests
   pytest test_cases/test_api.py --alluredir=./allure-results
   ```

4. **Generate Report:**
   ```bash
   allure serve allure-results
   ```

## To Do / Roadmap
* Add Desktop application testing support (WinAppDriver).
* Add Database testing module.
* Integrate into a basic CI/CD pipeline (Jenkins/GitHub Actions).
