from enum import Enum


class SelectionStrategy(str, Enum):
    """
    Strategies for selecting the best AI model.
    """

    PRIORITY = "priority"

    LOCAL_FIRST = "local_first"

    CLOUD_FIRST = "cloud_first"

    LARGEST_CONTEXT = "largest_context"

    FASTEST = "fastest"

    LOWEST_COST = "lowest_cost"