"""Related-tools links shown at the bottom of every tool page (4 per page).

RELATED maps a tool slug to the 4 tools that page links to, most useful first.
A tool that is missing here (for example a new one) still gets 4 links:
build.py takes the tool's own "related" list first, then fills up with
tools from the same category, then with any other tools.
"""

RELATED = {
    "salary-to-hourly": ["hourly-to-salary", "raise-calculator", "overtime-pay-calculator", "time-card-calculator"],
    "hourly-to-salary": ["salary-to-hourly", "overtime-pay-calculator", "time-card-calculator", "raise-calculator"],
    "loan-payment-calculator": ["mortgage-calculator", "auto-loan-calculator", "credit-card-payoff-calculator", "simple-interest-calculator"],
    "compound-interest-calculator": ["savings-goal-calculator", "simple-interest-calculator", "apy-calculator", "cd-calculator"],
    "percentage-calculator": ["discount-calculator", "sales-tax-calculator", "fraction-calculator", "ratio-calculator"],
    "tip-calculator": ["percentage-calculator", "sales-tax-calculator", "discount-calculator", "fuel-cost-calculator"],
    "age-calculator": ["days-between-dates", "date-calculator", "retirement-savings-calculator", "bmi-calculator"],
    "days-between-dates": ["date-calculator", "age-calculator", "time-card-calculator", "savings-goal-calculator"],
    "mortgage-calculator": ["loan-payment-calculator", "rent-vs-buy-calculator", "auto-loan-calculator", "savings-goal-calculator"],
    "auto-loan-calculator": ["loan-payment-calculator", "sales-tax-calculator", "fuel-cost-calculator", "mortgage-calculator"],
    "credit-card-payoff-calculator": ["loan-payment-calculator", "savings-goal-calculator", "compound-interest-calculator", "percentage-calculator"],
    "savings-goal-calculator": ["compound-interest-calculator", "cd-calculator", "retirement-savings-calculator", "inflation-calculator"],
    "discount-calculator": ["percentage-calculator", "sales-tax-calculator", "tip-calculator", "paint-calculator"],
    "sales-tax-calculator": ["discount-calculator", "percentage-calculator", "auto-loan-calculator", "square-footage-calculator"],
    "overtime-pay-calculator": ["time-card-calculator", "time-duration-calculator", "hourly-to-salary", "raise-calculator"],
    "raise-calculator": ["salary-to-hourly", "hourly-to-salary", "inflation-calculator", "percentage-calculator"],
    "time-card-calculator": ["overtime-pay-calculator", "time-duration-calculator", "hourly-to-salary", "days-between-dates"],
    "date-calculator": ["days-between-dates", "age-calculator", "time-card-calculator", "savings-goal-calculator"],
    "fraction-calculator": ["percentage-calculator", "ratio-calculator", "discount-calculator", "grade-calculator"],
    "fuel-cost-calculator": ["auto-loan-calculator", "electricity-cost-calculator", "loan-payment-calculator", "sales-tax-calculator"],
    "retirement-savings-calculator": ["compound-interest-calculator", "savings-goal-calculator", "inflation-calculator", "raise-calculator"],
    "inflation-calculator": ["compound-interest-calculator", "raise-calculator", "retirement-savings-calculator", "savings-goal-calculator"],
    "bmi-calculator": ["calorie-calculator", "age-calculator", "percentage-calculator", "days-between-dates"],
    "calorie-calculator": ["bmi-calculator", "age-calculator", "percentage-calculator", "days-between-dates"],
    "gpa-calculator": ["grade-calculator", "percentage-calculator", "fraction-calculator", "days-between-dates"],
    "time-duration-calculator": ["time-card-calculator", "overtime-pay-calculator", "days-between-dates", "hourly-to-salary"],
    "ratio-calculator": ["fraction-calculator", "percentage-calculator", "discount-calculator", "tip-calculator"],
    "square-footage-calculator": ["paint-calculator", "concrete-calculator", "sales-tax-calculator", "discount-calculator"],
    "paint-calculator": ["square-footage-calculator", "concrete-calculator", "electricity-cost-calculator", "sales-tax-calculator"],
    "concrete-calculator": ["square-footage-calculator", "paint-calculator", "electricity-cost-calculator", "sales-tax-calculator"],
    "electricity-cost-calculator": ["fuel-cost-calculator", "concrete-calculator", "square-footage-calculator", "percentage-calculator"],
    "grade-calculator": ["gpa-calculator", "percentage-calculator", "fraction-calculator", "days-between-dates"],
    "cd-calculator": ["apy-calculator", "compound-interest-calculator", "savings-goal-calculator", "inflation-calculator"],
    "simple-interest-calculator": ["compound-interest-calculator", "loan-payment-calculator", "apy-calculator", "cd-calculator"],
    "rent-vs-buy-calculator": ["mortgage-calculator", "savings-goal-calculator", "loan-payment-calculator", "inflation-calculator"],
    "apy-calculator": ["cd-calculator", "compound-interest-calculator", "savings-goal-calculator", "loan-payment-calculator"],
}

COUNT = 4


def related_for(tool, tools):
    """Return COUNT tool dicts to link from `tool`'s page (never itself, no repeats)."""
    by_slug = {t["slug"]: t for t in tools}
    picks = []

    def add(slug):
        if slug in by_slug and slug != tool["slug"] and slug not in picks and len(picks) < COUNT:
            picks.append(slug)

    for s in RELATED.get(tool["slug"], []):
        add(s)
    for s in tool.get("related", []):
        add(s)
    for t in tools:
        if t["cat"] == tool["cat"]:
            add(t["slug"])
    for t in tools:
        add(t["slug"])
    return [by_slug[s] for s in picks]
