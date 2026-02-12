import time

minutes = int(input("⏳ Timer length in minutes: "))
print(f"Timer started for {minutes} minute(s)...")
time.sleep(minutes * 60)
print("🔔 Time’s up!")
