import pandas as pd

def clean_data(file_path):
    # Read the CSV file
    df = pd.read_csv(file_path)

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Fill missing values using forward fill
    df = df.fillna(method='ffill')

    # Convert 'date' column to datetime if it exists
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'], errors='coerce')

    # Save the cleaned data to a new file
    output_file = "cleaned_output.csv"
    df.to_csv(output_file, index=False)

    return f"Data cleaned successfully. Output saved as {output_file}"

if __name__ == "__main__":
    # Example usage with sample file name
    print(clean_data("sample_data.csv"))
