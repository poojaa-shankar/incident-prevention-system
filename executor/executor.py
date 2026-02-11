import time

def execute_action(decision):
    if decision == "AUTO_HEAL":
        print("🛠 Restarting service...")
        time.sleep(2)
        print("✅ Service restarted")
    elif decision == "ALERT_HUMAN":
        print("📣 Alert sent to human")
    else:
        print("✅ System stable")
