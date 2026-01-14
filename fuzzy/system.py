from skfuzzy import control as ctrl
from fuzzy.variables import create_variables
from fuzzy.rules import create_rules

def create_fuzzy_system():
    amount, time, risk_score, fraud_risk = create_variables()
    rules = create_rules(amount, risk_score, fraud_risk)

    system = ctrl.ControlSystem(rules)
    return ctrl.ControlSystemSimulation(system)


