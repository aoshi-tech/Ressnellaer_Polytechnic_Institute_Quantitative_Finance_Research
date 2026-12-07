import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
import numpy as np
import re
from collections import Counter
from scipy.spatial.distance import pdist, squareform


def get_top_word_frequencies(text_input: str, top_n: int = 40):
    """
    Analyzes text input to find the N most common words and their raw frequencies.

    Args:
        text_input (str): The raw text string to analyze.
        top_n (int): The number of top words to return. Defaults to 10.

    Returns:
        list: A list of tuples, where each tuple is (word, frequency_count).
              Returns an empty list if input is invalid.
    """
    if not text_input or len(text_input.strip()) < 10:
        print("Error: Input text is empty or too short.")
        return []

    print(f"--- Starting text processing to find top {top_n} words ---")

    # 1. Clean and Tokenize the text

    # Convert to lowercase
    text_lower = text_input.lower()

    # Use regex to remove all non-alphabetic characters (except whitespace)
    # and replace them with a space to ensure accurate token splitting.
    cleaned_text = re.sub(r'[^a-z\s]', ' ', text_lower)

    # Split the cleaned text into a list of individual words (tokens) by whitespace.
    word_list = cleaned_text.split()

    # 2. Filter and Count Word Frequencies

    # Filter out common English stop words and single-character words (like 'a', 'i')
    custom_stopwords = set(STOPWORDS)

    filtered_words = [
        word for word in word_list
        if word not in custom_stopwords and len(word) > 1
    ]

    if not filtered_words:
        print("Error: No meaningful words found after cleaning and filtering.")
        return []

    # Use Counter to calculate the frequency of each word
    word_frequencies = Counter(filtered_words)

    # 3. Get the top N most common words (returns a list of tuples)
    top_words_with_counts = word_frequencies.most_common(top_n)
    cleanedTwoDeeCounts = []
    for top_word_tuple in top_words_with_counts:
        tempArray = []
        for i in top_word_tuple:
            tempArray.append(i)
        cleanedTwoDeeCounts.append(tempArray)
    print(f"Total unique meaningful words found: {len(word_frequencies)}")

    return cleanedTwoDeeCounts


def generate_word_cloud_from_string(text_data: str, cluster, sector):
        """
        Processes text input, counts word frequencies using robust tokenization,
        and generates a word cloud image.

        The key fix for duplication is ensuring the text is cleaned and split
        correctly into single word tokens.

        Args:
            text_input (str): The raw text string to analyze.
            output_filename (str): Name of the file to save the image.
        """
        if not text_data:
            print("Error: Input text is empty.")
            return

        print("--- Starting text processing and word cloud generation ---")

        # 1. Clean and Tokenize the text

        # Convert to lowercase
        text_lower = text_data.lower()

        # FIX: This step is crucial. It removes all punctuation (like commas and periods)
        # and replaces them with a single space. This ensures that words separated
        # only by punctuation (e.g., "fox,jumps") or incorrectly formatted (like the reported bug)
        # are correctly split into separate tokens later.
        cleaned_text = re.sub(r'[^a-z\s]', ' ', text_lower)

        # Split the cleaned text into a list of individual words (tokens) by whitespace.
        # The split() function handles multiple spaces correctly.
        word_list = cleaned_text.split()

        # 2. Count Word Frequencies

        # Filter out common English stop words and single-character words (like 'a', 'i')
        custom_stopwords = set(STOPWORDS)

        filtered_words = [
            word for word in word_list
            if word not in custom_stopwords and len(word) > 1
        ]

        # Use Counter to calculate the frequency of each word
        word_frequencies = Counter(filtered_words)

        print(f"Total unique words counted: {len(word_frequencies)}")

        print(f"Total 10 words counted for {sector} cluster {cluster}: {get_top_word_frequencies(text_data)}")
        # 3. Generate Word Cloud

        # Create a WordCloud object
        wordcloud = WordCloud(
            width=1000,
            height=600,
            background_color='white',
            max_words=100,
            contour_width=3,
            contour_color='steelblue',
        )

        # Generate the cloud from the frequency dictionary
        wordcloud.generate_from_frequencies(word_frequencies)

        # 4. Display and Save
        plt.figure(figsize=(10, 6))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.axis("off")

        plt.title(f"110 Feature {sector} Sector Word Cloud for cluster {cluster}", fontsize=15)
        plt.show()

        print(f"Successfully generated word cloud and saved to")
        return get_top_word_frequencies(text_data)


