import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score  # <-- BACK TO: Silhouette Score
from io import StringIO


def generate_clustering_index(data_matrix_df: pd.DataFrame, max_k: int = 10):
    """
    Evaluates clustering performance using the Average Silhouette Score across a range of K values.

    A score near +1 indicates well-separated clusters, near 0 indicates overlapping
    clusters, and a negative score indicates data points assigned to the wrong cluster.

    This function assumes the input DataFrame is in the (Words x Documents) format.

    Args:
        data_matrix_df: DataFrame where rows are words and columns are documents.
        max_k: The maximum number of clusters (K) to test.
    """
    print("--- Starting Silhouette Score Analysis (WITH Transpose & PCA) ---")

    # 1. Transpose the Matrix: Documents must be rows, features (words) must be columns.
    document_features_df = data_matrix_df.T

    print(f"Original shape (Words x Docs): {data_matrix_df.shape}")

    # --- ROBUST PANDAS DATA CLEANING ---
    document_features_df = document_features_df.apply(pd.to_numeric, errors='coerce')
    document_features_df = document_features_df.fillna(0.0)
    X = document_features_df.values
    print("Data cleaned and prepared.")

    # Check for empty data after cleaning
    if X.shape[0] < 2:
        print("Error: Need at least 2 documents to perform clustering evaluation.")
        return
    if X.shape[1] == 0:
        print("Error: No features (words) found after cleaning the data.")
        return

    print(f"Clustering matrix initial shape (Docs x Words): {X.shape}")

    # 2. Scale the Data (Standardization)
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    print("Data scaled successfully.")

    # 3. Apply Dimensionality Reduction (PCA)
    try:
        pca = PCA(n_components=0.9)  # Preserve 90% of the variance
        X_reduced = pca.fit_transform(X_scaled)

        n_components_kept = X_reduced.shape[1]

        if n_components_kept < 1:
            print("Error: PCA reduced dimensionality too much (less than 1 component). Skipping PCA.")
            X_final = X_scaled
        elif n_components_kept == X_scaled.shape[1]:
            print("Warning: PCA kept all components. Data dimensionality not reduced.")
            X_final = X_scaled
        else:
            print(
                f"PCA reduced dimensionality: {X_scaled.shape[1]} features down to {n_components_kept} components (preserving 90% variance).")
            X_final = X_reduced

    except ValueError as e:
        print(f"PCA Error: {e}. Skipping dimensionality reduction.")
        X_final = X_scaled

    # 4. Calculate Silhouette Score for K=2 to max_k
    silhouette_scores = []

    # Silhouette Score requires K >= 2 and K <= N-1 samples
    num_samples = X_final.shape[0]
    final_max_k = min(max_k, num_samples - 1)
    k_range = range(2, final_max_k + 1)

    if not k_range:
        print("Error: Not enough samples or max_k is too low (need K >= 2).")
        return

    for k in k_range:
        # Initialize K-Means model
        kmeans = KMeans(n_clusters=k, random_state=42, n_init='auto')
        kmeans.fit(X_final)

        # Calculate Silhouette Score
        score = silhouette_score(X_final, kmeans.labels_)
        silhouette_scores.append((k, score))

    print(f"Silhouette Scores calculated for K=2 to K={final_max_k}.")

    # 5. Plot the Silhouette Score
    if not silhouette_scores:
        return

    k_values = [k for k, score in silhouette_scores]
    scores = [score for k, score in silhouette_scores]

    # Find the optimal K based on the highest score
    optimal_k, max_score = max(silhouette_scores, key=lambda x: x[1])

    plt.figure(figsize=(10, 6))
    plt.plot(k_values, scores, marker='o', linestyle='-', color='purple')

    # Highlight the optimal K
    plt.scatter(optimal_k, max_score, color='red', s=200,
                label=f'Optimal K = {optimal_k} (Score: {max_score:.3f})', zorder=5)

    plt.title('Silhouette Score Analysis for Optimal K (Document Clustering with PCA)')
    plt.xlabel('Number of Clusters (K)')
    plt.ylabel('Average Silhouette Score (Higher is Better)')
    plt.xticks(k_values)
    plt.legend()
    plt.grid(True, which='both', linestyle='--', linewidth=0.5)
    plt.show()

    print(f"\nPlot generated. The optimal K is {optimal_k} with the highest Silhouette Score of {max_score:.3f}.")

    return optimal_k


# --- Main Execution Block (Simulation) ---
if __name__ == "__main__":
    # --- SIMULATION DATA FORMAT (WORDS as INDEX x DOCUMENTS as COLUMNS) ---
    # This simulates the expected input format from your spreadsheet.

    # 20 Words (Rows) and 5 Documents (Columns).
    simulated_data = """
,Doc_A,Doc_B,Doc_C,Doc_D,Doc_E
word1,10,12,1,0,2
word2,5,7,0,1,0
word3,0,1,15,18,17
word4,2,3,2,1,0
word5,1,0,1,1,2
word6,15,18,0,0,1
word7,1,0,1,1,0
word8,2,3,10,12,13
word9,0,0,5,7,6
word10,1,2,0,1,0
word11,10,11,1,2,0
word12,5,6,0,1,1
word13,0,1,14,16,15
word14,2,3,2,1,0
word15,1,0,1,1,2
word16,16,19,0,0,1
word17,1,0,1,1,0
word18,3,4,11,13,14
word19,0,0,6,8,7
word20,1,2,0,1,0
"""


    data_df = pd.read_csv('ReducedAttributes_FirstCut - ReducedAttributes_FirstCut.csv')

    # Run the analysis. Since the simulation only has 5 documents, K should not exceed 5.
    generate_clustering_index(data_df, max_k=5)
    # Read the simulated data into a DataFrame

