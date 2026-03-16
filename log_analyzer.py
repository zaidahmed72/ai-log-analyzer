def analyze_logs(logs):

    if "ERROR" in logs:
        return "Critical issue detected: Check database or server connection."

    elif "WARNING" in logs:
        return "Warning detected: System resources might be high."

    else:
        return "System running normally."