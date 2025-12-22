"""Enumerations and constants for the framework."""

class For:
    """Wait condition types for explicit waits."""


    ELEMENT_EXISTS = 'element_exists'
    ELEMENT_DISPLAYED = 'element_displayed'
    ELEMENT_COUNT = 'element_count'


class DeleteBy:
    """Deletion method identifiers for Grafana dashboards."""

    USER = 'user'
    INDEX = 'index'