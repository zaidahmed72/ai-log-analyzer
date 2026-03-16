def ai_analysis(logs):

    if "ERROR" in logs:
        return "Database connection timeout detected. Possible fix: restart database or check network."

    elif "WARNING" in logs:
        return "System memory usage is high."

    else:
        return "System running normally."