def calculate_centroid_distances(centroids: np.ndarray):
    """
    Calculates the Euclidean distance between all pairs of cluster centroids.

    Args:
        centroids (np.ndarray): A NumPy array where each row is a centroid
                                (e.g., shape N_clusters x N_features).

    Returns:
        np.ndarray: A distance matrix (N_clusters x N_clusters).
    """

    # 1. Calculate pairwise distances using pdist
    # 'euclidean' is the standard distance metric, matching what K-Means minimizes.
    # pdist returns a condensed distance vector (only unique pairs: C0-C1, C0-C2, C1-C2, etc.)
    condensed_distances = pdist(centroids, metric='euclidean')

    # 2. Convert the condensed vector into a square distance matrix
    # The matrix is symmetric, with the diagonal being zero (distance from a centroid to itself).
    distance_matrix = squareform(condensed_distances)

    # 3. Print the results clearly

    print("## Pairwise Centroid Distance Matrix (Euclidean)")
    # Format the matrix for better readability

    # Create header row
    labels = [f"C{i}" for i in range(centroids.shape[0])]
    header = " " * 8 + "  ".join(f"{l:<6}" for l in labels)
    print(header)
    print("-" * len(header))

    # Print data rows
    for i in range(distance_matrix.shape[0]):
        row_str = f"C{i:<6}"
        for j in range(distance_matrix.shape[1]):
            # Skip the diagonal (distance to self) for clarity
            if i == j:
                row_str += f"{'--':<8}"
            else:
                row_str += f"{distance_matrix[i, j]:<8.4f}"
        print(row_str)

    print("\n## Individual Centroid Distances:")

    # Iterate through the unique pairs in the condensed format for a list output
    num_clusters = centroids.shape[0]
    k = 0
    for i in range(num_clusters):
        for j in range(i + 1, num_clusters):
            # Print the distance between Centroid i and Centroid j
            print(f"Distance C{i} to C{j}: {condensed_distances[k]:.4f}")
            k += 1

    return distance_matrix


def calculate_document_cluster_cohesion(doc_vectors: np.ndarray, cluster_labels: np.ndarray, centroids: np.ndarray) -> pd.Series:
    """
    Calculates the average Euclidean distance (cohesion/radius) of document vectors
    to their assigned cluster centroid for each cluster.

    Args:
        doc_vectors: A numpy array where each ROW is a document's word frequency vector.
        cluster_labels: A numpy array containing the cluster index assigned to each document.
        centroids: A numpy array where each row represents the centroid's word frequency profile.

    Returns:
        A pandas Series where the index is the cluster label and the value
        is the calculated average distance (radius) for that cluster.
    """

    k = centroids.shape[0]
    average_distances = {}

    for i in range(k):
        cluster_points = doc_vectors[cluster_labels == i]
        centroid = centroids[i]

        if cluster_points.shape[0] > 0:
            # Efficiently calculate Euclidean distance for all points in the cluster
            distances = np.linalg.norm(cluster_points - centroid, axis=1)
            avg_distance = np.mean(distances)

            label = f"Cluster {i}"
            average_distances[label] = avg_distance
        else:
            # Handle empty clusters
            label = f"Cluster {i} (Empty)"
            average_distances[label] = np.nan  # Use NaN for clarity

    radius_series = pd.Series(average_distances, name="Avg. Distance to Centroid (Radius)")

    return radius_series

#make changes here
dfOne = pd.read_csv('transposed_companyAttributes.csv')
#dfTwo = pd.read_csv('Construction_ReducedAttributes_SecondCut - Sheet1.csv')
#dfThree = pd.read_csv('Full_ReducedAttributes_SecondCut - Sheet.csv')
#dfList = [dfOne, dfTwo, dfThree]
dfList = [dfOne]
counter = 0
secondCount = 0

