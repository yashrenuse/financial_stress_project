import pandas as pd

def compute_stress_score(row):
    """
    Computes a Behavioural Financial Stress Score based on survey inputs.

    Higher score = higher financial stress.
    Score is calculated by assigning weighted points to risky behaviours.

    Why this matters:
    -----------------
    • EMI burden, emergency fund, job security, missed EMIs etc. strongly affect default probability.
    • These behavioural indicators are NOT captured by CIBIL.
    • So we convert them into risk points and sum them.
    """

    score = 0  # final score accumulator

    # ---------------------------------------------------------
    # 1) EMI BURDEN (Very strong indicator of stress)
    # ---------------------------------------------------------
    # emi_percentage is encoded as:
    # 0 → No EMI
    # 1 → <20%
    # 2 → 20–40%
    # 3 → 40–60%
    # 4 → >60%

    try:
        emi_pct = int(row.get("emi_percentage", 0))
    except:
        emi_pct = 0

    if emi_pct == 4:
        score += 5      # Very high EMI burden → massive stress
    elif emi_pct == 3:
        score += 3      # High EMI
    elif emi_pct == 2:
        score += 1      # Moderate EMI

    # ---------------------------------------------------------
    # 2) EMERGENCY FUND (Critical safety buffer)
    # ---------------------------------------------------------
    try:
        ef = int(row.get("emergency_months", 0))
    except:
        ef = 0

    if ef == 0:
        score += 3      # No emergency fund → high vulnerability
    elif ef < 3:
        score += 1      # Small emergency fund (<3 months)

    # ---------------------------------------------------------
    # 3) JOB SECURITY (Future income stability)
    # ---------------------------------------------------------
    # job_security: 1=very insecure, 2=insecure, 3=neutral, 4=secure, 5=very secure
    try:
        js = int(row.get("job_security", 3))
    except:
        js = 3

    if js <= 2:
        score += 2      # Low job security increases risk

    # ---------------------------------------------------------
    # 4) MEDICAL EMERGENCY (unexpected expenses)
    # ---------------------------------------------------------
    try:
        if int(row.get("medical_emergency", 0)) == 1:
            score += 3  # Medical emergency adds sudden financial stress
    except:
        pass

    # ---------------------------------------------------------
    # 5) SAVINGS TREND (Financial discipline)
    # ---------------------------------------------------------
    # 0 = Increased, 1 = Same, 2 = Decreased
    try:
        st = int(row.get("savings_trend", 0))
        if st == 2:
            score += 2  # Decreasing savings → bad financial cycle
    except:
        pass

    # ---------------------------------------------------------
    # 6) MISSED EMIs (Strong default predictor)
    # ---------------------------------------------------------
    try:
        me = int(row.get("missed_emi", 0))
        if me >= 3:
            score += 3      # Multiple missed EMIs = dangerous
        elif me >= 1:
            score += 1      # At least one missed EMI
    except:
        pass

    # ---------------------------------------------------------
    # 7) EMERGENCY ₹10,000 CAPACITY (Readiness for small shocks)
    # ---------------------------------------------------------
    # 0 = Cannot manage, 1 = Maybe, 2 = Yes
    try:
        e10 = int(row.get("emergency_10000", 0))
        if e10 == 2:
            score += 2
        elif e10 == 1:
            score += 1
    except:
        pass

    # ---------------------------------------------------------
    # 8) UNNECESSARY PURCHASES (Financial behaviour)
    # ---------------------------------------------------------
    # 0 = Rarely, 1 = Sometimes, 2 = Often
    try:
        unp = int(row.get("unnecessary_purchases", 0))
        if unp == 2:
            score += 1     # Frequent impulse buying → financial strain
    except:
        pass

    # ---------------------------------------------------------
    # Return final integer score
    # ---------------------------------------------------------
    return int(score)
