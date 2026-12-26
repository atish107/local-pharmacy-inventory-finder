import pandas as pd 
from sklearn.ensemble import RandomForestClassifier 
from sklearn.preprocessing import StandardScaler 
from sklearn.decomposition import PCA 
df = pd.DataFrame({ 
'Application_ID':range(1,11),'Age':[22,35,45,28,52,31,40,26,48,33], 
'Income':[25000,60000,80000,32000,90000,45000,70000,28000,85000,50000], 
'Credit_Score':[610,720,760,630,790,680,740,600,770,700], 
'Loan_Amount':[100000,200000,250000,120000,300000,150000,220000,90000,280000,180000], 
'Employment_Years':[1,8,15,3,20,5,12,2,18,7],'Debt_Ratio':[.45,.25,.2,.4,.15,.3,.22,.5,.18,.28], 
'Loan_Status':['Rejected','Approved','Approved','Rejected','Approved','Approved','Approved','Rejected','Approved,'Approved','Rejected')
pproved']}) 
X=df.drop(columns=['Application_ID','Loan_Status']); y=df['Loan_Status'] 
m=RandomForestClassifier(random_state=1).fit(X,y) 
print('Feature importance:\n',pd.Series(m.feature_importances_,index=X.columns).sort_values(ascending=False)) 
Z=StandardScaler().fit_transform(X) 
pca=PCA(n_components=2); reduced=pca.fit_transform(Z) 
print('PCA (first 2 components):\n',reduced)