# Attendance Recovery Computation

print("===== ATTENDANCE RECOVERY SYSTEM =====")

total_classes = int(input("Enter total classes conducted: "))
attended_classes = int(input("Enter classes attended: "))

target = 75

# Validate input
if total_classes <= 0:
    print("Invalid total number of classes")

elif attended_classes < 0 or attended_classes > total_classes:
    print("Invalid number of attended classes")

else:
    # Calculate current attendance
    current_attendance = (attended_classes / total_classes) * 100

    print("\nCurrent Attendance:",
          round(current_attendance, 2), "%")

    # Calculate minimum recovery classes
    if current_attendance >= target:
        print("Status: Eligible")
        required_classes = 0

    else:
        print("Status: Not Eligible")

        # Find minimum consecutive classes needed
        numerator = (target * total_classes) - (
            100 * attended_classes
        )

        required_classes = (numerator + 24) // 25

        print("Minimum consecutive classes required:",
              required_classes)

    # Future attendance scenarios
    scenarios = [5, 10, 20]

    print("\n===== FUTURE ATTENDANCE SCENARIOS =====")

    for future_classes in scenarios:

        new_attended = attended_classes + future_classes
        new_total = total_classes + future_classes

        new_percentage = (
            new_attended / new_total
        ) * 100

        print("\nIf student attends",
              future_classes, "more classes:")

        print("Updated Attendance:",
              round(new_percentage, 2), "%")

        if new_percentage >= target:
            print("Eligibility: Eligible")
        else:
            print("Eligibility: Not Eligible")

    print("\n===== FINAL REPORT =====")

    if required_classes == 0:
        print("Student already meets attendance eligibility.")
    else:
        print("Attend", required_classes,
              "consecutive classes to reach 75% attendance.")
