import os
os.environ["LOKY_MAX_CPU_COUNT"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"

import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_limits

iris = load_iris()
X = iris.data

k = 3
model = KMeans(n_clusters=k, random_state=1)
with threadpool_limits(limits=1):
    model.fit(X)

labels = model.labels_
centroids = model.cluster_centers_

colors = ['r', 'g', 'b']

for i in range(k):
    plt.scatter(X[labels == i, 0], X[labels == i, 1],
                c=colors[i], label=f'Cluster {i+1}')

plt.scatter(centroids[:, 0], centroids[:, 1],
            marker='x', c='black', label='Centroids')

plt.title('K-Means Clustering on Iris Dataset')
plt.xlabel('Sepal Length')
plt.ylabel('Sepal Width')
plt.legend()
plt.show()