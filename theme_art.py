"""Icons and illustrations for CalcBay. All drawn for this site (no third-party artwork).

ICONS: slug -> SVG inside a 48x48 symbol. Lines use currentColor, the tinted shape uses var(--t).
       A tool without an icon here gets its category's icon ("cat-<key>"), so new tools work without one.
ART:   name -> 320x180 scene, written to docs/assets/art/<name>.svg.
"""

_L = 'fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
_T = 'fill="var(--t)"'
_C = 'fill="currentColor"'


def _i(tint, line, dots=""):
    return f'<g {_T}>{tint}</g><g {_L}>{line}</g>' + (f'<g {_C}>{dots}</g>' if dots else "")


ICONS = {
    # categories
    "cat-money": _i('<circle cx="24" cy="24" r="17"/>', '<circle cx="24" cy="24" r="17"/><path d="M29.5 18.5c-1-2-3-3-5.5-3-3.3 0-5.5 1.6-5.5 4.1 0 5.6 11.5 3 11.5 8.8 0 2.7-2.5 4.3-6 4.3-3 0-5.2-1.2-6.2-3.4M24 12v3.5M24 32.7V36"/>'),
    "cat-math": _i('<rect x="8" y="8" width="32" height="32" rx="8"/>', '<rect x="8" y="8" width="32" height="32" rx="8"/><path d="M24 8v32M8 24h32M13 16h6M16 13v6M29 16h6M13.5 29.5l5 5M18.5 29.5l-5 5M29 30h6M29 34h6"/>'),
    "cat-time": _i('<rect x="8" y="11" width="32" height="29" rx="6"/>', '<rect x="8" y="11" width="32" height="29" rx="6"/><path d="M8 19h32M16 7v7M32 7v7M18 30l4 4 8-9"/>'),
    "cat-health": _i('<path d="M24 40S7 30 7 18.5A9 9 0 0 1 24 14a9 9 0 0 1 17 4.5C41 30 24 40 24 40z"/>', '<path d="M24 40S7 30 7 18.5A9 9 0 0 1 24 14a9 9 0 0 1 17 4.5C41 30 24 40 24 40z"/><path d="M12 25h7l3-6 4 11 3-5h7"/>'),
    "cat-school": _i('<path d="M24 10L4 19l20 9 20-9z"/>', '<path d="M24 10L4 19l20 9 20-9z"/><path d="M12 23.5V33c3 4 21 4 24 0v-9.5M44 19v12"/>'),
    "cat-home": _i('<path d="M7 23L24 8l17 15v17H7z"/>', '<path d="M5 24L24 7l19 17M10 20v20h28V20"/><path d="M19 40V28h10v12"/>'),
    # money
    "salary-to-hourly": _i('<rect x="4" y="12" width="28" height="19" rx="4"/>', '<path d="M20 31H8a4 4 0 0 1-4-4V16a4 4 0 0 1 4-4h20a4 4 0 0 1 4 4v3"/><circle cx="18" cy="21.5" r="3.5"/><circle cx="33" cy="32" r="10"/><path d="M33 26.5V32l3.5 2.5"/>'),
    "hourly-to-salary": _i('<rect x="16" y="17" width="28" height="19" rx="4"/>', '<path d="M22 36h18a4 4 0 0 0 4-4V21a4 4 0 0 0-4-4H25"/><circle cx="14" cy="16" r="10"/><path d="M14 10.5V16l-3.5 2.5"/><circle cx="32" cy="26.5" r="3.5"/><path d="M6 34h10M12.5 30l4 4-4 4"/>'),
    "loan-payment-calculator": _i('<path d="M10 5h20l8 8v30H10z"/>', '<path d="M29 5H13a3 3 0 0 0-3 3v32a3 3 0 0 0 3 3h22a3 3 0 0 0 3-3V14zM29 5v9h9"/><path d="M17 34l13-13"/><circle cx="18.5" cy="22.5" r="2.5"/><circle cx="28.5" cy="32.5" r="2.5"/>'),
    "compound-interest-calculator": _i('<path d="M7 40V33h8v-6h8v-8h8v-9h9v30z"/>', '<path d="M7 40h34M7 33h8v-6h8v-8h8v-9h9M15 40v-7M23 40V27M31 40V19"/>'),
    "simple-interest-calculator": _i('<path d="M7 40V32L41 14v26z"/>', '<path d="M7 40h34M7 32L41 14M33 12h8v8"/><path d="M16 40V28M25 40V23M34 40V18"/>'),
    "tip-calculator": _i('<path d="M10 6l4 3 4-3 4 3 4-3 4 3 4-3v36l-4-3-4 3-4-3-4 3-4-3-4 3z"/>', '<path d="M10 6l4 3 5-3 5 3 5-3 5 3 4-3v36l-4-3-5 3-5-3-5 3-5-3-4 3zM17 17h14M17 23h8"/><path d="M19 34l10-8"/>', '<circle cx="20" cy="28" r="1.9"/><circle cx="28.5" cy="33" r="1.9"/>'),
    "mortgage-calculator": _i('<path d="M7 22L24 8l17 14v18H7z"/>', '<path d="M4 24L24 7l20 17M9 20v20h30V20"/><path d="M28 24.5c-.7-1.4-2.2-2-4-2-2.4 0-4 1.1-4 2.9 0 4 8.3 2.2 8.3 6.3 0 1.9-1.8 3-4.3 3-2.2 0-3.7-.8-4.5-2.3M24 20v2.5M24 34.7V37"/>'),
    "auto-loan-calculator": _i('<path d="M5 34v-9l5-3 5-9h16l7 9 5 3v9z"/>', '<path d="M10 34H5v-8a3 3 0 0 1 2.5-3l3-.7L15 13.5A3 3 0 0 1 17.5 12h12a3 3 0 0 1 2.4 1.2L38 21.5l3 .8a3 3 0 0 1 2 2.9V34h-4M19 34h10M11 22h26M23.5 12v10"/><circle cx="14.5" cy="34" r="4.5"/><circle cx="34" cy="34" r="4.5"/>'),
    "credit-card-payoff-calculator": _i('<rect x="5" y="11" width="38" height="26" rx="5"/>', '<rect x="5" y="11" width="38" height="26" rx="5"/><path d="M5 19h38M11 30h7M28 28l4 4 6-7"/>'),
    "savings-goal-calculator": _i('<path d="M12 6h20l-5 7 5 7H12z"/>', '<path d="M12 43V6h20l-5 7 5 7H12"/><path d="M4 43h40M28 43v-8M36 43V30"/>'),
    "sales-tax-calculator": _i('<path d="M25 6h15v15L22 41 6 25z"/>', '<path d="M25 6h13a2 2 0 0 1 2 2v13L23.5 39.5a3 3 0 0 1-4.2 0L7.5 27.7a3 3 0 0 1 0-4.2z"/><circle cx="33" cy="13" r="2.3"/><path d="M17 27.5l10-3"/>', '<circle cx="20.5" cy="22" r="1.9"/><circle cx="23.5" cy="30.5" r="1.9"/>'),
    "overtime-pay-calculator": _i('<path d="M24 24V7a17 17 0 1 1-17 17z"/>', '<circle cx="24" cy="24" r="17"/><path d="M24 13v11h-9"/><path d="M36 38h9M40.5 33.5v9"/>'),
    "raise-calculator": _i('<rect x="6" y="26" width="9" height="15" rx="2"/><rect x="19.5" y="19" width="9" height="22" rx="2"/><rect x="33" y="11" width="9" height="30" rx="2"/>', '<rect x="6" y="28" width="9" height="13" rx="2"/><rect x="19.5" y="22" width="9" height="19" rx="2"/><rect x="33" y="16" width="9" height="25" rx="2"/><path d="M7 19L25 7M18 6l7.5.500L23 13.5"/>'),
    "fuel-cost-calculator": _i('<rect x="8" y="7" width="20" height="34" rx="3"/>', '<path d="M8 41V10a3 3 0 0 1 3-3h14a3 3 0 0 1 3 3v31M5 41h26M13 13h10v8H13z"/><path d="M28 24h3a3 3 0 0 1 3 3v6a3.5 3.5 0 0 0 7 0V18l-7-7"/>'),
    "retirement-savings-calculator": _i('<path d="M5 25a19 19 0 0 1 38 0z"/>', '<path d="M5 25a19 19 0 0 1 38 0zM24 6V3M24 25v13a4 4 0 0 0 8 0M17 25c0-9 3-17 7-19 4 2 7 10 7 19"/>'),
    "inflation-calculator": _i('<path d="M8 16h32l-3 21H11z"/>', '<path d="M4 16h40M8 16l3 19a4 4 0 0 0 4 3h18a4 4 0 0 0 4-3l3-19M17 16l5-10M31 16L26 6"/><path d="M24 33V22M19.5 26L24 21.5l4.5 4.5"/>'),
    "cd-calculator": _i('<rect x="6" y="9" width="36" height="25" rx="4"/>', '<rect x="6" y="9" width="36" height="25" rx="4"/><path d="M13 17h13M13 23h8"/><circle cx="32" cy="27" r="6"/><path d="M28.5 32v10l3.5-2.5 3.5 2.5V32"/>'),
    "apy-calculator": _i('<circle cx="24" cy="24" r="12"/>', '<path d="M40 20A17 17 0 0 0 10 14M8 28a17 17 0 0 0 30 6M10 6v8h8M38 42v-8h-8"/><path d="M19.5 28.5l9-9"/>', '<circle cx="20" cy="20.5" r="2"/><circle cx="28" cy="27.5" r="2"/>'),
    "debt-to-income-calculator": _i('<path d="M24 24V7a17 17 0 0 1 14.7 25.5z"/>', '<circle cx="24" cy="24" r="17"/><path d="M24 7v17l14.7 8.5"/><path d="M11 39l4-4M33 9l4-4"/>'),
    "markup-calculator": _i('<path d="M8 22L22 8h16v16L24 38z"/>', '<path d="M8 22L22 8h16v16L24 38z"/><path d="M18 26l8-8M17 37l-9-9"/>', '<circle cx="32" cy="14" r="2.2"/>'),
    "mileage-reimbursement-calculator": _i('<path d="M18 41l4-34h4l4 34z"/>', '<path d="M18 41l4-34h4l4 34zM24 12v4M24 21v5M24 31v5"/><path d="M6 33h7M35 33h7M38 28v10"/>'),
    "break-even-calculator": _i('<path d="M7 40L41 12v28z"/>', '<path d="M7 40h34M7 40V8M7 40L41 12M7 26l34 6"/><circle cx="24" cy="29" r="3.5"/>'),
    "rent-vs-buy-calculator": _i('<path d="M3 20l10-9 10 9v13H3z"/>', '<path d="M24 5v38M3 21l10-9 7 6.3M6 19v14h14"/><path d="M11 33v-7h4v7"/><circle cx="34" cy="17" r="5"/><path d="M34 22v14M34 29h5M34 35h4"/>'),
    "pace-calculator": _i('<circle cx="24" cy="26" r="15"/>', '<circle cx="24" cy="26" r="15"/><path d="M20 6h8M24 6v5M24 26l7-7M37 12l3-3"/>'),
    "mulch-calculator": _i('<path d="M6 36c6-8 12-10 18-10s12 2 18 10z"/>', '<path d="M6 36c6-8 12-10 18-10s12 2 18 10zM4 40h40M24 26V12M24 18c-4 0-7-3-7-7 4 0 7 3 7 7zM24 15c3 0 6-3 6-6-3 0-6 3-6 6z"/>'),
    "unit-price-calculator": _i('<path d="M8 22L22 8h16v16L24 38z"/>', '<path d="M8 22L22 8h16v16L24 38z"/><path d="M19 29l10-10M19 21h2M27 29h2"/>', '<circle cx="32" cy="14" r="2.2"/>'),
    "cubic-feet-calculator": _i('<path d="M8 16l16-8 16 8v18l-16 8-16-8z"/>', '<path d="M8 16l16-8 16 8v18l-16 8-16-8zM8 16l16 8 16-8M24 24v18"/>'),
    # math
    "percentage-calculator": _i('<circle cx="24" cy="24" r="17"/>', '<circle cx="24" cy="24" r="17"/><path d="M17.5 30.5l13-13"/><circle cx="18.5" cy="18.5" r="2.7"/><circle cx="29.5" cy="29.5" r="2.7"/>'),
    "discount-calculator": _i('<path d="M9 16h30l3 26H6z"/>', '<path d="M9 16h30l3 26H6zM16 21v-6a8 8 0 0 1 16 0v6M18.5 35.5l11-9"/>', '<circle cx="20" cy="28.5" r="2"/><circle cx="28" cy="34.5" r="2"/>'),
    "fraction-calculator": _i('<path d="M24 24V7a17 17 0 1 1-17 17z"/>', '<circle cx="24" cy="24" r="17"/><path d="M24 7v34M7 24h34"/>'),
    "ratio-calculator": _i('<rect x="7" y="9" width="12" height="30" rx="3"/><rect x="29" y="21" width="12" height="18" rx="3"/>', '<rect x="7" y="9" width="12" height="30" rx="3"/><rect x="29" y="21" width="12" height="18" rx="3"/>', '<circle cx="24" cy="21" r="2"/><circle cx="24" cy="29" r="2"/>'),
    # time
    "age-calculator": _i('<rect x="7" y="25" width="34" height="16" rx="4"/>', '<path d="M7 41V29a4 4 0 0 1 4-4h26a4 4 0 0 1 4 4v12M4 41h40M7 33c3 3 5.5 3 8.5 0 3 3 5.5 3 8.5 0 3 3 5.5 3 8.5 0 3 3 5.5 3 8.5 0M16 25v-7M24 25v-7M32 25v-7M16 13v-2M24 13v-2M32 13v-2"/>'),
    "days-between-dates": _i('<rect x="4" y="12" width="15" height="24" rx="3"/><rect x="29" y="12" width="15" height="24" rx="3"/>', '<rect x="4" y="12" width="15" height="24" rx="3"/><rect x="29" y="12" width="15" height="24" rx="3"/><path d="M4 19h15M29 19h15M21 27.5h6M9 9v5M14 9v5M34 9v5M39 9v5"/>'),
    "time-card-calculator": _i('<rect x="10" y="17" width="28" height="26" rx="3"/>', '<path d="M6 13a4 4 0 0 1 4-4h28a4 4 0 0 1 4 4v7H6zM10 20v20a3 3 0 0 0 3 3h22a3 3 0 0 0 3-3V20M16 27h6M16 33h6M27 27h6M27 33h6M16 14.5h16"/>'),
    "date-calculator": _i('<rect x="7" y="10" width="34" height="31" rx="5"/>', '<rect x="7" y="10" width="34" height="31" rx="5"/><path d="M7 18.5h34M16 6v7M32 6v7M13 30h8M17 26v8M27 30h8"/>'),
    "time-duration-calculator": _i('<path d="M12 6h24v7L25 24l11 11v7H12v-7l11-11-11-11z"/>', '<path d="M9 6h30M9 42h30M13 6v7l11 11 11-11V6M13 42v-7l11-11 11 11v7M20 35h8"/>'),
    # health
    "bmi-calculator": _i('<rect x="7" y="7" width="34" height="34" rx="8"/>', '<rect x="7" y="7" width="34" height="34" rx="8"/><path d="M14 23a10 10 0 0 1 20 0zM24 23l4-6"/>'),
    "calorie-calculator": _i('<path d="M24 5c2 8 12 12 12 23a12 12 0 0 1-24 0c0-6 4-8 5-13 3 1 4 3 5 5 2-4 3-9 2-15z"/>', '<path d="M24 5c2 8 12 12 12 23a12 12 0 0 1-24 0c0-6 4-8 5-13 3 1 4 3 5 5 2-4 3-9 2-15z"/><path d="M24 40a6 6 0 0 1-6-6c0-4 4-5 6-9 2 4 6 5 6 9a6 6 0 0 1-6 6z"/>'),
    # school
    "gpa-calculator": _i('<path d="M9 6h30v36H9z"/>', '<rect x="9" y="6" width="30" height="36" rx="4"/><path d="M16 21l5-10 5 10M18 18h6M29.5 13v7M26.5 16.5h7M16 28h16M16 34h10"/>'),
    "grade-calculator": _i('<circle cx="24" cy="24" r="17"/>', '<circle cx="24" cy="24" r="17"/><circle cx="24" cy="24" r="9.5"/><path d="M24 24L40 8M36 6.5V12h5.5"/>', '<circle cx="24" cy="24" r="2.4"/>'),
    # home
    "square-footage-calculator": _i('<path d="M7 7h20v14h14v20H7z"/>', '<path d="M7 7h20v14h14v20H7zM7 14h4M7 21h4M7 28h4M7 35h4M14 41v-4M21 41v-4M28 41v-4M35 41v-4"/>'),
    "paint-calculator": _i('<rect x="7" y="7" width="29" height="12" rx="3"/>', '<rect x="7" y="7" width="29" height="12" rx="3"/><path d="M36 13h5v11H24v5"/><rect x="20.5" y="29" width="7" height="13" rx="2"/>'),
    "concrete-calculator": _i('<path d="M5 28l19-9 19 9-19 9z"/>', '<path d="M5 26l19-9 19 9-19 9zM5 26v7l19 9 19-9v-7M24 35v7"/><path d="M24 5v7M20.5 9L24 12.5 27.5 9"/>'),
    "electricity-cost-calculator": _i('<path d="M27 4L10 27h12l-2 17 18-24H26z"/>', '<path d="M27 4L10 27h12l-2 17 18-24H26z"/>'),
}

