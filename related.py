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
    "percentage-calculator": ["discount-calculator", "sales-tax-calculator", "fraction-calculator", "break-even-calculator"],
    "tip-calculator": ["percentage-calculator", "sales-tax-calculator", "discount-calculator", "fuel-cost-calculator"],
    "age-calculator": ["days-between-dates", "date-calculator", "retirement-savings-calculator", "bmi-calculator"],
    "days-between-dates": ["date-calculator", "age-calculator", "time-card-calculator", "savings-goal-calculator"],
    "mortgage-calculator": ["loan-payment-calculator", "rent-vs-buy-calculator", "debt-to-income-calculator", "auto-loan-calculator"],
    "auto-loan-calculator": ["loan-payment-calculator", "sales-tax-calculator", "fuel-cost-calculator", "mortgage-calculator"],
    "credit-card-payoff-calculator": ["loan-payment-calculator", "debt-to-income-calculator", "savings-goal-calculator", "compound-interest-calculator"],
    "savings-goal-calculator": ["compound-interest-calculator", "cd-calculator", "retirement-savings-calculator", "inflation-calculator"],
    "discount-calculator": ["percentage-calculator", "sales-tax-calculator", "unit-price-calculator", "markup-calculator"],
    "sales-tax-calculator": ["discount-calculator", "percentage-calculator", "auto-loan-calculator", "square-footage-calculator"],
    "overtime-pay-calculator": ["time-card-calculator", "time-duration-calculator", "time-clock-software-cost", "hourly-to-salary"],
    "time-clock-software-cost": ["time-card-calculator", "overtime-pay-calculator", "time-duration-calculator", "hourly-to-salary"],
    "raise-calculator": ["salary-to-hourly", "hourly-to-salary", "inflation-calculator", "percentage-calculator"],
    "time-card-calculator": ["overtime-pay-calculator", "time-duration-calculator", "time-clock-software-cost", "hourly-to-salary"],
    "date-calculator": ["days-between-dates", "age-calculator", "time-card-calculator", "savings-goal-calculator"],
    "fraction-calculator": ["percentage-calculator", "ratio-calculator", "discount-calculator", "grade-calculator"],
    "fuel-cost-calculator": ["auto-loan-calculator", "mileage-reimbursement-calculator", "electricity-cost-calculator", "loan-payment-calculator"],
    "retirement-savings-calculator": ["compound-interest-calculator", "savings-goal-calculator", "inflation-calculator", "raise-calculator"],
    "inflation-calculator": ["compound-interest-calculator", "raise-calculator", "retirement-savings-calculator", "savings-goal-calculator"],
    "bmi-calculator": ["calorie-calculator", "pace-calculator", "age-calculator", "percentage-calculator"],
    "calorie-calculator": ["bmi-calculator", "pace-calculator", "age-calculator", "percentage-calculator"],
    "pace-calculator": ["time-duration-calculator", "calorie-calculator", "bmi-calculator", "fuel-cost-calculator"],
    "cubic-feet-calculator": ["concrete-calculator", "mulch-calculator", "square-footage-calculator", "paint-calculator"],
    "mulch-calculator": ["cubic-feet-calculator", "square-footage-calculator", "concrete-calculator", "paint-calculator"],
    "unit-price-calculator": ["discount-calculator", "sales-tax-calculator", "percentage-calculator", "markup-calculator"],
    "gpa-calculator": ["grade-calculator", "percentage-calculator", "fraction-calculator", "days-between-dates"],
    "time-duration-calculator": ["time-card-calculator", "overtime-pay-calculator", "days-between-dates", "hourly-to-salary"],
    "ratio-calculator": ["fraction-calculator", "percentage-calculator", "discount-calculator", "tip-calculator"],
    "square-footage-calculator": ["paint-calculator", "concrete-calculator", "mulch-calculator", "cubic-feet-calculator"],
    "paint-calculator": ["square-footage-calculator", "concrete-calculator", "electricity-cost-calculator", "sales-tax-calculator"],
    "concrete-calculator": ["square-footage-calculator", "cubic-feet-calculator", "paint-calculator", "electricity-cost-calculator"],
    "electricity-cost-calculator": ["fuel-cost-calculator", "concrete-calculator", "square-footage-calculator", "percentage-calculator"],
    "grade-calculator": ["gpa-calculator", "percentage-calculator", "fraction-calculator", "days-between-dates"],
    "cd-calculator": ["apy-calculator", "compound-interest-calculator", "savings-goal-calculator", "inflation-calculator"],
    "simple-interest-calculator": ["compound-interest-calculator", "loan-payment-calculator", "apy-calculator", "cd-calculator"],
    "debt-to-income-calculator": ["mortgage-calculator", "credit-card-payoff-calculator", "loan-payment-calculator", "rent-vs-buy-calculator"],
    "break-even-calculator": ["markup-calculator", "percentage-calculator", "discount-calculator", "sales-tax-calculator"],
    "markup-calculator": ["break-even-calculator", "discount-calculator", "percentage-calculator", "sales-tax-calculator"],
    "mileage-reimbursement-calculator": ["fuel-cost-calculator", "auto-loan-calculator", "time-card-calculator", "overtime-pay-calculator"],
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


