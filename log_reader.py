def read_logs():
    with open("sample.log", "r") as file:
        logs = file.read()
    return logs