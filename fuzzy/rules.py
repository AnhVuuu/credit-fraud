from skfuzzy import control as ctrl

def create_rules(amount, risk_score, fraud_risk):
    rules = [

        # High amount + high ML risk
        ctrl.Rule(amount['high'] & risk_score['high'], fraud_risk['high']),

        # Medium cases
        ctrl.Rule(amount['medium'] & risk_score['medium'], fraud_risk['medium']),

        # Low risk
        ctrl.Rule(amount['low'] & risk_score['low'], fraud_risk['low']),

        # Defensive rules (important)
        ctrl.Rule(risk_score['high'], fraud_risk['high']),
        ctrl.Rule(amount['high'], fraud_risk['high']),
    ]

    return rules