# Next-step cards right under the result: what the reader can work out next, by target tool.
# A tool that is missing here shows its short description instead.
NEXT_TEXT = {
    "salary-to-hourly": "See what a salary pays per hour",
    "hourly-to-salary": "Turn an hourly wage into yearly pay",
    "raise-calculator": "See what a raise adds to each check",
    "overtime-pay-calculator": "Add overtime to the week",
    "time-card-calculator": "Total the hours on a time card",
    "time-duration-calculator": "Count the hours between two times",
    "time-clock-software-cost": "Compare time clock app prices",
    "loan-payment-calculator": "Work out any loan payment",
    "mortgage-calculator": "Price out a monthly house payment",
    "auto-loan-calculator": "Price out a car payment",
    "credit-card-payoff-calculator": "Plan a way out of card debt",
    "compound-interest-calculator": "See how savings grow over time",
    "simple-interest-calculator": "Check a simple interest charge",
    "savings-goal-calculator": "Find the monthly amount to save",
    "retirement-savings-calculator": "Project a 401(k) balance",
    "inflation-calculator": "Adjust an amount for inflation",
    "cd-calculator": "See what a CD would pay",
    "apy-calculator": "Compare rates by APY",
    "rent-vs-buy-calculator": "Compare renting with buying",
    "debt-to-income-calculator": "Check your debt-to-income ratio",
    "break-even-calculator": "Find your break-even point",
    "markup-calculator": "Price an item from its cost",
    "mileage-reimbursement-calculator": "Work out a mileage claim",
    "percentage-calculator": "Work out any percentage",
    "discount-calculator": "Find a sale price",
    "sales-tax-calculator": "Add or remove sales tax",
    "tip-calculator": "Split a bill with tip",
    "fraction-calculator": "Add or multiply fractions",
    "ratio-calculator": "Scale a ratio up or down",
    "age-calculator": "Work out an exact age",
    "days-between-dates": "Count the days between dates",
    "date-calculator": "Find a date days or weeks away",
    "bmi-calculator": "Check an adult BMI",
    "calorie-calculator": "Estimate daily energy use",
    "gpa-calculator": "Work out a semester GPA",
    "grade-calculator": "Find the final exam score needed",
    "square-footage-calculator": "Measure the area first",
    "paint-calculator": "Estimate gallons of paint",
    "concrete-calculator": "Estimate bags of concrete",
    "electricity-cost-calculator": "See what a device costs to run",
    "fuel-cost-calculator": "Estimate gas for a trip",
    "pace-calculator": "Work out a running pace",
    "cubic-feet-calculator": "Measure the volume in cubic feet",
    "mulch-calculator": "Work out bags of mulch",
    "unit-price-calculator": "Compare prices per ounce",
}


def next_for(tool, tools):
    """The 3 tools on the next-step cards (the first 3 of related_for)."""
    return related_for(tool, tools)[:3]


def more_for(tool, tools):
    """4 other tools for the bottom of the page: the rest of the curated list, then the same category, then others."""
    shown = {tool["slug"], *(t["slug"] for t in next_for(tool, tools))}
    pool = related_for(tool, tools)[3:] + [t for t in tools if t["cat"] == tool["cat"]] + tools
    out = []
    for t in pool:
        if t["slug"] not in shown and t not in out:
            out.append(t)
    return out[:4]
