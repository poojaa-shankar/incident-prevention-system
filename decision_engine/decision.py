def make_decision(risk):
    if risk > 0.85:
        return "AUTO_HEAL"
    elif risk > 0.6:
        return "ALERT_HUMAN"
    else:
        return "DO_NOTHING"
