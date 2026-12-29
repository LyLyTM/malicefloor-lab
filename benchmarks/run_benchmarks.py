"""Print census tables for the Malice Floor abstract (arXiv:2612.44159)."""

import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from malicefloor_lab import core  # noqa: E402


def main() -> None:
    print("== 1. Micro-task protocol stated in the abstract ==")
    print(f"wage/task        = {core.wage_per_task()} USD (1 cent)")
    print(f"seconds/task     = {core.seconds_per_task()} s")
    print(f"screening/task   = {core.screening_cost_per_task()} USD "
          f"({float(core.screening_cost_per_task()) * 100:.4f} cents)")
    print(f"wedge tau        = {core.screening_wedge_tau()} "
          f"({float(core.screening_wedge_tau()) * 100:.2f}% of payroll)")
    print(f"total/submitted  = {core.total_cost_per_submitted()} USD")
    print(f"usable threshold = {core.usable_threshold()} = 22.22% (as printed)")

    print("\n== 2. Effective cost per usable task vs usable share ==")
    for u in [Fraction(1), Fraction(3, 4), Fraction(1, 2),
              Fraction(1, 4), Fraction(2, 9), Fraction(1, 10)]:
        mult = core.effective_multiplier(u)
        print(f"u={str(u):>5}  cost/usable={float(core.cost_per_usable(u)) * 100:7.4f}c"
              f"  multiplier={str(mult):>6} ({float(mult):.3f}x)"
              f"  parity advance={math.log2(float(mult)):.3f} halvings")

    print("\n== 3. Parity advance log2(1+tau) for wedge sizes ==")
    for tau in [Fraction(1, 10), Fraction(2, 9), Fraction(1, 4),
                Fraction(1, 2), Fraction(1), Fraction(3)]:
        print(f"tau={str(tau):>5} ({float(tau) * 100:6.2f}%)  "
              f"advance={core.parity_advance_halvings(tau):.4f} halvings")

    print("\n== 4. Threshold sensitivity (usable share) ==")
    for worker, screener in [(2, 8), (4, 8), (2, 16), (1, 8), (2, 4)]:
        t = core.threshold_sensitivity(Fraction(worker), Fraction(screener))
        print(f"worker ${worker}/hr, screener ${screener}/hr -> "
              f"threshold {t} ({float(t) * 100:.2f}%)")

    print("\n== 5. Unpaid-labor floor (screening only, toy) ==")
    for u in [Fraction(1), Fraction(1, 2), Fraction(1, 4)]:
        floor = core.unpaid_floor_per_usable(u)
        print(f"u={str(u):>5}  floor={float(floor) * 100:.4f} cents/usable task")

    print("\n== 6. Majority-voting toy: cost ~ wage^(1-2*alpha) ==")
    for alpha in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
        exp = core.voting_cost_exponent(alpha)
        fate = "vanishes" if exp > 0 else ("flat" if exp == 0 else "explodes")
        print(f"alpha={str(alpha):>4}  exponent={str(exp):>5}  cost {fate} as wage->0")
    for eps in [0.1, 0.05, 0.01]:
        print(f"eps={eps:<5} voters for 5% majority error (Hoeffding): "
              f"{core.voters_for_error(eps):,.0f}")

    print("\n== 7. Review-bill stall: q_R needed for M_R = M_min ==")
    m_min = core.screening_cost_per_task()
    for unit in [Fraction(1, 100), Fraction(1, 50), Fraction(1, 20)]:
        q = core.review_share_to_stall(m_min, unit)
        print(f"unit review cost {float(unit) * 100:.1f}c -> "
              f"stall at review share {q} ({float(q) * 100:.2f}%)")


if __name__ == "__main__":
    main()