for df in dfList:
    Tdf = df.T
    original_doc_vectors = Tdf[1:].values.astype(float)
    feature_cols = df.columns[1:]
    if 'Total Word Count' in feature_cols:
        total_idx = feature_cols.get_loc('Total Word Count')
        feature_cols = feature_cols[:total_idx]

    data = df[feature_cols]

    X_docs = data.T
    X_docs.columns = df['Word']
    document_names = X_docs.index

    scaler = StandardScaler()
    X_docs.columns = X_docs.columns.astype(str)
    X_docs_normalized = X_docs.div(X_docs.sum(axis=1), axis=0).fillna(0)
    X_scaled = scaler.fit_transform(X_docs_normalized)

    inertias = []
    K_values = range(1, 11)

    for k in K_values:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        km.fit(X_scaled)
        inertias.append(km.inertia_)

    plt.figure(figsize=(8, 5))
    plt.plot(K_values, inertias, 'o-', color='darkblue')
    plt.title('Elbow Curve for Document Clustering')
    plt.xlabel('Number of Clusters (K)')
    plt.ylabel('Inertia')
    plt.grid(True)
    plt.show()

    k = 6

    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)
    my_centroids = kmeans.cluster_centers_
    distance_matrix = calculate_centroid_distances(my_centroids)
    predicted_labels = kmeans.labels_
    final_centroids = kmeans.cluster_centers_
    unique, counts = np.unique(predicted_labels, return_counts=True)
    doc_counts = dict(zip([f"Cluster {i}" for i in unique], counts))

    # Print them out
    print("## Documents per Cluster:")
    for cluster, count in doc_counts.items():
        print(f"{cluster}: {count} docs")
    cluster_radii = calculate_document_cluster_cohesion(
        X_scaled,
        predicted_labels,
        final_centroids
    )
    print("THESE ARE THE CLUSTER RADII")
    print(cluster_radii)

    doc_clusters = pd.DataFrame({'Document': document_names, 'Cluster': labels})
    print("\n=== Documents per Cluster ===")
    print(doc_clusters['Cluster'].value_counts().sort_index())

    cluster_summary = pd.DataFrame(X_docs)
    cluster_summary['Cluster'] = labels
    cluster_means = cluster_summary.groupby('Cluster').mean()

    feature_ranges = cluster_means.max() - cluster_means.min()
    distinct_words = feature_ranges.sort_values(ascending=False).head(15)
    print("\n=== Most Distinct Words Between Document Clusters ===")
    print(distinct_words)
    normalized_means = pd.DataFrame(X_scaled, columns=X_docs.columns)
    normalized_means['Cluster'] = labels
    centroid_analysis = normalized_means.groupby('Cluster').mean()

    print("\n=== RIGOROUS CHECK: Top 5 Normalized Topics per Cluster ===")
    for i in range(k):
        print(f"\n--- Cluster {i} ---")
        print(centroid_analysis.loc[i].sort_values(ascending=False).head(5))
    # --- FIX 2: Calculate Top Frequencies Mathematically ---
    topTenFrequencies = []

    # Loop through each cluster (0 through k-1)
    for cluster_idx in range(k):
        # Extract the mathematical averages we already calculated for this cluster
        if cluster_idx in cluster_means.index:
            cluster_row = cluster_means.loc[cluster_idx]

            # Sort to find the top 40 highest frequency words
            top_words = cluster_row.sort_values(ascending=False).head(40)

            # Append them in the exact format your export expects [word, avg_freq]
            for word, avg_freq in top_words.items():
                topTenFrequencies.append([word, avg_freq])
    print(distance_matrix)
    print(topTenFrequencies)
    dfDistance = pd.DataFrame(distance_matrix)
    dfTopTenFrequencies = pd.DataFrame(topTenFrequencies)
    if secondCount == 0:
        doc_clusters.to_csv('foodDoc_clusters.csv', index = False)
        dfDistance.to_csv('foodDistanceMatrix.csv')
        dfTopTenFrequencies.to_csv('foodTopTwemtyFrequencies.csv')
    elif secondCount == 1:
        doc_clusters.to_csv('constructionDoc_clusters.csv', index = False)
        dfDistance.to_csv('constructionDistanceMatrix.csv')
        dfTopTenFrequencies.to_csv('constructionTopFourtyFrequencies.csv')
    else:
        doc_clusters.to_csv('AllDocs_clusters.csv', index=False)
        dfDistance.to_csv('AllDistancesMatrix.csv')
        dfTopTenFrequencies.to_csv('AllTopFourtyFrequencies.csv')
    secondCount += 1

'''
for cluster_id in range(k):
    subset = doc_clusters[doc_clusters['Cluster'] == cluster_id]
    doc_names = subset['Document'].tolist()
    freq_dict = {doc: 1 for doc in doc_names}

    wc = WordCloud(width=800, height=400, background_color='white', colormap='viridis')
    wc.generate_from_frequencies(freq_dict)

    plt.figure(figsize=(8, 4))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.title(f'Word Cloud of Documents in Cluster {cluster_id}')
    plt.show()
'''




