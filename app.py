from log_reader import read_logs
from ai_engine import ai_analysis

logs = read_logs()

print("Server Logs:")
print(logs)

result = ai_analysis(logs)

print("\nAI Explanation:")
print(result)