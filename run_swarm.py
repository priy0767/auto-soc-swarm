from app.graph import app

# Test 1: A Safe Log
safe_log = '10.0.0.1 - - [12/Feb/2026:14:00:00] "GET /style.css HTTP/1.1" 200 532'

print("\n--- 🟢 RUNNING TEST 1 (Safe Log) ---")
result = app.invoke({"log_line": safe_log})
print("Final State:", result)


# Test 2: An Attack Log (With the bad IP we know)
attack_log = '185.220.101.43 - - [12/Feb/2026:14:05:00] "GET /admin/login.php?user=admin\' OR \'1\'=\'1 HTTP/1.1" 403 0'

print("\n--- 🔴 RUNNING TEST 2 (Attack Log) ---")
result = app.invoke({"log_line": attack_log})
print("\nFINAL REPORT:\n", result.get('hunter_report', "No Report"))