import pandas as pd


def extract_data(input_path: str, output_path: str):
    df = pd.read_csv(input_path)
    df.to_csv(output_path, index=False)
    print(f"[Extract] Data extracted and saved to {output_path}")
    return df


if __name__ == "__main__":
    extract_data("data/health_lifestyle_dataset.csv", "data/raw_data.csv")
