def check_eligibility(profile, rule):

    reasons = []

    eligible = True

    if profile.age < rule.min_age:
        eligible = False
        reasons.append(
            f"Minimum age required is {rule.min_age}"
        )

    if profile.age > rule.max_age:
        eligible = False
        reasons.append(
            f"Maximum age allowed is {rule.max_age}"
        )

    if (
        rule.qualification.lower()
        != "any degree"
        and
        profile.qualification.lower()
        != rule.qualification.lower()
    ):
        eligible = False
        reasons.append(
            "Qualification mismatch"
        )

    return {
        "eligible": eligible,
        "reason": ", ".join(reasons)
        if reasons
        else "Eligible"
    }

def check_eligibility(profile, rule):

    eligible = True
    reasons = []

    # Age Check
    if profile.age < rule.min_age:
        eligible = False
        reasons.append(
            f"Minimum age is {rule.min_age}"
        )

    if profile.age > rule.max_age:
        eligible = False
        reasons.append(
            f"Maximum age is {rule.max_age}"
        )

    # Qualification Check
    if (
        rule.qualification.lower() != "any degree"
        and
        profile.qualification.lower()
        != rule.qualification.lower()
    ):
        eligible = False
        reasons.append(
            "Qualification mismatch"
        )

    return {
        "eligible": eligible,
        "reason":
        "Eligible" if eligible
        else ", ".join(reasons)
    }