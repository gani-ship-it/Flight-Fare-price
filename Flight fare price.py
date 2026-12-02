#!/usr/bin/env python
# coding: utf-8

# In[7]:


import pandas as pd
business=pd.read_csv("D:\\MSDC-BCA24015\\business.csv")
clean_dataset=pd.read_csv("D:\\MSDC-BCA24015\\Clean_Dataset.csv")
economy=pd.read_csv("D:\\MSDC-BCA24015\\economy.csv")


# In[8]:


import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os


# In[9]:


business


# In[10]:


clean_dataset


# In[11]:


economy


# In[12]:


business.info()


# In[13]:


clean_dataset.info()


# In[14]:


economy.info()


# In[15]:


plt.figure(figsize=(8,5))
sns.boxplot(data=clean_dataset,x="price",y="airline")

plt.title("Flight fare price")
plt.xlabel("price")
plt.ylabel("airline")
plt.show()


# In[16]:


sns.heatmap(clean_dataset.corr(numeric_only=True))


# In[17]:


sns.histplot(clean_dataset["price"])


# In[18]:


import pandas as pd
import numpy as np

df = pd.read_csv("clean_Dataset.csv")

print(df.head())
print(df.shape)
print(df.info())
print(df.isnull().sum())
print(df.describe())


df = df.drop_duplicates()

print(df["price"].describe())


# In[ ]:


import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10, 5))
sns.barplot(data=df, x="airline", y="price")
plt.xticks(rotation=45)
plt.title("Average Flight Price by Airline")
plt.show()

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="stops", y="price")
plt.title("Flight Price by Number of Stops")
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="days_left", y="price")
plt.title("Days Left vs Flight Price")
plt.show()









# In[ ]:


pip install git


# In[ ]:




