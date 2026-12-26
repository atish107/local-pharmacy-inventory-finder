import pandas as pd 
import matplotlib.pyplot as plt 
from sklearn.preprocessing import StandardScaler 
from scipy.cluster.hierarchy import linkage, dendrogram 
df = pd.DataFrame({'Product':['A','B','C','D','E'], 'Price':[100,120,500,520,250], 'Rating':[4.2,4.0,4.8,4.7,3.5], 'Number_of_Sales':[80,75,20,25,50]}) 
X = StandardScaler().fit_transform(df[['Price','Rating','Number_of_Sales']])
Z = linkage(X, method='ward')
plt.figure(figsize=(8,4)); dendrogram(Z, labels=df['Product'].tolist()) 
plt.title('Product Similarity Dendrogram'); 
plt.xlabel('Product'); 
plt.ylabel('Distance') 
plt.tight_layout(); 
plt.show()