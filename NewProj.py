import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st 

#Loading the Dataset 
df=pd.read_csv("netflix_titles.csv")

# page configuration 
st.set_page_config(page_title="Netflix Movies & Shows",layout="wide")

#clean data 
df['date_added']=pd.to_datetime(df['date_added'],errors='coerce')
df['duration']=df['duration'].fillna("unknown")
df['rating']=df['rating'].fillna("Not Rated")

# App title
st.title("Netflix Movies & Shows Explorer")
st.markdown("Use the search or filters in the sidebar to explore Netflix's Content")

# search bar
search_term=st.text_input("Search for a Movie or TV shoe")

if search_term:
    results=df[df['title'].str.contains(search_term,case=False,na=False)]
    if not results.empty:
        st.success(f"Found{len(results)}.result(s) for **'{search_term}'**")
        st.dataframe(results[['title','type','release_year','country','rating','listed_in','duration']])
    else:
        st.error("No match found on Netflix Dataset")
st.divider()

# side bar filters
st.sidebar.header("Filter Options")

type_filter=st.sidebar.multiselect("Select Type",options=df['type'].unique(),default=df['type'].unique())
genre_filter=st.sidebar.multiselect("Select Genre",options=sorted(df['listed_in'].dropna().unique()))
country_filter=st.sidebar.multiselect("Select Country",options=sorted(df['country'].dropna().unique()))
director_filter=st.sidebar.multiselect("Select Director",options=sorted(df['director'].dropna().unique()))
release_year=st.sidebar.slider("Select Release Year",int(df['release_year'].min()),int(df['release_year'].max()),(2010,2021))
duration_filter=st.sidebar.text_input("Filter by Duration(eg.'90 min' or '2 season')") 

top_rated=st.sidebar.checkbox("Show Top Rated(based on TV Ratings)")

#filtering logic
filtered_df=df[
    (df['type'].isin(type_filter)) & 
    (df['release_year'].between(release_year[0],release_year[1]))
]
if genre_filter:
    filtered_df=filtered_df[filtered_df['listed_in'].isin(genre_filter)]
if country_filter:
    filtered_df=filtered_df[filtered_df['country'].isin(country_filter)]
if director_filter:
    filtered_df=filtered_df[filtered_df['director'].isin(director_filter)]
if duration_filter:
    filtered_df=filtered_df[filtered_df['duration'].str.contains(duration_filter,case=False,na=False)]

# Top rated section
if top_rated:
    top_ratings=['TV-MA','R','TV-14','PG-13']
    filtered_df=filtered_df[filtered_df['rating'].isin(top_ratings)]

# Display results
st.subheader("Filtered Titles")
st.write(f"Total Results:{len(filtered_df)}")
st.dataframe(filtered_df[['title','type','release_year','country','rating','listed_in','duration']].head(30)) 

#optionals insights
st.divider()
st.subheader("Insights")

col1,col2=st.columns(2)

with col1:
    st.markdown("**Top 10 Countries by Number of Titles**")
    country_count=filtered_df['country'].value_counts().head(10)
    st.bar_chart(country_count)

with col2:
    st.markdown("**Content Type Split**")
    type_count=filtered_df['type'].value_counts()
    st.bar_chart(type_count)
