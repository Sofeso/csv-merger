import os
import glob
import pandas as pd


def merge_csv_files(input_folder, output_file, delimiter=","):

    """
    Merges all CSV files in a folder into a single output CSV file.

    Args:
        input_folder (str): Path to folder containing CSV files
        output_file (str): Path for the merged output CSV file
    """

    # Find all CSV files in the input folder
    csv_files = glob.glob(os.path.join(input_folder, "*.csv"))

    if not csv_files:
        print(f"No CSV files found in '{input_folder}'")
        return

    print(f"Found {len(csv_files)} CSV file(s) to merge:")
    for f in csv_files:
        print(f"  - {f}")

    # Read and merge all files
    dataframes = []
    for file in csv_files:
        df = pd.read_csv(file, sep=delimiter)
        df["source_file"] = os.path.basename(file)  # track which file each row came from
        dataframes.append(df)

    merged_df = pd.concat(dataframes, ignore_index=True)

    # Save to output
    merged_df.to_csv(output_file, index=False, sep=delimiter)
    print(f"\n✅ Merged file saved to: {output_file}")
    print(f"   Total rows: {len(merged_df)}")


if __name__ == "__main__":
    input_folder = "sample_data"
    output_file = "output/merged.csv"

    merge_csv_files(input_folder, output_file)