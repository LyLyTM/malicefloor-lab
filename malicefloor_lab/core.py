"""Exact-arithmetic census of the Malice Floor abstract (arXiv:2612.44159).

Only numbers stated in the abstract are used: micro-task wage USD 2/hr at
200 tasks/hr, one-second screening at USD 8/hr, usable-share threshold
22.22%, nine work categories, parity advance log2(1+tau) halvings, and
the review-bill stall condition M_R = q_R * u_R >= M_min.  Everything
else is exact rational arithmetic on those numbers, clearly labelled as
derived or toy-model output.  This does not reproduce the paper's model.
"""

from fractions import Fraction
import math

# --- Numbers stated in the abstract -------------------------------------
WAGE_PER_HOUR = Fraction(2)          # USD/hr, micro-task benchmark
TASKS_PER_HOUR = 200                 # tasks/hr
SCREEN_WAGE_PER_HOUR = Fraction(8)   # USD/hr, screener
SCREEN_SECONDS = Fraction(1)         # one-second screening
CATEGORIES = 9                       # work categories calibrated
THRESHOLD_REPORTED = Fraction(2222, 10000)  # 22.22% as printed


def wage_per_task() -> Fraction:
    """Nominal wage cost of one submitted task: exactly 1 cent."""
    return WAGE_PER_HOUR / TASKS_PER_HOUR


def seconds_per_task() -> Fraction:
    """18 seconds of worker time per task at 200 tasks/hr."""
    return Fraction(3600, TASKS_PER_HOUR)


def screening_cost_per_task() -> Fraction:
    """One second at USD 8/hr: 1/450 USD, about 0.2222 cents."""
    return SCREEN_WAGE_PER_HOUR * SCREEN_SECONDS / 3600


def screening_wedge_tau() -> Fraction:
    """Screening cost as a fraction of payroll: exactly 2/9.

    This is also the exact value behind the printed 22.22% threshold:
    screening cost per usable task exceeds the nominal wage per task
    once the usable share u satisfies (1/450)/u > 1/100, i.e. u < 2/9.
    """
    return screening_cost_per_task() / wage_per_task()


def usable_threshold() -> Fraction:
    """Usable share below which screening-per-usable exceeds the wage."""
    return screening_cost_per_task() / wage_per_task()


def total_cost_per_submitted() -> Fraction:
    """Wage + screening per submitted task: 11/900 USD (1.2222 cents)."""
    return wage_per_task() + screening_cost_per_task()


def cost_per_usable(usable_share: Fraction) -> Fraction:
    """Effective cost per usable task at a given usable share."""
    if not (0 < usable_share <= 1):
        raise ValueError("usable_share must be in (0, 1]")
    return total_cost_per_submitted() / usable_share


def effective_multiplier(usable_share: Fraction) -> Fraction:
    """Effective cost per usable task relative to the nominal 1 cent."""
    return cost_per_usable(usable_share) / wage_per_task()


def parity_advance_halvings(tau: Fraction) -> float:
    """log2(1+tau): how many machine-price halvings parity moves earlier."""
    if tau < 0:
        raise ValueError("tau must be non-negative")
    return math.log2(1 + float(tau))


def screening_pays_off(usable_without: Fraction, usable_with: Fraction) -> bool:
    """Toy break-even: screening must raise usable share by > 11/9x.

    Cost per usable without screening is (1/100)/u0; with screening it is
    (11/900)/u1.  Screening wins iff u1/u0 > 11/9, a 22.22% relative
    improvement in usable share.
    """
    return usable_with / usable_without > Fraction(11, 9)


def unpaid_floor_per_usable(usable_share: Fraction) -> Fraction:
    """Toy floor with zero wage: screening alone still costs (1/450)/u.

    A machine cheaper than this per usable task beats even unpaid labor
    under this protocol.
    """
    if not (0 < usable_share <= 1):
        raise ValueError("usable_share must be in (0, 1]")
    return screening_cost_per_task() / usable_share


def threshold_sensitivity(worker_wage: Fraction, screener_wage: Fraction,
                          tasks_per_hour: int = TASKS_PER_HOUR,
                          screen_seconds: Fraction = SCREEN_SECONDS) -> Fraction:
    """General usable-share threshold for other wage/protocol settings."""
    wage_task = worker_wage / tasks_per_hour
    screen_task = screener_wage * screen_seconds / 3600
    return screen_task / wage_task


def review_share_to_stall(m_min: Fraction, unit_review_cost: Fraction) -> Fraction:
    """Review share q_R at which M_R = q_R*u_R reaches M_min (stall)."""
    if unit_review_cost <= 0:
        raise ValueError("unit_review_cost must be positive")
    return m_min / unit_review_cost


def voting_cost_exponent(alpha: Fraction) -> Fraction:
    """Toy majority-voting scaling near random guessing.

    If accuracy margin eps ~ wage^alpha, Hoeffding needs n ~ eps^-2
    voters, so total voting cost ~ wage * n ~ wage^(1-2*alpha).  The
    cost vanishes as wage -> 0 iff alpha < 1/2, is flat at alpha = 1/2,
    and explodes for alpha > 1/2.
    """
    return 1 - 2 * alpha


def voters_for_error(eps: float, error: float = 0.05) -> float:
    """Hoeffding voter count for majority error <= `error` at margin eps."""
    if eps <= 0:
        raise ValueError("eps must be positive")
    return math.log(1 / error) / (2 * eps * eps)
