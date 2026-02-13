'''Task: Restaurant Ratings
Analyze the distribution of aggregate
ratings and determine the most common
rating range.
Calculate the average number of votes
received by restaurants.'''
import pandas as pd
import matplotlib.pyplot as plt

# ===== Step 1: Load Dataset =====
df = pd.read_csv("restaurants.csv")

# ===== Step 2: Distribution of Aggregate Ratings =====
rating_counts = df['Aggregate rating'].value_counts().sort_index()

print("===== Distribution of Aggregate Ratings =====")
print(rating_counts)

# ===== Step 3: Create Histogram =====
plt.figure()
plt.hist(df['Aggregate rating'], bins=20)
plt.xlabel("Aggregate Rating")
plt.ylabel("Number of Restaurants")
plt.title("Distribution of Aggregate Ratings")
plt.show()

# ===== Step 4: Determine Most Common Rating Range =====
# Create rating ranges (bins)
bins = [0,1,2,3,4,5]
labels = ['0-1','1-2','2-3','3-4','4-5']

df['Rating Range'] = pd.cut(df['Aggregate rating'], bins=bins, labels=labels, include_lowest=True)

rating_range_counts = df['Rating Range'].value_counts().sort_index()

print("\n===== Most Common Rating Range =====")
print(rating_range_counts)

most_common_range = rating_range_counts.idxmax()
print("\nMost Common Rating Range:", most_common_range)

# ===== Step 5: Average Number of Votes =====
avg_votes = df['Votes'].mean()

print("\n===== Average Number of Votes per Restaurant =====")
print(round(avg_votes, 2))

# ===== Step 6: Save Results =====
rating_range_counts.to_csv("rating_range_distribution.csv")
pd.DataFrame({"Average Votes":[avg_votes]}).to_csv("average_votes.csv", index=False)

print("\nResults saved successfully!")
