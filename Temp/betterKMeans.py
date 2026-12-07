import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import normalize
from scipy.spatial.distance import pdist, squareform


def calculate_centroid_distances(centroids: np.ndarray) -> np.ndarray:
    """Calculates and prints pairwise Euclidean distances between cluster centroids."""
    condensed_distances = pdist(centroids, metric='euclidean')
    distance_matrix = squareform(condensed_distances)

    k = centroids.shape[0]
    print("\n## Pairwise Centroid Distance Matrix (Euclidean)")

    # Generate and print the matrix header
    labels = [f"C{i}" for i in range(k)]
    header = "        " + "  ".join(f"{l:<6}" for l in labels)
    print(header)
    print("-" * len(header))

    # Print data rows line-by-line
    for i in range(k):
        row_str = f"C{i:<6}"
        for j in range(k):
            if i == j:
                row_str += f"{'--':<8}"
            else:
                row_str += f"{distance_matrix[i, j]:<8.4f}"
        print(row_str)

    print("\n## Individual Centroid Distances:")
    idx = 0
    for i in range(k):
        for j in range(i + 1, k):
            print(f"Distance C{i} to C{j}: {condensed_distances[idx]:.4f}")
            idx += 1

    return distance_matrix


def calculate_cluster_cohesion_custom(doc_vectors: np.ndarray, labels: np.ndarray, centroids: np.ndarray) -> pd.Series:
    """
    Calculates cluster cohesion strictly following the user's formula:
    Average across (n) reports of the Root Mean Squared Error across (m) features.

    Assumes `centroids` array already satisfies: y_j = sum(x_ij) / n
    """
    k = centroids.shape[0]
    m = doc_vectors.shape[1]  # m = number of features
    cohesion_stats = {}

    for i in range(k):
        cluster_points = doc_vectors[labels == i]
        n = len(cluster_points)  # n = number of reports in the cluster

        if n > 0:
            # 1. summation over j ((x(ij) - yj)^2)
            squared_diffs = (cluster_points - centroids[i]) ** 2
            sum_over_j = np.sum(squared_diffs, axis=1)

            # 2. square root ( [summation] / m )
            root_mean_sq_per_report = np.sqrt(sum_over_j / m)

            # 3. summation over i ( ... ) / n
            cohesion = np.sum(root_mean_sq_per_report) / n

            cohesion_stats[f"Cluster {i}"] = cohesion
        else:
            cohesion_stats[f"Cluster {i}"] = np.nan

    return pd.Series(cohesion_stats, name="Formula-Based Cohesion")


def run_clustering_pipeline(dataset_name: str, k: int):
    """Executes the clustering pipeline, prints metrics, and extracts top words."""
    print(f"\n{'=' * 50}\nExecuting Pipeline for k={k}")

    # 1. Data Ingestion & Formatting
    df = pd.read_csv(filepath)
    word_col = df.columns[0]  # Assumes first column contains the words

    # Isolate word features by truncating at 'Total Word Count'
    if 'Total Word Count' in df[word_col].values:
        cutoff_idx = df[df[word_col] == 'Total Word Count'].index[0]
        df = df.iloc[:cutoff_idx]

    words = df[word_col].values

    # Transpose so documents are rows and words are columns
    X_raw = df.iloc[:, 1:].T
    doc_names = X_raw.index.values
    X_matrix = X_raw.values.astype(float)

    # 3. K-Means Execution
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_matrix)
    centroids = kmeans.cluster_centers_

    # 4. Metric Calculations & Real-Time Console Printing
    distance_matrix = calculate_centroid_distances(centroids)
    cluster_radii = calculate_cluster_cohesion_custom(X_matrix, labels, centroids)

    doc_clusters = pd.DataFrame({'Document': doc_names, 'Cluster': labels})
    print(f"\n=== Document Counts per Cluster ===")
    print(doc_clusters['Cluster'].value_counts().sort_index())

    print("\n=== Cluster Radii (Cohesion) ===")
    print(cluster_radii)

    # 5. Extract Top Words per Cluster by Average Raw Frequency
    df_raw_counts = pd.DataFrame(X_matrix, columns=words)
    df_raw_counts['Cluster'] = labels
    cluster_raw_means = df_raw_counts.groupby('Cluster').mean()

    top_words_data = []
    for i in range(k):
        if i in cluster_raw_means.index:
            cluster_row = cluster_raw_means.loc[i]
            top_words = cluster_row.sort_values(ascending=False).head(40)
            for word, avg_raw_freq in top_words.items():
                top_words_data.append([f"Cluster {i}", word, avg_raw_freq])

    df_top_words = pd.DataFrame(top_words_data, columns=['Cluster', 'Word', 'Avg_Raw_Frequency'])

    # 6. Export Results
    doc_clusters.to_csv(f'A_Doc_Clusters.csv', index=False)
    pd.DataFrame(distance_matrix).to_csv(f'A_Distance_Matrix.csv', index=False)
    df_top_words.to_csv(f'A_Top40_Raw_Frequencies.csv', index=False)

    print(f"\nSuccess: Exported artifacts.")


# --- Main Execution Block ---
filepath = 'selectedFiveYearAnalysis.csv'

try:
    run_clustering_pipeline(filepath, 7)
except FileNotFoundError:
    print(f"Warning: Could not find {filepath}. Skipping.")