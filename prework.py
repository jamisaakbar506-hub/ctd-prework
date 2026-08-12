# This script takes in a support ticket description and issue severity,
# then prints out the priority level and estimated response time.

ticket_id = "TCK-4521"     # string variable
queue_length = 12          # integer variable

issue_type = input("What type of issue is this? (network/hardware/software) ")
severity = input("How severe is it? (low/medium/high) ")

print(f"Logging ticket {ticket_id}. Current queue length: {queue_length} tickets.")

if severity.lower() == "high":
    print("Priority: URGENT — response within 30 minutes.")
elif severity.lower() == "medium":
    print("Priority: STANDARD — response within 4 hours.")
else:
    print("Priority: LOW — response within 1 business day.")

print(f"Issue category logged as: {issue_type}")
