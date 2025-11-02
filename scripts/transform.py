import pandas as pd


def transform_data(input_path: str, output_path: str):
    df = pd.read_csv(input_path)

    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    df = df.drop_duplicates()

    df = df.fillna({
        "age": df["age"].median() if "age" in df.columns else None,
        "daily_steps": df["daily_steps"].median() if "daily_steps" in df.columns else None
    })

    if {"weight_kg", "height_cm"}.issubset(df.columns):
        df["bmi"] = df["weight_kg"] / ((df["height_cm"] / 100) ** 2)

        def bmi_category(bmi):
            if bmi < 18.5:
                return "Underweight"
            elif bmi < 25:
                return "Normal"
            elif bmi < 30:
                return "Overweight"
            else:
                return "Obese"

        df["bmi_category"] = df["bmi"].apply(bmi_category)

    if "daily_steps" in df.columns:
        df["activity_level"] = df["daily_steps"].apply(
            lambda x: "Low" if x < 5000 else (
                "Moderate" if x < 10000 else "High")
        )

    df.to_csv(output_path, index=False)
    print(f"[Transform] Cleaned data saved to {output_path}")
    return df


if __name__ == "__main__":
    transform_data("data/raw_data.csv", "data/cleaned_data.csv")
