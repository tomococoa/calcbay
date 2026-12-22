"""Longer explanations for the first 20 tools (appended to each tool's `content` by build.py).

Every figure below is computed in this file with the same formula the page's calculator uses,
so a table can never drift away from the tool. Do not type example results by hand: compute them.
"""
import datetime as _d
from decimal import Decimal, ROUND_HALF_UP


def m(v, d=2):
    # half-cents round up, as the calculators (and shops) do; round(v, 9) removes float noise
    q = Decimal(repr(round(v, 9))).quantize(Decimal(1).scaleb(-d), ROUND_HALF_UP)
    return f"${q:,}"


def n(v, d=0):
    return f"{v:,.{d}f}"


def table(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def link(slug, text):
    return f'<a href="../{slug}/">{text}</a>'


def pay(L, apr, months):
    r = apr / 1200
    return L * r / (1 - (1 + r) ** -months) if r else L / months


def grow(P, C, apr, years, per=12):
    er = (1 + apr / 100 / per) ** (per / 12) - 1
    b = P
    for _ in range(round(years * 12)):
        b = b * (1 + er) + C
    return b


def payoff(B, apr, P):
    r, k, i = apr / 1200, 0, 0.0
    while B > 0.005:
        it = B * r
        i += it
        B = B + it - P
        k += 1
    return k, i


def deposit(goal, have, apr, months):
    r = apr / 1200
    g = (1 + r) ** months
    return (goal - have * g) * r / (g - 1) if r else (goal - have) / months


def add_months(d, k):
    y, mo = divmod(d.month - 1 + k, 12)
    y, mo = d.year + y, mo + 1
    last = (_d.date(y + mo // 12, mo % 12 + 1, 1) - _d.timedelta(1)).day
    return _d.date(y, mo, min(d.day, last))


def add_business(d, k):
    while k:
        d += _d.timedelta(1)
        if d.weekday() < 5:
            k -= 1
    return d


def weekdays(a, b):  # a inclusive, b exclusive
    return sum((a + _d.timedelta(i)).weekday() < 5 for i in range((b - a).days))


def ds(d):
    return f"{d:%B} {d.day}, {d.year}"


EXTRA = {}

# ---- salary-to-hourly
EXTRA["salary-to-hourly"] = (
    "<h3>Common salaries as an hourly wage</h3><p>All rows assume 52 paid weeks. The second column is a 40-hour week (2,080 hours a year) and the third a 37.5-hour week (1,950 hours a year), which is common where a half-hour lunch is unpaid.</p>"
    + table(["Annual salary", "40 h/week", "37.5 h/week", "Biweekly paycheck"],
            [[m(s, 0), m(s / 2080), m(s / 1950), m(s / 26)] for s in (35000, 45000, 55000, 70000, 85000, 100000)])
    + f"<h3>When the hours matter more than the salary</h3><p>Two offers with the same salary can pay very differently per hour. A {m(70000, 0)} job at 40 hours a week is {m(70000/2080)} an hour. If the same job regularly takes 50 hours, it is {m(70000/2600)} an hour, less than a {m(60000, 0)} job that really is 40 hours ({m(60000/2080)}). Enter the hours you expect to work, not only the hours in the contract, to compare offers fairly.</p>"
    + f"<h3>Comparing a salary with contract work</h3><p>An hourly contract rate often has to cover things an employer would otherwise provide, such as paid leave and part of the health insurance premium. A simple first step is to lower the weeks: a contractor who bills 46 weeks a year needs {m(60000/(40*46))} an hour to gross {m(60000, 0)}, compared with {m(60000/2080)} for an employee paid for all 52 weeks. Then add the yearly cost of any benefits you would pay for yourself.</p>"
    + f"<p>Going the other way? Use the {link('hourly-to-salary', 'hourly to salary calculator')}, or see what a pay increase is worth with the {link('raise-calculator', 'raise calculator')}.</p>")

# ---- hourly-to-salary
EXTRA["hourly-to-salary"] = (
    "<h3>Hourly wage to salary table</h3><p>Full-time figures use 40 hours a week for 52 weeks. The last column shows a 30-hour week for part-time comparison.</p>"
    + table(["Hourly wage", "Yearly (40 h)", "Monthly (40 h)", "Yearly (30 h)"],
            [[m(r), m(r * 2080, 0), m(r * 2080 / 12), m(r * 1560, 0)] for r in (15, 18, 20, 22, 25, 30, 40)])
    + f"<h3>Why a month is not four weeks</h3><p>Multiplying a weekly paycheck by four understates monthly income, because most months are longer than 28 days. A year has 52 weeks and 12 months, so the average month has about {52/12:.2f} weeks. At $20 an hour, four weeks is {m(20*40*4, 0)}, but the true monthly average is {m(20*2080/12)}. If you are paid every two weeks, two months a year usually have a third paycheck, which is where the difference shows up.</p>"
    + f"<h3>What unpaid time off costs</h3><p>Each unpaid week removes one week of pay. At $25 an hour and 40 hours, that is {m(1000, 0)} a week, so taking two unpaid weeks lowers yearly income from {m(25*2080, 0)} to {m(25*2000, 0)}. Set the weeks field to 50 to see it for your own rate.</p>"
    + "<h3>Irregular schedules</h3><p>If your hours change from week to week, add up the hours on your last eight to twelve pay stubs and divide by the number of weeks. Using that average gives a better yearly estimate than using your busiest or quietest week. Keep overtime hours separate, because they are paid at a different rate.</p>"
    + f"<p>For a single week with overtime or double time, use the {link('overtime-pay-calculator', 'overtime pay calculator')}. To total clock-in and clock-out times first, use the {link('time-card-calculator', 'time card calculator')}.</p>")

# ---- loan-payment-calculator
_L = 25000
_p60 = pay(_L, 7.5, 60)
_r = 0.075 / 12
_rows, _b = [], _L
for _k in range(1, 61):
    _i = _b * _r
    _pr = _p60 - _i
    _b -= _pr
    if _k in (1, 12, 24, 36, 48, 60):
        _rows.append([str(_k), m(_i), m(_pr), m(abs(_b))])
_kx, _ix = payoff(_L, 7.5, _p60 + 50)
EXTRA["loan-payment-calculator"] = (
    f"<h3>Where each payment goes</h3><p>The payment stays the same, but its make-up changes. Interest is charged on the remaining balance, so early payments contain the most interest. For the {m(_L, 0)} loan at 7.5% over 60 months:</p>"
    + table(["Payment #", "Interest", "Principal", "Balance left"], _rows)
    + f"<h3>Rate and term side by side</h3><p>Monthly payment on {m(_L, 0)}, with total interest in brackets:</p>"
    + table(["APR", "3 years", "5 years", "7 years"],
            [[f"{a}%"] + [f"{m(pay(_L, a, t))} ({m(pay(_L, a, t) * t - _L, 0)})" for t in (36, 60, 84)] for a in (5, 7.5, 10, 15)])
    + f"<h3>What an extra $50 a month does</h3><p>Paying {m(_p60 + 50)} instead of {m(_p60)} on the same loan clears it in {_kx} payments instead of 60 and cuts total interest from about {m(_p60*60-_L, 0)} to about {m(_ix, 0)}. This assumes the lender applies the extra amount to principal and charges no prepayment penalty; check both in your loan agreement.</p>"
    + f"<p>Buying a car or a home? The {link('auto-loan-calculator', 'auto loan calculator')} handles trade-ins and sales tax, and the {link('mortgage-calculator', 'mortgage calculator')} adds property tax and insurance.</p>")

# ---- compound-interest-calculator
_early = grow(grow(0, 200, 6, 10), 0, 6, 20)
_late = grow(0, 200, 6, 20)
EXTRA["compound-interest-calculator"] = (
    "<h3>How the balance builds over time</h3><p>Starting with $10,000 and adding $200 a month at 6% compounded monthly:</p>"
    + table(["After", "Total deposited", "Interest earned", "Balance"],
            [[f"{y} years", m(10000 + 2400 * y, 0), m(grow(10000, 200, 6, y) - 10000 - 2400 * y, 0), m(grow(10000, 200, 6, y), 0)] for y in (5, 10, 15, 20, 30)])
    + "<p>In the early years most of the balance is your own deposits. Later the interest column overtakes them, because each year's interest is earned on a larger amount.</p>"
    + f"<h3>Starting early vs saving longer</h3><p>One saver deposits $200 a month for 10 years, then stops and leaves the money for another 20 years. A second saver waits 10 years, then deposits $200 a month for 20 years. At a constant 6%, the first ends with about {m(_early, 0)} after depositing $24,000, and the second with about {m(_late, 0)} after depositing $48,000. Time in the account matters as much as the amount put in.</p>"
    + "<h3>How sensitive the result is to the rate</h3>"
    + table(["Annual rate", "Balance after 20 years"], [[f"{a}%", m(grow(10000, 200, a, 20), 0)] for a in (2, 4, 6, 8)])
    + "<p>Small changes in the rate make a large difference over long periods, so try a low and a high rate instead of relying on one number. Fees work in the same way: a 1% yearly fee has about the same effect as a rate that is 1 percentage point lower.</p>"
    + f"<p>To work backward from a target amount, use the {link('savings-goal-calculator', 'savings goal calculator')}. To see what a future balance would buy, compare it with the {link('inflation-calculator', 'inflation calculator')}.</p>")

# ---- percentage-calculator
EXTRA["percentage-calculator"] = (
    "<h3>Percent, decimal and fraction equivalents</h3><p>Knowing a few of these by heart makes most everyday percentages quick to estimate.</p>"
    + table(["Percent", "Decimal", "Fraction", "Of 240"],
            [[f"{a}%", dec, fr, n(240 * v, 0)] for a, dec, fr, v in
             (("5", "0.05", "1/20", .05), ("10", "0.1", "1/10", .1), ("12.5", "0.125", "1/8", .125), ("20", "0.2", "1/5", .2), ("25", "0.25", "1/4", .25), ("33.33", "0.3333", "1/3", 1 / 3), ("50", "0.5", "1/2", .5), ("75", "0.75", "3/4", .75))])
    + f"<h3>Finding the original number</h3><p>To undo a percentage change, divide; do not subtract the same percentage. If a price is $92 after a 15% increase, the original was 92 ÷ 1.15 = {m(92/1.15, 0)}. Subtracting 15% of 92 gives {m(92*.85)}, which is wrong because the 15% was taken from the smaller starting price. After a 20% decrease to $92, the original was 92 ÷ 0.80 = {m(92/.8, 0)}.</p>"
    + f"<h3>Several changes in a row</h3><p>Multiply the factors instead of adding the percentages. A 10% rise followed by a 5% rise is 1.10 × 1.05 = {1.1*1.05:.3f}, a total increase of {(1.1*1.05-1)*100:.1f}%, not 15%. A 10% rise followed by a 10% fall is 1.10 × 0.90 = {1.1*.9:.2f}, so you end up 1% below where you began.</p>"
    + "<h3>A shortcut worth remembering</h3><p>X% of Y is always the same as Y% of X. If 8% of 50 looks awkward, work out 50% of 8 instead: the answer to both is 4.</p>"
    + "<h3>Averaging percentages</h3><p>You can only average two percentages directly when they come from groups of the same size. If 90% of 10 people and 50% of 90 people agree, that is 9 + 45 = 54 people out of 100, or 54%, while the plain average of the two percentages would be 70%.</p>"
    + f"<p>For shopping, the {link('discount-calculator', 'discount calculator')} handles stacked offers and the {link('sales-tax-calculator', 'sales tax calculator')} adds or removes tax.</p>")

# ---- tip-calculator
EXTRA["tip-calculator"] = (
    "<h3>Tip amounts at a glance</h3>"
    + table(["Bill", "15%", "18%", "20%", "25%"], [[m(b, 0)] + [m(b * t / 100) for t in (15, 18, 20, 25)] for b in (20, 35, 50, 75, 100, 150)])
    + f"<h3>Tipping before or after tax: how much does it change?</h3><p>Less than most people expect. Take an {m(80, 0)} meal with 8% sales tax, so the bill shows {m(86.4)}. A 20% tip on the pre-tax amount is {m(16)}. On the full bill it is {m(17.28)}, a difference of {m(1.28)}. To tip on the pre-tax amount here, type the subtotal from the receipt instead of the total.</p>"
    + "<h3>Check for a service charge first</h3><p>Some restaurants add a service charge or automatic gratuity, often for larger groups. Look for a line such as “gratuity” or “service charge” above the total before you add a tip, so that you do not tip twice without meaning to. If the wording is not clear, ask whether the charge goes to the staff.</p>"
    + f"<h3>Splitting an uneven bill: an example</h3><p>Three friends share a $90 bill, but their own orders were $20, $30 and $40. With an 18% tip the total is {m(90*1.18)}. An even split is {m(90*1.18/3)} each. By order, they would pay {m(20*1.18)}, {m(30*1.18)} and {m(40*1.18)}. To do this with the calculator, set the number of people to 1 and enter one person's order at a time.</p>"
    + "<h3>How rounding works here</h3><p>“Round up to $1” rounds each person's share up to the next whole dollar. The extra goes on top of the tip, and the “Total if rounded” row shows the full amount the table will pay.</p>"
    + f"<p>Need the tax on its own? Use the {link('sales-tax-calculator', 'sales tax calculator')}. For any other percentage, use the {link('percentage-calculator', 'percentage calculator')}.</p>")

# ---- age-calculator
_ref = _d.date(2027, 1, 1)
EXTRA["age-calculator"] = (
    "<h3>Working out an age by hand</h3><p>Suppose someone was born on October 20, 1985 and you want their age on March 5, 2027.</p>"
    "<ol><li>Years: 2027 − 1985 = 42.</li><li>Months: March (3) − October (10) = −7. The month has not been reached, so take one year away and add 12 months: 41 years and 5 months.</li>"
    "<li>Days: 5 − 20 = −15. The day has not been reached, so take one month away and add the 28 days of February 2027: 4 months and 13 days.</li></ol>"
    "<p>The answer is 41 years, 4 months and 13 days. Enter the same two dates above to check it.</p>"
    + "<h3>Days lived at each milestone</h3><p>The number of days depends on how many leap days fall in between. For someone born on January 1, 2000:</p>"
    + table(["Birthday", "Date", "Days lived"], [[str(a), ds(_d.date(2000 + a, 1, 1)), n((_d.date(2000 + a, 1, 1) - _d.date(2000, 1, 1)).days)] for a in (1, 10, 18, 21, 25, 30)])
    + f"<p>Your 10,000th day falls a little after your 27th birthday. For that same birth date it is {ds(_d.date(2000,1,1)+_d.timedelta(10000))}.</p>"
    + "<h3>Why two calculators can disagree by a day or two</h3><p>The number of full years is rarely in doubt, but “months and days” has no single official method. When the day of the month has not been reached, some tools borrow the length of the previous month, as this one does, and others borrow the length of the birth month or a flat 30 days. The total number of days is the same in every correct tool, so use that row when an exact comparison matters.</p>"
    + "<h3>Where an exact age is useful</h3><ul><li>Checking a cut-off date for school, sports or a program: set “Age on date” to the cut-off.</li><li>Finding someone's age on a past date for family history.</li><li>Finding out how long until the next birthday.</li></ul>"
    + f"<p>For the time between any two events, use the {link('days-between-dates', 'days between dates calculator')}.</p>")

# ---- days-between-dates
_s26 = _d.date(2026, 1, 1)
EXTRA["days-between-dates"] = (
    "<h3>Counting by hand</h3><p>Add up the days left in the first month, the full months in between, and the days in the last month. From March 10 to June 5: 21 days remain in March (31 − 10), then April has 30 and May 31, and 5 days of June: 21 + 30 + 31 + 5 = <b>87 days</b>.</p>"
    + "<h3>Days and weekdays in each quarter of 2027</h3>"
    + table(["Quarter", "Calendar days", "Weekdays (Mon–Fri)"],
            [[f"Q{q+1} ({a})", str((e - s).days), str(weekdays(s, e))] for q, (a, s, e) in enumerate((
                ("Jan–Mar", _d.date(2027, 1, 1), _d.date(2027, 4, 1)), ("Apr–Jun", _d.date(2027, 4, 1), _d.date(2027, 7, 1)),
                ("Jul–Sep", _d.date(2027, 7, 1), _d.date(2027, 10, 1)), ("Oct–Dec", _d.date(2027, 10, 1), _d.date(2028, 1, 1))))])
    + "<p>Weekdays include public holidays that fall on Monday to Friday. Subtract the holidays that apply to you to get working days.</p>"
    + "<h3>The off-by-one mistake</h3><p>Most counting errors come from mixing up days and nights, or gaps and posts. A hotel stay from the 10th to the 13th is three nights, but it touches four calendar days. A course that runs from Monday to Friday lasts five days, although the difference between the dates is four. If you would cross off both the first and the last day on a wall calendar, choose “Yes” for including the end date.</p>"
    + "<h3>Leap years</h3><p>A year is a leap year if it divides by 4, except century years, which must divide by 400. So 2028 is a leap year, 2100 is not and 2000 was. Any period that contains February 29 is one day longer than the same period in a common year: February 1 to March 1 is 28 days in 2027 and 29 days in 2028.</p>"
    + f"<p>If you know the number of days and need the date, use the {link('date-calculator', 'date calculator')}. For hours and minutes, use the {link('time-duration-calculator', 'time duration calculator')}.</p>")

# ---- mortgage-calculator
_M = 320000
EXTRA["mortgage-calculator"] = (
    f"<h3>15, 20 and 30 years compared</h3><p>Principal and interest on a {m(_M, 0)} loan at 6.5%. The same rate is used for all three so that only the term changes; lenders often quote a lower rate for shorter terms.</p>"
    + table(["Term", "Monthly P&amp;I", "Total interest"], [[f"{t} years", m(pay(_M, 6.5, t * 12)), m(pay(_M, 6.5, t * 12) * t * 12 - _M, 0)] for t in (15, 20, 30)])
    + "<h3>What a change in the rate does</h3><p>The same loan over 30 years:</p>"
    + table(["Rate", "Monthly P&amp;I", "Total interest"], [[f"{a}%", m(pay(_M, a, 360)), m(pay(_M, a, 360) * 360 - _M, 0)] for a in (5.5, 6, 6.5, 7, 7.5)])
    + "<h3>When PMI ends</h3><p>For most conventional loans on a main home that closed on or after July 29, 1999, you can ask the servicer in writing to cancel PMI once the balance is scheduled to reach 80% of the home's original value, if you are current on payments and meet the other conditions. The servicer must end it automatically when the balance is scheduled to reach 78%. FHA and VA loans follow different rules. See the Consumer Financial Protection Bureau's page on <a href=\"https://www.consumerfinance.gov/ask-cfpb/when-can-i-remove-private-mortgage-insurance-pmi-from-my-loan-en-202/\" rel=\"nofollow\">removing PMI</a>.</p>"
    + "<h3>Costs this page does not include</h3><ul><li>Closing costs, which are paid once at the start.</li><li>Maintenance and repairs, which vary with the age and size of the home.</li><li>Changes over time: property tax and insurance bills can rise even when the loan rate is fixed.</li></ul>"
    + f"<p>To plan the down payment, use the {link('savings-goal-calculator', 'savings goal calculator')}.</p>")

# ---- auto-loan-calculator
_A = 23620
EXTRA["auto-loan-calculator"] = (
    f"<h3>The same car over different terms</h3><p>Financing {m(_A, 0)} from the example above at 6.9% APR:</p>"
    + table(["Term", "Monthly payment", "Total interest"], [[f"{t} months", m(pay(_A, 6.9, t)), m(pay(_A, 6.9, t) * t - _A, 0)] for t in (36, 48, 60, 72, 84)])
    + "<p>The payment falls with every extra year, but the interest climbs. Lenders may also charge a higher rate on longer terms, which widens the gap.</p>"
    + f"<h3>Low APR or cash rebate?</h3><p>Dealers sometimes offer one or the other. Run both and compare the monthly payment for the same term. Suppose you would finance {m(25000, 0)}, and can choose 2.9% for 60 months or a {m(2000, 0)} rebate with a 6.9% loan. The low rate gives {m(pay(25000, 2.9, 60))} a month. The rebate lowers the loan to {m(23000, 0)}, which costs {m(pay(23000, 6.9, 60))} a month. In this case the low rate is cheaper by about {m((pay(23000, 6.9, 60) - pay(25000, 2.9, 60)) * 60, 0)} over the loan. With a bigger rebate or a shorter term the answer can flip.</p>"
    + "<h3>If you still owe money on your trade-in</h3><p>When the payoff on your old loan is higher than the trade-in value, the difference is negative equity. Dealers can add it to the new loan. To see the effect, enter $0 as the trade-in and add the shortfall to the vehicle price; the tax result may then need adjusting, because the shortfall itself is not part of the car's price.</p>"
    + "<h3>Before you agree to a payment</h3><ul><li>Compare the total of payments, not only the monthly figure.</li><li>Ask for the out-the-door price, with all fees listed.</li><li>Check whether add-ons such as service contracts have been included in the amount financed.</li></ul>"
    + f"<p>To budget for running costs, use the {link('fuel-cost-calculator', 'fuel cost calculator')}.</p>")

# ---- credit-card-payoff-calculator
_cc = []
for _P in (150, 200, 250, 300, 400):
    _k, _i = payoff(6000, 22.99, _P)
    _cc.append([m(_P, 0), f"{_k} months", m(_i, 0)])
_bt_k, _bt_i = payoff(6000 * 1.03, 0.0, 6000 * 1.03 / 18)
_p18 = pay(6000, 22.99, 18)
EXTRA["credit-card-payoff-calculator"] = (
    "<h3>How the payment changes the outcome</h3><p>A $6,000 balance at 22.99% APR, with no new purchases:</p>"
    + table(["Monthly payment", "Time to pay off", "Total interest"], _cc)
    + f"<p>The first month's interest on this balance is {m(6000*.2299/12)}. Only what you pay above that amount reduces the debt, so an extra $50 has a large effect when the payment is small.</p>"
    + "<h3>The 36-month figure on your statement</h3><p>US card statements usually show how long payoff takes with minimum payments, and the monthly amount that would clear the balance in three years. "
    + f"You can reproduce the second figure by entering 36 as the target number of months. For this example it is {m(pay(6000, 22.99, 36))} a month. Your statement may differ slightly, because issuers calculate interest daily and may have more than one APR on the account.</p>"
    + f"<h3>Is a balance transfer worth the fee?</h3><p>Compare the fee with the interest you would avoid. Moving $6,000 to a card with a 3% fee and 0% interest for 18 months costs {m(180, 0)}, and paying it off in that time takes {m(6180/18)} a month. Clearing the original balance in 18 months at 22.99% takes {m(_p18)} a month and costs {m(_p18*18-6000, 0)} in interest. The saving depends on finishing before the promotional rate ends, because any balance left after that is charged the card's regular rate.</p>"
    + "<h3>Avalanche or snowball?</h3><p>With several cards, the avalanche method pays the highest APR first and costs the least interest. The snowball method pays the smallest balance first, which clears individual accounts sooner. Whichever you choose, keep paying at least the minimum on every card.</p>"
    + f"<p>Considering a fixed-rate loan instead? Compare it with the {link('loan-payment-calculator', 'loan payment calculator')}.</p>")

# ---- savings-goal-calculator
EXTRA["savings-goal-calculator"] = (
    "<h3>Monthly savings for common goals</h3><p>Starting from zero, with 4% interest compounded monthly:</p>"
    + table(["Goal", "1 year", "3 years", "5 years", "10 years"],
            [[m(g, 0)] + [m(deposit(g, 0, 4, t * 12)) for t in (1, 3, 5, 10)] for g in (5000, 10000, 25000, 50000)])
    + f"<h3>What helps most: time, a head start or the rate</h3><p>Take the example above ({m(20000, 0)} in 3 years, {m(2000, 0)} saved, 4.5%), which needs {m(deposit(20000, 2000, 4.5, 36))} a month.</p>"
    + f"<ul><li>One more year lowers it to {m(deposit(20000, 2000, 4.5, 48))}.</li><li>An extra {m(1000, 0)} saved today lowers it to {m(deposit(20000, 3000, 4.5, 36))}.</li><li>A rate one point higher (5.5%) lowers it only to {m(deposit(20000, 2000, 5.5, 36))}.</li></ul>"
    + "<p>For goals a few years away, the deadline and the amount matter far more than finding a slightly better rate. Over decades, the rate becomes much more important.</p>"
    + f"<h3>Saving per paycheck</h3><p>If you are paid every two weeks, multiply the monthly amount by 12 and divide by 26. A target of {m(460.44)} a month is about {m(460.44*12/26)} from each paycheck. For weekly pay, divide by 52.</p>"
    + "<h3>Setting the goal amount</h3><p>For a purchase several years away, allow for higher prices by then. For an emergency fund, start from your essential monthly costs (housing, food, utilities, insurance and debt payments) and multiply by the number of months you want to cover.</p>"
    + f"<p>To see how a balance grows from a fixed deposit instead, use the {link('compound-interest-calculator', 'compound interest calculator')}.</p>")

# ---- discount-calculator
EXTRA["discount-calculator"] = (
    "<h3>Sale prices at a glance</h3>"
    + table(["Price", "10% off", "20% off", "30% off", "40% off", "50% off"], [[m(p, 0)] + [m(p * (1 - d / 100)) for d in (10, 20, 30, 40, 50)] for p in (25, 60, 80, 120, 200)])
    + "<h3>What stacked offers really add up to</h3><p>The total discount is 1 − (1 − first) × (1 − second). It is always less than the two percentages added together:</p>"
    + table(["Offer", "Looks like", "Really is"], [[f"{a}% + {b}%", f"{a+b}%", f"{(1-(1-a/100)*(1-b/100))*100:.1f}%"] for a, b in ((20, 10), (30, 20), (40, 25), (50, 50))])
    + f"<h3>Percent off or dollars off?</h3><p>Divide the dollar amount by the percentage to find the price where the two are equal. A $15 coupon and a 20% coupon are worth the same at 15 ÷ 0.20 = {m(75, 0)}. Below that price the $15 coupon saves more; above it, the 20% coupon does.</p>"
    + f"<h3>Buy one, get one offers</h3><p>“Buy one, get one 50% off” is 25% off each item when both have the same price, because you pay 1.5 prices for two items. “Buy two, get one free” is 33.3% off each, and “buy one, get one free” is 50% off. These only save money if you wanted the extra items anyway.</p>"
    + f"<h3>Working back to the original price</h3><p>Divide the sale price by (1 − discount). An item on sale for {m(45, 0)} at 40% off had an original price of 45 ÷ 0.60 = {m(75, 0)}. This is a useful check when a label shows only the sale price and the percentage.</p>"
    + f"<p>Checking a multi-item total with tax? The {link('sales-tax-calculator', 'sales tax calculator')} works in both directions, and the {link('percentage-calculator', 'percentage calculator')} covers every other case.</p>")

# ---- sales-tax-calculator
EXTRA["sales-tax-calculator"] = (
    "<h3>Tax on common amounts</h3><p>The tax alone, before it is added to the price:</p>"
    + table(["Price", "5%", "6%", "7%", "8.25%", "10%"], [[m(p, 0)] + [m(p * r / 100) for r in (5, 6, 7, 8.25, 10)] for p in (10, 25, 50, 100, 500, 1000)])
    + f"<h3>Finding the rate from a receipt</h3><p>Divide the tax by the pre-tax subtotal and multiply by 100. If a receipt shows a {m(64, 0)} subtotal and {m(4.8)} of tax, the combined rate is 4.80 ÷ 64 × 100 = {4.8/64*100:.1f}%. If some items were exempt, use only the taxable items in the subtotal, or the rate will look too low.</p>"
    + f"<h3>Why a receipt can differ by a cent</h3><p>Some registers calculate tax on the whole order, and others on each item before adding. Take three items at {m(1.79)} with 7% tax. Taxed as one {m(5.37)} order, the tax is {m(5.37*.07)}. Taxed one by one, each item has {m(1.79*.07)} of tax, or {m(.39)} in total. Neither result is a mistake; the two methods simply round at different points.</p>"
    + "<h3>Discounts, shipping and coupons</h3><p>A store's own discount normally reduces the taxable price, so work out the sale price first. Rules for manufacturer coupons, shipping charges and gift wrapping differ from state to state, and your state's department of revenue is the place to check.</p>"
    + "<h3>Use tax and online orders</h3><p>Most large online stores collect sales tax based on the delivery address. When a seller does not collect it, many states expect the buyer to report an equivalent “use tax”.</p>"
    + "<h3>For sellers and freelancers</h3><p>If you quote a price that already includes tax, use the “remove tax” option to find the part that is revenue and the part you must pass on. Keeping the two apart on every sale makes filing easier.</p>"
    + f"<p>Shopping a sale? Start with the {link('discount-calculator', 'discount calculator')}, which can add tax at the end.</p>")

# ---- overtime-pay-calculator
EXTRA["overtime-pay-calculator"] = (
    "<h3>Overtime rates by hourly wage</h3><p>The last column is a full week of 40 regular hours plus 10 overtime hours at time and a half.</p>"
    + table(["Hourly rate", "Time and a half", "Double time", "50-hour week"], [[m(r), m(r * 1.5), m(r * 2), m(r * 40 + r * 15)] for r in (15, 18, 20, 22, 25, 30, 40)])
    + "<h3>Each week stands alone</h3><p>Under federal rules, overtime is worked out per workweek, a fixed period of 168 hours, and hours cannot be averaged over two or more weeks. Someone who works 30 hours one week and 50 the next has 10 overtime hours in the second week, even though the average is 40 and even if both weeks are on one paycheck. Enter each week separately. The rule is described in the Department of Labor's <a href=\"https://www.dol.gov/agencies/whd/compliance-assistance/handy-reference-guide-flsa\" rel=\"nofollow\">Handy Reference Guide to the FLSA</a>.</p>"
    + f"<h3>When the regular rate is not the hourly wage</h3><p>The regular rate generally includes other pay for work, not only the base wage, so some bonuses and shift premiums raise the overtime rate. For example, 45 hours at {m(20, 0)} plus a {m(45, 0)} production bonus is {m(45*20+45, 0)} for 45 hours, a regular rate of {m(21, 0)}. The five overtime hours then earn an extra half of that rate, {m(10.5)} each, which adds {m(52.5)}, for a total of {m(997.5)}. This calculator uses one flat hourly rate, so enter the regular rate if yours includes such payments.</p>"
    + f"<h3>Checking a pay stub</h3><ol><li>Find the overtime hours for the week and multiply them by the overtime rate in the table or calculator.</li><li>Check that hours over 40 are listed as overtime and not as regular hours.</li><li>Compare gross pay, not the amount deposited, because deductions come off afterward.</li></ol>"
    + f"<p>To total your hours first, use the {link('time-card-calculator', 'time card calculator')}. To see the effect of steady overtime over a year, use the {link('hourly-to-salary', 'hourly to salary calculator')}.</p>")

# ---- raise-calculator
_c3 = 55000 * 1.03 ** 5
EXTRA["raise-calculator"] = (
    "<h3>What a raise is worth per year</h3><p>Yearly increase before tax:</p>"
    + table(["Current salary", "2%", "3%", "4%", "5%", "10%"], [[m(s, 0)] + [m(s * r / 100, 0) for r in (2, 3, 4, 5, 10)] for s in (40000, 55000, 70000, 90000, 120000)])
    + f"<h3>Raises build on each other</h3><p>Each raise applies to a salary that already includes the earlier ones. A 3% raise every year for five years takes {m(55000, 0)} to {m(_c3, 0)}, a total increase of {(1.03**5-1)*100:.1f}%, a little more than 5 × 3%. It also means that a raise you miss or delay affects every later year.</p>"
    + f"<h3>Raise or one-time bonus?</h3><p>A bonus is paid once; a raise repeats. A {m(3000, 0)} bonus beats a 4% raise on {m(55000, 0)} ({m(2200, 0)}) in the first year. By the end of the second year the raise has paid {m(4400, 0)} in total and has moved ahead, and it keeps going. Benefits that depend on salary, such as a percentage-based retirement match, usually grow with a raise too.</p>"
    + f"<h3>Real raise after inflation</h3><p>Divide, do not just subtract: real change = (1 + raise) ÷ (1 + inflation) − 1. A 4% raise with 3% inflation is 1.04 ÷ 1.03 − 1 = {(1.04/1.03-1)*100:.2f}% more buying power. With a 2% raise and 3% inflation, buying power falls by {-(1.02/1.03-1)*100:.2f}%.</p>"
    + "<h3>Hourly raises</h3><p>For hourly pay, multiply the increase by the hours you work in a year. One extra dollar an hour is $2,080 a year at 40 hours a week for 52 weeks, and it also raises time-and-a-half overtime pay by $1.50 an hour.</p>"
    + "<h3>Preparing to ask</h3><p>Decide on a figure as both a percentage and a dollar amount, because employers often think in percentages and budgets in dollars. Switch the raise type above to convert one into the other.</p>"
    + f"<p>Check past price changes with the {link('inflation-calculator', 'inflation calculator')}, or convert the new salary with the {link('salary-to-hourly', 'salary to hourly calculator')}.</p>")

# ---- time-card-calculator
EXTRA["time-card-calculator"] = (
    "<h3>Minutes to decimal hours chart</h3>"
    + table(["Minutes", "Decimal", "Minutes", "Decimal"], [[str(a), f"{a/60:.2f}", str(a + 30), f"{(a+30)/60:.2f}"] for a in (5, 10, 15, 20, 25, 30)])
    + f"<p>The most common time card mistake is reading minutes as decimals. 7 hours 45 minutes is 7.75 hours, not 7.45. At $20 an hour that slip would cost {m(.3*20)} for a single day.</p>"
    + "<h3>A week with different shifts</h3><p>When the days are not the same, work out each day and add the results. For example:</p>"
    + table(["Day", "In", "Out", "Break", "Hours"], [["Mon", "8:00 AM", "4:30 PM", "30 min", "8.00"], ["Tue", "8:00 AM", "5:15 PM", "30 min", "8.75"], ["Wed", "9:00 AM", "5:00 PM", "30 min", "7.50"], ["Thu", "8:00 AM", "6:00 PM", "60 min", "9.00"], ["Fri", "7:30 AM", "4:15 PM", "30 min", "8.25"]])
    + f"<p>The total is 8 + 8.75 + 7.5 + 9 + 8.25 = <b>41.5 hours</b>. At $20 an hour, with time and a half after 40 hours, that is 40 × $20 + 1.5 × $30 = {m(845, 0)}. Set “Days worked like this” to 1 to check each row.</p>"
    + "<h3>Paid and unpaid breaks</h3><p>Only enter breaks that are not paid. If your employer pays for short rest breaks, leave them out and enter just the meal break. If a meal break was interrupted by work, ask how it should be recorded.</p>"
    + "<h3>Keeping your own record</h3><p>Write down start, end and break times on the day itself, and keep them until you have checked the pay stub. A short note is enough, and it makes any correction much easier to discuss.</p>"
    + f"<p>For one shift with rounding to the nearest quarter hour, use the {link('time-duration-calculator', 'time duration calculator')}. For weeks above 40 hours, continue with the {link('overtime-pay-calculator', 'overtime pay calculator')}.</p>")

# ---- date-calculator
_st = (_d.date(2027, 1, 4), _d.date(2027, 3, 1), _d.date(2027, 6, 15), _d.date(2027, 10, 1))
EXTRA["date-calculator"] = (
    "<h3>30, 60 and 90 days are not 1, 2 and 3 months</h3><p>Because months have 28 to 31 days, counting days and counting months often give different dates:</p>"
    + table(["Start", "+ 30 days", "+ 1 month", "+ 90 days", "+ 3 months"],
            [[ds(s), ds(s + _d.timedelta(30)), ds(add_months(s, 1)), ds(s + _d.timedelta(90)), ds(add_months(s, 3))] for s in _st])
    + "<p>When a contract, warranty or notice says “90 days”, count days. When it says “three months”, count months. The two can be a day or two apart, and that can matter for a deadline.</p>"
    + f"<h3>Business days in practice</h3><p>Every five business days equal one calendar week, so 10 business days are normally two weeks and 20 are four. Starting on Monday, January 4, 2027, 5 business days later is {ds(add_business(_st[0], 5))} and 30 business days later is {ds(add_business(_st[0], 30))}. Holidays push the real date later: for each public holiday that falls on a weekday in the period, add one more business day.</p>"
    + "<h3>Does the first day count?</h3><p>This calculator treats the start date as day 0, so adding one day gives tomorrow. That matches the usual reading of “within 30 days of delivery”. If your rule counts the start date as day 1, add one day fewer.</p>"
    + "<h3>Counting backward</h3><p>Choose “Subtract” to plan from a deadline. If something must arrive by a fixed date and takes 15 business days, subtract 15 business days to get the latest day to send it, then allow a few spare days.</p>"
    + "<h3>Repeating dates</h3><p>Adding 7, 14 or 28 days always lands on the same weekday. Adding a month usually does not. That is why “every four weeks” gives 13 dates a year while “every month” gives 12.</p>"
    + f"<p>To measure the gap between two known dates, use the {link('days-between-dates', 'days between dates calculator')}.</p>")

# ---- fraction-calculator
EXTRA["fraction-calculator"] = (
    "<h3>Fraction to decimal chart</h3>"
    + table(["Fraction", "Decimal", "Percent", "Inches in millimeters"],
            [[f, f"{v:g}", f"{v*100:g}%", m(v * 25.4)[1:] + " mm"] for f, v in (("1/16", 1 / 16), ("1/8", 1 / 8), ("3/16", 3 / 16), ("1/4", .25), ("3/8", .375), ("1/2", .5), ("5/8", .625), ("3/4", .75), ("7/8", .875))])
    + "<h3>Using the least common denominator</h3><p>Multiplying the two denominators always works, but the least common denominator keeps the numbers small. For 5/6 + 3/8, the smallest number that both 6 and 8 divide into is 24. So 5/6 = 20/24 and 3/8 = 9/24, and the sum is 29/24 = 1 5/24. Multiplying the denominators gives 58/48, which simplifies to the same answer.</p>"
    + "<h3>Entering mixed numbers</h3><p>Turn a mixed number into an improper fraction first: multiply the whole number by the denominator and add the numerator. 2 1/3 becomes (2 × 3 + 1)/3 = 7/3. For 2 1/3 − 1 1/2, enter 7/3 − 3/2, which gives 5/6. A whole number is a fraction over 1, so 5 is entered as 5/1.</p>"
    + "<h3>Everyday examples</h3><ul><li><b>Cooking:</b> half of 3/4 cup is 3/4 × 1/2 = 3/8 cup. One and a half times 2/3 cup is 2/3 × 3/2 = 1 cup.</li><li><b>Woodworking:</b> a 3 1/2 inch board plus a 3/4 inch board is 7/2 + 3/4 = 17/4, or 4 1/4 inches.</li><li><b>Sharing:</b> 3/4 of a pizza split between 2 people is 3/4 ÷ 2/1 = 3/8 each.</li></ul>"
    + "<h3>Common mistakes</h3><ul><li>Adding the tops and the bottoms separately: 1/2 + 1/3 is 5/6, not 2/5.</li><li>Flipping the wrong fraction when dividing. Only the second one, the divisor, is turned over.</li><li>Looking for a common denominator when multiplying. It is not needed there.</li></ul>"
    + "<h3>Comparing two fractions</h3><p>Cross-multiply. To compare 5/8 and 7/11, work out 5 × 11 = 55 and 7 × 8 = 56. Since 56 is larger, 7/11 is slightly bigger. You can also subtract one from the other above and look at the sign of the answer.</p>"
    + f"<p>Scaling a recipe or a mix? The {link('ratio-calculator', 'ratio calculator')} finds the missing amount directly.</p>")

# ---- fuel-cost-calculator
EXTRA["fuel-cost-calculator"] = (
    "<h3>Fuel cost for 100 miles</h3><p>Multiply by the length of your trip in hundreds of miles to get a quick estimate.</p>"
    + table(["Car's mpg", "$3.00/gal", "$3.50/gal", "$4.00/gal", "$4.50/gal"], [[str(g)] + [m(100 / g * p) for p in (3, 3.5, 4, 4.5)] for g in (15, 20, 25, 30, 40, 50)])
    + f"<h3>Why mpg gains are not equal</h3><p>Going from 15 to 20 mpg saves {100/15-100/20:.2f} gallons every 100 miles. Going from 40 to 50 mpg, which sounds like a bigger step, saves only {100/40-100/50:.2f}. Replacing the least efficient car in a household usually saves the most fuel, because gallons used, not mpg, is what you pay for.</p>"
    + f"<h3>Measuring your own mpg</h3><ol><li>Fill the tank and reset the trip meter.</li><li>Drive as usual until you need fuel.</li><li>Fill up again and divide the miles driven by the gallons added.</li></ol><p>For example, 342 miles on 11.4 gallons is {342/11.4:.0f} mpg. Repeat over a few tanks and use the average.</p>"
    + f"<h3>Commuting for a year</h3><p>A 15-mile commute is 30 miles a day. Over 240 working days that is 7,200 miles. At 28 mpg and $3.25 a gallon it uses about {7200/28:.0f} gallons and costs about {m(7200/28*3.25, 0)}, or {m(7200/28*3.25/12, 0)} a month. Sharing the drive with one other person halves the fuel cost for each of you.</p>"
    + "<h3>Liters and kilometers</h3><p>One mile is 1.609 km and one US gallon is 3.785 liters. To convert US mpg to liters per 100 km, divide 235.2 by the mpg figure: 28 mpg is about 8.4 L/100 km. A UK gallon is about 20% larger than a US gallon, so a UK mpg figure looks higher for the same car.</p>"
    + "<h3>Ways to use less</h3><ul><li>Keep tires at the pressure listed on the driver's door label.</li><li>Accelerate gently and look ahead, so that you brake less.</li><li>Take off roof racks and heavy items you are not using.</li></ul>"
    + f"<p>Buying a car? Combine this with the {link('auto-loan-calculator', 'auto loan calculator')} to see the full monthly cost.</p>")
