import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style
sns.set_theme(style="whitegrid")

# Create output directory
os.makedirs("output", exist_ok=True)

def main():
    print("Loading data...")
    # Load sentiment data
    fg_df = pd.read_csv("fear_greed_index.csv")
    fg_df['date'] = pd.to_datetime(fg_df['date'])
    
    # Load historical data
    hist_df = pd.read_csv("historical_data.csv")
    
    # Parse IS Timestamp
    hist_df['DateTime IST'] = pd.to_datetime(hist_df['Timestamp IST'], format='%d-%m-%Y %H:%M', errors='coerce')
    hist_df['date'] = hist_df['DateTime IST'].dt.normalize()
    
    # Clean target columns
    hist_df['Closed PnL'] = pd.to_numeric(hist_df['Closed PnL'], errors='coerce').fillna(0)
    hist_df['Size USD'] = pd.to_numeric(hist_df['Size USD'], errors='coerce').fillna(0)
    
    print("Merging datasets...")
    # Merge on date
    merged_df = pd.merge(hist_df, fg_df[['date', 'value', 'classification']], on='date', how='left')
    
    # Drop rows without sentiment data
    merged_df = merged_df.dropna(subset=['classification'])
    
    print(f"Data merged successfully. Total records with sentiment: {len(merged_df)}")
    
    # Analysis 1: General Performance by Sentiment
    print("\n--- Performance by Market Sentiment ---")
    sentiment_perf = merged_df.groupby('classification').agg(
        Total_Trades=('Account', 'count'),
        Total_Volume_USD=('Size USD', 'sum'),
        Total_PnL=('Closed PnL', 'sum'),
        Average_PnL=('Closed PnL', 'mean')
    ).round(2)
    
    # Add Win Rate
    win_rate = merged_df[merged_df['Closed PnL'] > 0].groupby('classification').size() / merged_df.groupby('classification').size() * 100
    sentiment_perf['Win_Rate_%'] = win_rate.round(2)
    
    # Reorder index based on logical progression if possible
    order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    existing_order = [o for o in order if o in sentiment_perf.index]
    sentiment_perf = sentiment_perf.reindex(existing_order)
    
    print(sentiment_perf)
    sentiment_perf.to_csv("output/sentiment_performance.csv")
    
    # Plot 1: Total Volume by Sentiment
    plt.figure(figsize=(10, 6))
    sns.barplot(x=sentiment_perf.index, y='Total_Volume_USD', data=sentiment_perf, palette='viridis')
    plt.title('Trading Volume (USD) by Market Sentiment')
    plt.ylabel('Total Volume (USD)')
    plt.xlabel('Sentiment')
    plt.tight_layout()
    plt.savefig("output/volume_by_sentiment.png")
    plt.close()
    
    # Plot 2: Average PnL by Sentiment
    plt.figure(figsize=(10, 6))
    sns.barplot(x=sentiment_perf.index, y='Average_PnL', data=sentiment_perf, palette='coolwarm')
    plt.title('Average PnL by Market Sentiment')
    plt.ylabel('Average PnL (USD)')
    plt.xlabel('Sentiment')
    plt.axhline(0, color='black', linewidth=1.2)
    plt.tight_layout()
    plt.savefig("output/avg_pnl_by_sentiment.png")
    plt.close()
    
    # Analysis 2: Behavior Breakdown (Buy vs Sell)
    print("\n--- Behavior by Side and Sentiment ---")
    side_sentiment = merged_df.groupby(['classification', 'Side']).agg(
        Count=('Side', 'count'),
        Volume=('Size USD', 'sum')
    ).unstack()
    print(side_sentiment)
    
    # Plot 3: Trading Frequency by Side & Sentiment
    plt.figure(figsize=(12, 6))
    sns.countplot(data=merged_df, x='classification', hue='Side', order=existing_order, palette='Set2')
    plt.title('Trade Count by Side and Market Sentiment')
    plt.ylabel('Number of Trades')
    plt.xlabel('Sentiment')
    plt.tight_layout()
    plt.savefig("output/trade_count_by_side_sentiment.png")
    plt.close()

    # Generate a quick summary text
    with open("output/summary_report.txt", "w") as f:
        f.write("Trader Behavior Insights - Summary Report\n")
        f.write("=========================================\n\n")
        f.write("1. Overall Performance by Sentiment:\n")
        f.write(sentiment_perf.to_string())
        f.write("\n\n2. Trading Activity (Buy vs Sell) by Sentiment:\n")
        f.write(side_sentiment.to_string())
        f.write("\n\nEnd of Report.")

    print("Analysis complete. Results generated in 'output' folder.")

if __name__ == "__main__":
    main()
