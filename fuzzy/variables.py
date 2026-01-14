import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def create_variables():
    amount = ctrl.Antecedent(np.arange(0, 10001, 1), 'amount')
    time = ctrl.Antecedent(np.arange(0, 24, 1), 'time')
    risk_score = ctrl.Antecedent(np.arange(0, 1.01, 0.01), 'risk_score')

    fraud_risk = ctrl.Consequent(np.arange(0, 101, 1), 'fraud_risk')

    # ===== Amount =====
    amount['low'] = fuzz.trimf(amount.universe, [0, 0, 3000])
    amount['medium'] = fuzz.trimf(amount.universe, [2000, 5000, 8000])
    amount['high'] = fuzz.trimf(amount.universe, [6000, 10000, 10000])

    # ===== Risk score (from LGBM) =====
    risk_score['low'] = fuzz.trimf(risk_score.universe, [0, 0, 0.4])
    risk_score['medium'] = fuzz.trimf(risk_score.universe, [0.2, 0.5, 0.8])
    risk_score['high'] = fuzz.trimf(risk_score.universe, [0.6, 1.0, 1.0])

    # ===== Fraud risk (output) =====
    fraud_risk['low'] = fuzz.trimf(fraud_risk.universe, [0, 0, 40])
    fraud_risk['medium'] = fuzz.trimf(fraud_risk.universe, [30, 50, 70])
    fraud_risk['high'] = fuzz.trimf(fraud_risk.universe, [60, 100, 100])

    return amount, time, risk_score, fraud_risk

