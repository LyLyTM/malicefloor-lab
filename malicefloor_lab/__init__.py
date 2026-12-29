"""malicefloor-lab: exact-arithmetic census of arXiv:2612.44159 abstract."""

from .core import (  # noqa: F401
    CATEGORIES,
    SCREEN_SECONDS,
    SCREEN_WAGE_PER_HOUR,
    TASKS_PER_HOUR,
    THRESHOLD_REPORTED,
    WAGE_PER_HOUR,
    cost_per_usable,
    effective_multiplier,
    parity_advance_halvings,
    review_share_to_stall,
    screening_cost_per_task,
    screening_pays_off,
    screening_wedge_tau,
    seconds_per_task,
    threshold_sensitivity,
    total_cost_per_submitted,
    unpaid_floor_per_usable,
    usable_threshold,
    voters_for_error,
    voting_cost_exponent,
    wage_per_task,
)

__version__ = "0.1.0"
