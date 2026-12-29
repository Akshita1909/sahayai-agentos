from app.schemes import SCHEMES


def check_scheme(scheme, age, has_account, is_taxpayer):
    reasons = []

    if age < scheme["min_age"] or age > scheme["max_age"]:
        reasons.append(f"age must be {scheme['min_age']} to {scheme['max_age']}")
    if scheme["needs_account"] and not has_account:
        reasons.append("needs a bank or post office account")
    if scheme["excludes_taxpayers"] and is_taxpayer:
        reasons.append("not open to current or past income-tax payers")

    return {
        "id": scheme["id"],
        "name": scheme["name"],
        # "may be" because only the bank or government can confirm it
        "status": "not eligible" if reasons else "may be eligible",
        "reasons": reasons,
        "sources": scheme["sources"],
    }


def check_all(age, has_account, is_taxpayer, schemes=SCHEMES):
    return [check_scheme(s, age, has_account, is_taxpayer) for s in schemes]
