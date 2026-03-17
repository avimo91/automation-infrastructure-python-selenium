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

class Save:
    """Save options for test flows."""

    YES = True
    NO = False

class Direction:
    """Swipe directions for mobile actions."""

    LEFT = 'left'
    RIGHT = 'right'
    UP = 'up'
    DOWN = 'down'