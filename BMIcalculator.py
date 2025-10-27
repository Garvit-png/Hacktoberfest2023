def determine_weight_status(bmi):
    """Classify BMI into a weight category."""
    if bmi < 16.0:
        return "Severely Underweight"
    elif 16.0 <= bmi < 16.9:
        return "Very Underweight"
    elif 17.0 <= bmi < 18.4:
        return "Moderately Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal Weight"
    elif 25.0 <= bmi < 29.9:
        return "Overweight"
    elif 30.0 <= bmi < 34.9:
        return "Obese Class 1 (Moderate)"
    elif 35.0 <= bmi < 39.9:
        return "Obese Class 2 (Severe)"
    else:
        return "Obese Class 3 (Very Severe)"


def get_health_tip(status):
    """Return health suggestions based on BMI category."""
    tips = {
        "Severely Underweight": "⚠️ Consult a doctor — you may need a nutrition plan for healthy weight gain.",
        "Very Underweight": "🍎 Try eating more nutrient-dense foods and track your progress.",
        "Moderately Underweight": "🥗 Include more proteins and carbs in your diet for gradual improvement.",
        "Normal Weight": "✅ Great! Maintain your healthy lifestyle and regular exercise.",
        "Overweight": "💪 Incorporate regular exercise and watch portion sizes.",
        "Obese Class 1 (Moderate)": "⚠️ Focus on a balanced diet and moderate workouts.",
        "Obese Class 2 (Severe)": "🚨 Consider consulting a doctor or nutritionist for guidance.",
        "Obese Class 3 (Very Severe)": "❗ Immediate medical attention is advised — this BMI range is risky."
    }
    return tips.get(status, "")


def calculate_bmi(weight, height):
    """Calculate BMI and return the numeric value."""
    return weight / (height ** 2)


def main():
    print("=== BMI (Body Mass Index) Calculator ===\n")

    try:
        weight = float(input("Enter your weight (in kilograms): "))
        height = float(input("Enter your height (in meters): "))

        if weight <= 0 or height <= 0:
            print("❌ Weight and height must be positive values.")
            return

        bmi = calculate_bmi(weight, height)
        status = determine_weight_status(bmi)
        tip = get_health_tip(status)

        print("\n=== Results ===")
        print(f"Your BMI: {bmi:.2f}")
        print(f"Category: {status}")
        print(f"Advice: {tip}")

    except ValueError:
        print("⚠️ Invalid input! Please enter numeric values only.")


if __name__ == "__main__":
    main()
