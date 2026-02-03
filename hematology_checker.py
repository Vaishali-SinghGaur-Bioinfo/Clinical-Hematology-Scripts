# Simple Hematology Parameter Checker

def check_hematology_parameters(hemoglobin, wbc):
    """
    Checks if Hemoglobin and WBC count are within basic normal ranges.
    Normal Ranges: Hemoglobin (120-160 g/L), WBC (4.0-11.0 x10^9/L)
    """
    print(f"Checking parameters:")
    print(f"Hemoglobin: {hemoglobin} g/L")
    print(f"WBC Count: {wbc} x10^9/L\n")

    # Check Hemoglobin
    if hemoglobin < 120:
        print("RESULT: Anemia suggested (Low Hemoglobin).")
    elif hemoglobin > 160:
        print("RESULT: Polycythemia suggested (High Hemoglobin).")
    else:
        print("RESULT: Hemoglobin is within normal range.")

    # Check WBC
    if wbc < 4.0:
        print("RESULT: Leukopenia suggested (Low WBC count).")
    elif wbc > 11.0:
        print("RESULT: Leukocytosis suggested (High WBC count).")
    else:
        print("RESULT: WBC count is within normal range.")

# --- Example Usage ---
# You can change these values to test different scenarios:

# Example 1: Normal values
print("--- Test Case 1: Normal Values ---")
check_hematology_parameters(hemoglobin=145, wbc=7.5)
print("\n" + "="*40 + "\n")

# Example 2: Low Hemoglobin (Anemia)
print("--- Test Case 2: Anemia Example ---")
check_hematology_parameters(hemoglobin=110, wbc=12.0)
print("\n" + "="*40 + "\n")
