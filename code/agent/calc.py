"""Atomic arithmetic used by tools, the verifier and the evaluator.

Formulas only. Nothing here ranks options, selects ads or allocates budget;
those decisions belong to the agent loop.
"""
import datetime as _dt
import math


def r2(x):
    if x is None:
        return None
    v = round(float(x) + 0.0, 2)
    return int(v) if v.is_integer() else v


def cost_per_outcome(spend, outcomes):
    if outcomes in (None, 0) or spend is None:
        return None
    return r2(float(spend) / float(outcomes))


def rate_pct(numerator, denominator):
    if numerator is None or not denominator:
        return None
    return r2(100.0 * float(numerator) / float(denominator))


def per_100(count, base):
    if count is None or not base:
        return None
    return r2(100.0 * float(count) / float(base))


def outcomes_per_100_usd(outcomes, spend):
    if outcomes is None or not spend:
        return None
    return r2(100.0 * float(outcomes) / float(spend))


def net_value(outcomes, value_per_outcome, spend=0.0, incentive_per_outcome=0.0):
    """outcomes * (value - incentive) - spend."""
    if outcomes is None or value_per_outcome is None:
        return None
    return r2(float(outcomes) * (float(value_per_outcome) - float(incentive_per_outcome or 0)) - float(spend or 0))


def meets_limit(value, operator, limit):
    if value is None or limit is None:
        return None
    v, lim = float(value), float(limit)
    if operator == "<=":
        return v <= lim + 1e-9
    if operator == "<":
        return v < lim
    if operator == ">=":
        return v >= lim - 1e-9
    if operator == ">":
        return v > lim
    return None


def max_numerator_within_limit(denominator, operator, limit_pct):
    """Largest count (for <=) or smallest count (for >=) that keeps count/denominator within the limit."""
    if not denominator or limit_pct is None:
        return None
    exact = float(denominator) * float(limit_pct) / 100.0
    if operator in ("<=",):
        return int(math.floor(exact + 1e-9))
    if operator == "<":
        f = math.floor(exact)
        return int(f - 1 if abs(exact - f) < 1e-9 else f)
    if operator == ">=":
        return int(math.ceil(exact - 1e-9))
    if operator == ">":
        c = math.ceil(exact)
        return int(c + 1 if abs(exact - c) < 1e-9 else c)
    return None


def pool(items):
    """Sum spend / outcomes / numerators / denominators across deliveries."""
    tot = {"spend_usd": 0.0, "outcomes": 0, "numerator": 0, "denominator": 0}
    for it in items:
        for k in tot:
            v = it.get(k)
            if v is not None:
                tot[k] += v
    tot["spend_usd"] = r2(tot["spend_usd"])
    tot["cost_per_outcome_usd"] = cost_per_outcome(tot["spend_usd"], tot["outcomes"])
    tot["rate_pct"] = rate_pct(tot["numerator"], tot["denominator"])
    return tot


def test_cost(arm_costs, fees=None):
    arms = [float(a) for a in (arm_costs or [])]
    fee_total = sum(float(f) for f in (fees or []))
    return r2(sum(arms) + fee_total)


def parse_date(s):
    return _dt.date.fromisoformat(str(s)[:10])


def add_days(date_str, days):
    return (parse_date(date_str) + _dt.timedelta(days=int(days))).isoformat()


def days_between(start, end):
    return (parse_date(end) - parse_date(start)).days


def ctr_pct(clicks, impressions):
    return rate_pct(clicks, impressions)
