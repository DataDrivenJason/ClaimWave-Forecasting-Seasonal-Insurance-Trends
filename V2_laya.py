import numpy as np
import pandas as pd
import random
from faker import Faker
from datetime import date, datetime

faker = Faker()
np.random.seed(42)
random.seed(42)

n = 10000
years = np.random.choice(range(2019, 2026), n)
regions = ["Leinster", "Munster", "Connacht", "Ulster"]
specialties = ['Cardiology', 'Oncology', 'Orthopedics', 'Neurology', 'Dermatology']
hospitals = ['St. Marys', 'Beacon', 'Bon Secours', 'Blackrock', 'Cork Private']
age_groups = ['18-34', '35-49', '50-64', '65+']

# base claim cost per specialty
base_cost = {
    'Cardiology': 2000,
    'Oncology': 3500,
    'Orthopedics': 2500,
    'Neurology': 1800,
    'Dermatology': 800
}

# base annual premium by age band (older => higher)
base_premium = {
    '18-34': 800,
    '35-49': 1100,
    '50-64': 1500,
    '65+': 2200
}

# --- NEW: right-skewed Beta(a,b) parameters per age group (a<b keeps right skew).
# Means rise with age: E[Beta(a,b)] = a/(a+b)
beta_shapes = {
    '18-34': (1.0, 12.0),   # mean ~0.077, right-skewed
    '35-49': (1.4, 10.0),   # mean ~0.123
    '50-64': (1.8, 8.0),    # mean ~0.184
    '65+':   (2.2, 6.0)     # mean ~0.268
}

# --- NEW: baseline annual readmission count means (used to scale NegBin)
# Will be further scaled by the sampled 30-day probability
baseline_mu_counts = {
    '18-34': 0.06,
    '35-49': 0.10,
    '50-64': 0.16,
    '65+':   0.28
}

# dispersion ("size") for Negative Binomial: smaller => more overdispersion/right skew
neg_bin_size = 1.5  # r parameter

data = []
for i in range(n):
    specialty = random.choice(specialties)
    year = int(random.choice(years))
    inflation = 1 + 0.05 * (year - 2019)  # 5% annual inflation on claims
    base = base_cost[specialty]
    age_group = random.choice(age_groups)

    # claims: age adjustment
    age_adj = np.random.normal(1.0, 0.15) + (0.2 if age_group == '65+' else 0)
    claim_amount = abs(np.random.normal(base * inflation * age_adj, 300))

    # premium: inflation + risk loading increasing with age
    premium_base = base_premium[age_group]
    premium_inflation = 1 + 0.03 * (year - 2019)  # 3% annual premium drift
    risk_loading = np.random.normal(1.0, 0.10) + (0.15 if age_group == '65+' else 0)
    membership_cost = round(premium_base * premium_inflation * risk_loading, 2)

    # --- NEW: right-skewed 30-day readmission probability rising with age
    a, b = beta_shapes[age_group]
    readmit_prob_30d = float(np.random.beta(a, b))  # in (0,1), right-skewed; mean rises with age

    # optional micro-correlation with severity: higher claim nudges prob up slightly
    # (keeps it in (0,1) and preserves right skew)
    severity_nudge = 0.00004  # tiny slope; tune if you want stronger link
    readmit_prob_30d = np.clip(readmit_prob_30d + severity_nudge * (claim_amount - base * inflation), 0.001, 0.95)

    # binary 30-day readmission flag
    readmitted_30d = int(np.random.rand() < readmit_prob_30d)

    # --- NEW: annual readmission counts (right-skewed Negative Binomial)
    # mean scales with age band baseline and the sampled 30-day probability
    mu = baseline_mu_counts[age_group] * (0.6 + 1.6 * readmit_prob_30d)  # keep means modest but age-responsive
    # Convert desired mean mu and size r into NegBin (r, p) where mean = r*(1-p)/p  =>  p = r/(r+mu)
    p_nb = neg_bin_size / (neg_bin_size + mu)
    readmissions_12m = np.random.negative_binomial(n=neg_bin_size, p=p_nb)

    record = {
        'claim_id': i + 1,
        'member_id': faker.uuid4(),
        'year': year,
        'hospital': random.choice(hospitals),
        'specialty': specialty,
        'region': random.choice(regions),
        'age_group': age_group,
        'claim_amount': round(claim_amount, 2),
        'membership_cost': membership_cost,
        'readmit_prob_30d': round(readmit_prob_30d, 4),
        'readmitted_30d': readmitted_30d,
        'readmissions_12m': int(readmissions_12m),
        'date_of_service': faker.date_between(
            start_date=date(year, 1, 1),
            end_date=date(year, 12, 31)
        )
    }
    data.append(record)

df = pd.DataFrame(data)

df.to_csv("synthetic_claims_data.csv", index=False)
