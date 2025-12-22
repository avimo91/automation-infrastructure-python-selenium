# Full Stack Automation Infrastructure

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.x-green?style=for-the-badge&logo=selenium&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-Framework-blueviolet?style=for-the-badge&logo=pytest&logoColor=white)
![Applitools](https://img.shields.io/badge/Visual_AI-Applitools-orange?style=for-the-badge)
![Allure](https://img.shields.io/badge/Reporting-Allure-yellow?style=for-the-badge)
![Build](https://img.shields.io/badge/Module-Web_Complete-success?style=for-the-badge)

## About The Project
This project demonstrates a robust, scalable, and modular **Test Automation Infrastructure** built from scratch using **Python** and **Selenium**. The architecture is designed to support **Full Stack Automation** covering Web, Mobile, API, Desktop, and Database testing within a single unified framework.

Currently, the **Web Module** is fully implemented. The infrastructure's capabilities are demonstrated on **Grafana** (a real-world observability platform), showcasing complex workflows and UI interactions.

---

## Architecture & Design Patterns
The infrastructure implements industry-standard design patterns to ensure maintainability and stability:

* **Page Object Model (POM):** Clear separation between test logic and UI elements.
* **Singleton & Factory Patterns:** Efficient management of Driver and Page instances (`manage_pages.py`).
* **Data-Driven Testing (DDT):** Decoupling of test data from code using **CSV files** and **XML configuration**.
* **Smart Wrappers:** Custom extensions (`Verifications` and `UiActions`) with automatic logging and error handling.
* **Visual AI:** Integration with **Applitools Eyes** for automated visual validation.
* **Resilience:** `EventFiringWebDriver` listener for deep logging and debugging of every browser action.

---

## Implemented Capabilities (Web Module)
The **Web Automation Module** is fully operational and includes the following components:

* **Infrastructure:** Driver Initialization, XML Configuration, Event Listeners.
* **Page Objects:** Complete mapping of Grafana (Login, Main, Menu, User Management).
* **Extensions:** Smart Assertions (`Verifications`) and UI Actions wrappers.
* **Workflows:** Complex business logic flows (e.g., `login_flow`, `create_user`).
* **Reporting:** Integrated Allure with automatic screenshot on failure.

---

## Project Roadmap
The framework is architected for modular expansion. Future development phases will include:

* **Mobile Automation:** Integration with Appium for testing Native Android Applications.
* **API Testing:** Dedicated layer for Server-Side Logic & Status Code validation.
* **Desktop & Electron:** Support for WinAppDriver to test Windows desktop applications.
* **CI/CD & Database:** Implementation of Jenkins Pipelines and SQL connectors for data verification.

---

## Tech Stack
* **Language:** Python 3.10+
* **Web Driver:** Selenium 4
* **Test Runner:** Pytest
* **Visual AI:** Applitools
* **Reporting:** Allure Report

---

## How to Run (Web Module)
1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/avimo91/Automation_Infrastructure_Project.git](https://github.com/avimo91/Automation_Infrastructure_Project.git)
    ```
2.  **Install requirements:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Setup Environment:**
    * **Install:** Download Grafana from the [Official Website](https://grafana.com/grafana/download).
    * **Start Server:** Ensure the Grafana service/process is **up and running**.
    * **Configuration:** Locate `data.example.xml`, rename it to `data.xml`, and ensure the URL matches your running server (default: `http://localhost:3000`).

4.  **Run Tests:**
    ```bash
    pytest test_cases/test_web.py --alluredir=./allure-results
    ```
5.  **View Report:**
    ```bash
    allure serve allure-results
    ```
