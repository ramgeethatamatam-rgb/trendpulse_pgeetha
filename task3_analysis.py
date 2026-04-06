import pandas as pd
import os
def main():
    file_path = "data/trends_clean.csv"

    #check if file exists
    if (os.path.exists(file_path) == False):
        print("file not found")
        return

    #read csv file
    df = pd.read_csv(file_path)
    print("\n Data loaded successfully")

    # Total number of posts
    print("Total number os posts",len(df))

    # 2. number of posts per category using counts()
    print("Posts per Category:")
    print(df["category"].value_counts())

    # 3. average score per category using mean()
    print("Average Score per Category:")
    print(df.groupby("category")["score"].mean())

    print("\n----------------------\n")

    # 4. top 5 highest scored posts using head()
    print("Top 5 Posts by Score:")
    top_posts = df.sort_values(by="score", ascending=False).head(5)
    print(top_posts[["title", "score"]])

    print("\n----------------------\n")

    # 5. most active authors for first 3 rows
    print("Top Authors:")
    print(df["author"].value_counts().head(5))


if __name__ == "__main__":
    main()
