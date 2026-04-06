# Task 1: Fetch trending posts from HackerNews and save as JSON

import requests  #call to API
import json #  To save data 
import os  # Manage folders
import time
from datetime import datetime # to create file name

# API endpoints
TOP_Stories_Url = "https://hacker-news.firebaseio.com/v0/topstories.json"
Item_Url = "https://hacker-news.firebaseio.com/v0/item/{}.json"

#Add this header to your requests
headers = {"User-Agent": "TrendPulse/1.0"}

#categories with keywords
CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# defining the function as storytitle as input and tells which category belongs to technology,worldnews......
def get_category(title):
    title = title.lower()
    for category, keywords in CATEGORIES.items():
        for word in keywords:
            if word in title:
                return category
    return None


def main():
    all_stories = []


 #step 1:Use the requests library to fetch the top story IDs, then fetch each story's details
    try:
        response = requests.get(TOP_Stories_Url, headers=headers)
        story_ids = response.json()[:150]
    except:
        print("Error fetching top stories")
        return

      #step 2 If a request fails, print a message and move on — don't crash the script
    for category in CATEGORIES:
        count = 0  #to track 50 stories per category

        for story_id in story_ids:
            if count >= 25:
                break

            try:
                url = Item_Url.format(story_id)
                resp = requests.get(url, headers=headers)

                # check request success
                if resp.status_code != 200:
                    continue

                story = resp.json()

                # skip if no data
                if story is None:
                    continue

            except:
                print(f"Error for fetching story id {story_id}")
                continue

            # skip if no title
            if "title" not in story:
                continue

            title = story["title"]

            # check if title belongs to the category
            if get_category(title) == category:

                # extracting the required fields  from story
                data = {
                    "post_id": story.get("id"),
                    "title": title,
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

                all_stories.append(data)
                count += 1

            time.sleep(0.2)  # small delay to avoid API issues

        print(category, "collected:", count)
        time.sleep(2)

    # create data folder
    if os.path.exists("data") == False:
        os.mkdir("data")

    # create file name with today's date
    date = datetime.now().strftime("%Y%m%d")
    filename = "data/trends_" + date + ".json"

    # save file
    file = open(filename, "w")
    json.dump(all_stories, file)
    file.close()

    # print result
    print("Collected", len(all_stories), "stories.")
    print("Saved to", filename)

 # run program
if __name__ == "__main__":
    main()