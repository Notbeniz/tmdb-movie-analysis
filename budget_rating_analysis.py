import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/tmdb_5000_movies.csv')

filtered_df = df[(df['budget'] > 0) & (df['vote_count'] > 0)]

def calculate_correlation(filtered_df):
    return filtered_df['budget'].corr(filtered_df['vote_average'])
    
def plot_budget_rating(filtered_df):
    plt.scatter(filtered_df['budget'], filtered_df['vote_average'], alpha=0.4)
    plt.xlabel('Budget')
    plt.ylabel('Average Rating')
    plt.title('Budget vs. Movie Rating')
    plt.show()

plot_budget_rating(filtered_df)