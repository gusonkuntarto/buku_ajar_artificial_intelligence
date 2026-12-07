import os
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier


class TourismQLearningAgent:
    """Agen Reinforcement Learning berbasis Q-Learning untuk navigasi rute wisata."""

    def __init__(self, states, actions, alpha=0.1, gamma=0.9):
        self.states = states
        self.actions = actions
        self.alpha = alpha
        self.gamma = gamma
        self.q_table = {s: {a: 0.0 for a in actions} for s in states}

    def update_q_value(self, state, action, reward, next_state):
        """Memperbarui nilai Q(s, a) menggunakan persamaan Bellman."""
        best_next_q = max(self.q_table[next_state].values())
        old_q = self.q_table[state][action]
        self.q_table[state][action] = old_q + self.alpha * (
            reward + self.gamma * best_next_q - old_q
        )


def run_learning_agent_demo(csv_path='wisata_nusantara.csv'):
    print("=== DEMO LEARNING AGENT (ML & Q-LEARNING) ===")
    if not os.path.exists(csv_path):
        print(f"Error: File '{csv_path}' tidak ditemukan. Silakan unduh dataset terlebih dahulu.")
        return

    df = pd.read_csv(csv_path)
    df_clean = df.dropna(subset=['latitude', 'longitude']).copy()
    X_geo = df_clean[['latitude', 'longitude']].values

    # 1. Unsupervised Learning
    print("\n--- 1. UNSUPERVISED LEARNING ---")
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10).fit(X_geo)
    agg = AgglomerativeClustering(n_clusters=3).fit(X_geo)
    print("Distribusi Kluster K-Means      :", pd.Series(kmeans.labels_).value_counts().to_dict())
    print("Distribusi Kluster Hierarchical :", pd.Series(agg.labels_).value_counts().to_dict())

    # 2. Supervised Learning
    print("\n--- 2. SUPERVISED LEARNING ---")
    reg_lin = LinearRegression().fit(X_geo[:, [0]], X_geo[:, 1])
    print(f"Linear Regression Coef: {reg_lin.coef_[0]:.4f}, Intercept: {reg_lin.intercept_:.4f}")

    df_clean['is_bali'] = (df_clean['provinsi'] == 'Bali').astype(int)
    clf_log = LogisticRegression().fit(X_geo, df_clean['is_bali'])
    clf_tree = DecisionTreeClassifier(max_depth=3).fit(X_geo, df_clean['is_bali'])
    print(f"Akurasi Logistic Regression : {clf_log.score(X_geo, df_clean['is_bali']):.4f}")
    print(f"Akurasi Decision Tree       : {clf_tree.score(X_geo, df_clean['is_bali']):.4f}")

    # 3. Reinforcement Learning (Q-Learning)
    print("\n--- 3. REINFORCEMENT LEARNING (Q-LEARNING) ---")
    states = ['Kota_Asal', 'Transit_Area', 'Destinasi_Utama']
    actions = ['Naik_Bus', 'Sewa_Mobil', 'Jalan_Kaki']
    rl_agent = TourismQLearningAgent(states, actions)

    for _ in range(100):
        rl_agent.update_q_value('Kota_Asal', 'Naik_Bus', reward=10, next_state='Transit_Area')
        rl_agent.update_q_value('Transit_Area', 'Sewa_Mobil', reward=50, next_state='Destinasi_Utama')

    print("Q-Table Terlatih (Kota_Asal):", rl_agent.q_table['Kota_Asal'])


if __name__ == '__main__':
    run_learning_agent_demo()