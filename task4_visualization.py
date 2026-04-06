import pandas as pd
import matplotlib.pyplot as plt
import os

def main():

    #file path copying  from trends_clean.csv
    file_path = "data/trends_clean.csv"

    #check the file whether exists in os 
    if os.path.exists(file_path) == False:
        print("File not Found")
        return
    
    # load the  csv file
    df = pd.read_csv(file_path)
    print("Data is loaded for the visualization")

    #post for the category
    category_counts = df["category"].value_counts()

    plt.figure()
    category_counts.plot(kind = "bar")
    plt.title("Post Per Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Plots")
    plt.show()

    # Average score per category
    avg_score = df.groupby("category")["score"].mean()

    plt.figure()
    avg_score.plot(kind = "bar")
    plt.title("Average per category")
    plt.xlabel("category")
    plt.ylabel("Average Score")
    plt.show()

    #Top 5 authors
    top_authors = df["author"].value_counts().head(5)

    plt.figure()
    top_authors.plot(kind = "bar")
    plt.title("Highest top authors ")
    plt.xlabel("Authors")
    plt.ylabel("No of posts")
    plt.show()


#Prevents auto-execution when importing
if __name__ == "__main__":
    main()
 




