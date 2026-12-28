import streamlit as st
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title="PCA Customer Map",layout="wide")
st.title("📊 PCA Customer Map")
st.caption("PCA Customer Map | Retail analytics")
st.info("Why use it? PCA converts correlated numeric features into fewer axes while preserving variance. Scale first; components are less directly interpretable.")
up=st.file_uploader("Upload your CSV (optional)",type=["csv"])
@st.cache_data
def sample(): return pd.read_csv(Path(__file__).with_name("retail_customer_orders.csv"))
data=pd.read_csv(up) if up else sample()
if data.empty:
    st.error("The CSV contains no rows. Upload a non-empty dataset.")
    st.stop()
st.write("Business problem: Project scaled numeric customer attributes into two principal components.")
st.write("How it works: inspect data → apply the technique → review/export the result.")
st.dataframe(data.head(10),width="stretch")
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
if len(data)<2: st.error("PCA requires at least two rows."); st.stop()
cols=data.select_dtypes("number").columns.tolist()
chosen=st.multiselect("Numeric columns for PCA",cols,default=cols[:min(5,len(cols))])
if len(chosen)<2: st.warning("Select at least two numeric columns."); st.stop()
x=SimpleImputer(strategy="median").fit_transform(data[chosen])
x=StandardScaler().fit_transform(x)
pca=PCA(n_components=2,random_state=42); z=pca.fit_transform(x)
st.metric("Variance retained by PC1 + PC2",f"{pca.explained_variance_ratio_.sum()*100:.1f}%")
fig,ax=plt.subplots(); ax.scatter(z[:,0],z[:,1],alpha=.5,s=14); ax.set_xlabel("PC1"); ax.set_ylabel("PC2"); st.pyplot(fig); plt.close(fig)
st.write(pd.DataFrame({"Component":["PC1","PC2"],"Explained variance":pca.explained_variance_ratio_}))
