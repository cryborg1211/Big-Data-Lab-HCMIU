import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter

def plot_bar_chart(word_counts, top_n=10):
    print(f"Exercise 5 - Generating Bar Chart for Top {top_n} Words...")
    most_common = word_counts.most_common(top_n)
    words, counts = zip(*most_common)
    
    plt.figure(figsize=(10, 6))
    plt.bar(words, counts, color='skyblue')
    plt.xlabel('Words')
    plt.ylabel('Frequency')
    plt.title(f'Top {top_n} Most Common Words')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_word_cloud(word_counts):
    print("Exercise 5 - Generating Word Cloud...")
    wc = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_counts)
    
    plt.figure(figsize=(10, 5))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.tight_layout()
    plt.show()

dummy_data = Counter({'data': 150, 'big': 120, 'analytics': 90, 'python': 80, 'model': 60})
plot_bar_chart(dummy_data, 5)
plot_word_cloud(dummy_data)