def explain(error_rate, latency, risk, decision):
    reasons = []
    if error_rate > 5:
        reasons.append(f"error rate {error_rate:.2f}%")
    if latency > 200:
        reasons.append(f"latency {latency:.2f}ms")

    return (
        f"Decision={decision}, Risk={risk:.2f}, "
        f"Reason: {', '.join(reasons)}"
    )
