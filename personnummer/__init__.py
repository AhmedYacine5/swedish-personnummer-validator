"""Swedish personnummer / samordningsnummer validation."""
import re

__all__ = ["luhn_valid", "validate_personnummer"]


def luhn_valid(digits):
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def _days(month, year):
    if month == 2:
        return 29 if (year is None or year % 4 == 0) and (year is None or year % 100 != 0 or year % 400 == 0) else 28
    return 30 if month in (4, 6, 9, 11) else 31


def validate_personnummer(value):
    s = value.strip()
    m = re.fullmatch(r"(?:(\d{2})(\d{2})|(\d{2}))(\d{2})(\d{2})([-+]?)(\d{3})(\d)", s)
    if not m:
        return {"valid": False, "reason": "expected YYMMDD-NNNC or YYYYMMDD-NNNC"}
    century, yy, mm, dd, sep, serial, check = m.group(1), m.group(2) or m.group(3), m.group(4), m.group(5), m.group(6), m.group(7), m.group(8)
    if century is not None:
        year_part = century + m.group(2)
        yy = m.group(2)
    else:
        year_part = None
    month, day = int(mm), int(dd)
    coordination = day > 60
    if coordination:
        day -= 60
    year = int(year_part) if year_part else None
    if not 1 <= month <= 12 or not 1 <= day <= _days(month, year):
        return {"valid": False, "reason": "not a real calendar date"}
    ten = yy + mm + dd + serial + check
    if not luhn_valid(ten):
        return {"valid": False, "reason": "Luhn check digit does not match"}
    out = {"valid": True, "reason": None, "coordination_number": coordination, "sex": "M" if int(serial[2]) % 2 else "F"}
    if year is not None:
        out["birth_date"] = "%04d-%02d-%02d" % (year, month, day)
    return out
