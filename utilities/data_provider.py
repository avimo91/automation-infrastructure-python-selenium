"""Data provider for data-driven testing."""

from utilities.common_ops import read_csv, get_data, BASE_PATH
import os

def get_search_test_data():
    """Load search test data from CSV. Returns list of tuples."""

    path = os.path.join(BASE_PATH, get_data('CsvLocation'))
    data = read_csv(path)
    return [tuple(row) for row in data]