_WAVE = ('<path fill="#0b4d66" d="M0 152c27-12 53-12 80 0s53 12 80 0 53-12 80 0 53 12 80 0v28H0z"/>'
         '<path fill="#00918f" d="M0 164c27-10 53-10 80 0s53 10 80 0 53-10 80 0 53 10 80 0v16H0z"/>')


def _a(bg, sun, body, wave=True):
    sx, sy, sr, sc = sun
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180" width="320" height="180"><rect width="320" height="180" fill="{bg}"/>'
            f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{sc}"/>{body}{_WAVE if wave else ""}</svg>')


ART = {
    "house": _a("#dff0f1", (250, 58, 30, "#ffc145"),
        '<path fill="#fff" d="M92 84h112v72H92z"/><path fill="#d9482b" d="M78 88L148 34l70 54z"/><path fill="#b83a20" d="M176 40h16v30l-16-12z"/>'
        '<path fill="#07364a" d="M136 110h26v46h-26z"/><circle cx="156" cy="134" r="2.5" fill="#ffc145"/><path fill="#9ed3d6" d="M104 100h22v20h-22zM172 100h22v20h-22z"/>'
        '<path stroke="#fff" stroke-width="2.5" d="M115 100v20M104 110h22M183 100v20M172 110h22"/><path fill="#2f8f6b" d="M52 156c-10-22 0-44 14-44s24 22 14 44zM232 156c-7-16 0-31 10-31s17 15 10 31z"/>'),
    "growth": _a("#fff3d6", (262, 46, 20, "#ffd77a"),
        '<g fill="#00918f"><rect x="70" y="120" width="30" height="40"/><rect x="112" y="100" width="30" height="60"/><rect x="154" y="74" width="30" height="86"/><rect x="196" y="42" width="30" height="118"/></g>'
        '<g fill="#ffc145" stroke="#c98a10" stroke-width="2.5"><ellipse cx="85" cy="117" rx="17" ry="6"/><ellipse cx="127" cy="97" rx="17" ry="6"/><ellipse cx="127" cy="90" rx="17" ry="6"/><ellipse cx="169" cy="71" rx="17" ry="6"/><ellipse cx="169" cy="64" rx="17" ry="6"/><ellipse cx="169" cy="57" rx="17" ry="6"/><ellipse cx="211" cy="39" rx="17" ry="6"/><ellipse cx="211" cy="32" rx="17" ry="6"/><ellipse cx="211" cy="25" rx="17" ry="6"/><ellipse cx="211" cy="18" rx="17" ry="6"/></g>'),
    "paycheck": _a("#e6e8fa", (60, 46, 22, "#ffc145"),
        '<g transform="rotate(-5 165 88)"><rect x="82" y="46" width="166" height="88" rx="8" fill="#fff"/><path fill="#5b63d3" d="M82 54a8 8 0 0 1 8-8h150a8 8 0 0 1 8 8v12H82z"/>'
        '<path stroke="#c5cbd6" stroke-width="5" stroke-linecap="round" d="M96 84h64M96 97h44M96 118h30"/><rect x="184" y="78" width="50" height="22" rx="4" fill="#fff3d6"/><path stroke="#07364a" stroke-width="4" stroke-linecap="round" d="M194 89h30"/>'
        '<path fill="none" stroke="#d9482b" stroke-width="3" stroke-linecap="round" d="M182 120c6-9 9 5 14-2s8 5 12-1 9 3 22-2"/></g>'
        '<circle cx="254" cy="118" r="25" fill="#07364a"/><circle cx="254" cy="118" r="19" fill="#fff"/><path fill="none" stroke="#07364a" stroke-width="3.5" stroke-linecap="round" d="M254 107v11l8 5"/>'),
    "car": _a("#dff0f1", (70, 52, 26, "#ffc145"),
        '<path fill="#b7dcd9" d="M0 150l60-44 46 34 52-58 58 52 42-26 62 42z"/>'
        '<path fill="#d9482b" d="M76 146v-24c0-6 4-10 10-11l20-4 22-26c4-4 8-6 14-6h46c6 0 11 2 15 7l21 25 18 4c7 2 11 7 11 14v21z"/>'
        '<path fill="#dff3f5" d="M118 107l17-20c3-3 5-4 9-4h18v24zM170 83h17c4 0 7 1 9 4l16 20h-42z"/><g fill="#07364a"><circle cx="112" cy="146" r="17"/><circle cx="218" cy="146" r="17"/></g><g fill="#dfe7ea"><circle cx="112" cy="146" r="7"/><circle cx="218" cy="146" r="7"/></g><rect x="172" y="114" width="13" height="4" rx="2" fill="#7f2413"/><path fill="#ffc145" d="M247 118h6v9h-6z"/>'),
    "receipt": _a("#fde5df", (258, 50, 22, "#ffc145"),
        '<path fill="#fff" d="M112 22h92v124l-11.5-8-11.5 8-11.5-8-11.5 8-11.5-8-11.5 8-11.5-8-11.5 8z"/><path stroke="#c5cbd6" stroke-width="5" stroke-linecap="round" d="M126 42h36M126 56h48M126 70h30M184 42h8M184 56h8M184 70h8"/>'
        '<path stroke="#07364a" stroke-width="2.5" stroke-dasharray="5 5" d="M126 84h66"/><path stroke="#d9482b" stroke-width="7" stroke-linecap="round" d="M126 100h26M172 100h20"/><path stroke="#00918f" stroke-width="7" stroke-linecap="round" d="M126 117h18M178 117h14"/>'
        '<g fill="#ffc145" stroke="#c98a10" stroke-width="2.5"><ellipse cx="76" cy="146" rx="20" ry="7"/><ellipse cx="76" cy="137" rx="20" ry="7"/><ellipse cx="76" cy="128" rx="20" ry="7"/><ellipse cx="238" cy="146" rx="20" ry="7"/></g>'),
    "paint": _a("#fff3d6", (56, 46, 20, "#ffd77a"),
        '<path fill="#00918f" d="M96 0h128v96c0 7-10 7-10 0V78c0-7-11-7-11 0v36c0 8-12 8-12 0V84c0-7-11-7-11 0v14c0 7-11 7-11 0V76c0-7-12-7-12 0v48c0 8-12 8-12 0V82c0-7-11-7-11 0v18c0 7-12 7-12 0V78c0-6-12-6-12 0z"/>'
        '<path fill="none" stroke="#07364a" stroke-width="6" stroke-linejoin="round" stroke-linecap="round" d="M232 24h26v34h-44"/><rect x="88" y="10" width="146" height="30" rx="9" fill="#ffc145"/><rect x="88" y="28" width="146" height="12" rx="6" fill="#e8991c"/>'
        '<g><path fill="#fff" d="M242 108h54l-4 44h-46z"/><path fill="#5b63d3" d="M242 108h54l-1 14c-6 6-10-4-16 2s-9 10-14 2-12 3-22-4z"/><ellipse cx="269" cy="108" rx="27" ry="6" fill="#7a82e6"/></g>'),
    "clock": _a("#e6e8fa", (266, 48, 20, "#ffc145"),
        '<circle cx="150" cy="84" r="62" fill="#07364a"/><circle cx="150" cy="84" r="51" fill="#fff"/><path fill="#cdeeec" d="M150 84V37a47 47 0 0 1 41 70z"/><g stroke="#07364a" stroke-linecap="round" stroke-width="4"><path d="M150 40v7M150 121v7M106 84h7M187 84h7"/></g>'
        '<path fill="none" stroke="#07364a" stroke-width="5.5" stroke-linecap="round" d="M150 54v30l24 14"/><circle cx="150" cy="84" r="5" fill="#d9482b"/>'),
    "grades": _a("#f6e4ef", (62, 48, 22, "#ffc145"),
        '<g transform="rotate(4 160 86)"><rect x="104" y="20" width="106" height="134" rx="8" fill="#fff"/><path stroke="#c5cbd6" stroke-width="5" stroke-linecap="round" d="M120 74h50M120 90h62M120 106h40"/><circle cx="184" cy="48" r="17" fill="none" stroke="#d9482b" stroke-width="4"/><path fill="none" stroke="#d9482b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" d="M177 56l7-16 7 16M179.5 51h9"/><path stroke="#07364a" stroke-width="6" stroke-linecap="round" d="M120 42h32M120 54h20"/></g>'
        '<path fill="#e8991c" d="M226 142l34-76 14 6-34 76-15 10z"/><path fill="#d9482b" d="M260 66l4-9a7.6 7.6 0 0 1 14 6l-4 9z"/>'),
}


def sprite(tools, categories):
    sy = "".join(f'<symbol id="{k}" viewBox="0 0 48 48">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg xmlns="http://www.w3.org/2000/svg">{sy}</svg>'


def icon_id(t):
    return t["slug"] if t["slug"] in ICONS else f"cat-{t['cat']}"


# Which illustration stands for a tool (next-step cards, partner cards, featured cards). Fallback: by category.
ART_FOR = {
    "mortgage-calculator": "house", "rent-vs-buy-calculator": "house", "auto-loan-calculator": "car", "fuel-cost-calculator": "car", "mileage-reimbursement-calculator": "car", "markup-calculator": "receipt", "unit-price-calculator": "receipt",
    "salary-to-hourly": "paycheck", "hourly-to-salary": "paycheck", "raise-calculator": "paycheck", "overtime-pay-calculator": "paycheck",
    "tip-calculator": "receipt", "sales-tax-calculator": "receipt", "discount-calculator": "receipt", "credit-card-payoff-calculator": "receipt",
}
ART_CAT = {"money": "growth", "math": "receipt", "time": "clock", "health": "clock", "school": "grades", "home": "paint"}


def art_for(t):
    return ART_FOR.get(t["slug"]) or ART_CAT.get(t["cat"], "growth")
