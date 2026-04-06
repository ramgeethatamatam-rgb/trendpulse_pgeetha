# Task 2: Clean data and save as CSV

import pandas as pd
import os

def main():

    # file path change date if needed
    file_path = "data/trends_20260402.json"

    # check if file exists
    if os.path.exists(file_path) == False:
        print("file not found")
        return

    # load json file
    df = pd.read_json(file_path)

    print("Original Data Shape", df.shape)

    # remove duplicates
    df = df.drop_duplicates()

    # fill missing values
    df["score"] = df["score"].fillna(0)
    df["num_comments"] = df["num_comments"].fillna(0)
    df["author"] = df["author"].fillna("unknown")

    # remove rows with empty title  ✅ FIXED (inside function)
    df = df[df["title"].notna()]

    print("Cleaned Data Shape:", df.shape)

    # saving csv file
    output_path = "data/trends_clean.csv"
    df.to_csv(output_path, index=False)

    print("cleaned data saved to", output_path)


if __name__ == "__main__":
    main()