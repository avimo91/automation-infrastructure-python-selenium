"""Common utility functions for configuration, waiting, and data operations."""

import csv
import os
import time
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import test_cases.conftest as conf
import xml.etree.ElementTree as ET

BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get_data(node_name):
    """Reads and returns value from data.xml by node name."""

    root = ET.parse(os.path.join(BASE_PATH, 'configuration/data.xml')).getroot()
    return root.find(".//" + node_name).text


def get_time_stamp():
    """Returns current Unix timestamp for unique naming."""

    return time.time()


def wait(for_element, elem, expected_count=None):
    """Waits for element based on condition type: exists, displayed, or count."""

    if for_element == 'element_exists':
        WebDriverWait(conf.driver, 5).until(EC.presence_of_element_located((elem[0], elem[1])))
    elif for_element == 'element_displayed':
        WebDriverWait(conf.driver, 5).until(EC.visibility_of_element_located((elem[0], elem[1])))
    elif for_element == 'element_count':
        WebDriverWait(conf.driver, 5).until(
            lambda driver: len(driver.find_elements(elem[0], elem[1])) == expected_count
        )


def read_csv(file_name):
    """Reads CSV file and returns list of rows."""

    data = []
    with open(file_name, newline='') as file:
        reader = csv.reader(file)
        for row in reader:
            data.append(row)
        return data
