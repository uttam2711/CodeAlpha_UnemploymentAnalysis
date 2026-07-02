import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ---------------------------------------
# Page Setup
# ---------------------------------------

st.set_page_config(
    page_title="Unemployment Analytics",
    page_icon="🌍",
    layout="wide"
)



# ---------------------------------------
# Load Data
# ---------------------------------------

df = pd.read_csv(
    "data/unemployment_processed.csv"
)


df["Year"] = df["Year"].astype(int)




# ---------------------------------------
# Sidebar
# ---------------------------------------

st.sidebar.title(
    "🌍 Unemployment Analytics"
)



st.sidebar.markdown(
"""
### About Project

🌍 **Global Unemployment Analysis**

A Data Analytics project analyzing worldwide unemployment patterns.

### Goal

Understand:

- Long term unemployment trends
- COVID-19 impact
- Country comparison
- Economic recovery patterns


### Built Using

- Python
- Pandas
- Seaborn
- Matplotlib
- Streamlit

"""
)




# ---------------------------------------
# Header
# ---------------------------------------


st.title(
    "🌍 Global Unemployment Intelligence Dashboard"
)


st.write(
    "Analyze worldwide unemployment trends, COVID impact and economic recovery patterns."
)




# ---------------------------------------
# KPI Section
# ---------------------------------------


latest_year = df["Year"].max()


latest_data = df[
    df["Year"] == latest_year
]



countries = (
    df["Country Name"]
    .nunique()
)



avg_unemployment = (

    latest_data["Unemployment Rate"]

    .mean()

)



highest_country = (

    latest_data

    .sort_values(

        "Unemployment Rate",

        ascending=False

    )

    .iloc[0]

    ["Country Name"]

)




c1,c2,c3 = st.columns(3)



c1.metric(

    "🌎 Countries",

    countries

)



c2.metric(

    "📊 Latest Avg Rate",

    f"{avg_unemployment:.2f}%"

)



c3.metric(

    "🔥 Highest Impact",

    highest_country

)




# Dataset Preview


with st.expander(
    "📂 View Dataset"
):


    st.dataframe(

        df.head(100)

    )




st.divider()





# ---------------------------------------
# Global Trend + COVID
# ---------------------------------------


left,right = st.columns(2)




with left:



    st.subheader(

        "📈 Global Trend (1991-2021)"

    )



    trend = (

        df.groupby("Year")

        ["Unemployment Rate"]

        .mean()

        .reset_index()

    )



    fig,ax = plt.subplots(

        figsize=(5,3)

    )



    sns.lineplot(

        data=trend,

        x="Year",

        y="Unemployment Rate",

        marker="o",

        ax=ax

    )



    ax.set_ylabel(

        "Rate (%)"

    )



    st.pyplot(

        fig,

        use_container_width=True

    )


    plt.close(fig)






with right:



    st.subheader(

        "🔥 COVID Impact"

    )



    covid = df[

        df["Year"].isin(

            [

                2019,

                2020,

                2021

            ]

        )

    ]



    covid_summary = (

        covid.groupby("Year")

        ["Unemployment Rate"]

        .mean()

        .reset_index()

    )



    fig,ax = plt.subplots(

        figsize=(5,3)

    )



    sns.barplot(

        data=covid_summary,

        x="Year",

        y="Unemployment Rate",

        ax=ax

    )



    ax.set_ylabel(

        "Rate (%)"

    )



    st.pyplot(

        fig,

        use_container_width=True

    )



    plt.close(fig)





st.divider()





# ---------------------------------------
# Country Explorer
# ---------------------------------------



st.subheader(

    "🌎 Country Unemployment Explorer"

)



country = st.selectbox(

    "Select Country",

    sorted(

        df["Country Name"]

        .unique()

    )

)




country_df = df[

    df["Country Name"]

    ==

    country

]





fig,ax = plt.subplots(

    figsize=(8,3)

)




sns.lineplot(

    data=country_df,

    x="Year",

    y="Unemployment Rate",

    marker="o",

    ax=ax

)



ax.set_title(

    f"{country} Unemployment Trend"

)



st.pyplot(

    fig,

    use_container_width=True

)



plt.close(fig)





st.divider()






# ---------------------------------------
# Top Countries Dynamic Analysis
# ---------------------------------------


left,right = st.columns(2)




with left:



    selected_year = st.selectbox(

        "Select Analysis Year",

        sorted(

            df["Year"].unique(),

            reverse=True

        )

    )




    st.subheader(

        f"🚨 Highest Unemployment Countries ({selected_year})"

    )




    top = (

        df[

            df["Year"]

            ==

            selected_year

        ]


        .sort_values(

            "Unemployment Rate",

            ascending=False

        )


        .head(10)

    )





    fig,ax = plt.subplots(

        figsize=(5,4)

    )



    sns.barplot(

        data=top,

        x="Unemployment Rate",

        y="Country Name",

        ax=ax

    )




    st.pyplot(

        fig,

        use_container_width=True

    )



    plt.close(fig)






with right:



    st.subheader(

        "💡 Key Insights"

    )




    st.info(
"""
Key Findings:

✓ COVID-19 created unemployment changes worldwide.

✓ Countries recovered at different speeds.

✓ Long term trends reveal economic stability.

✓ Analytics supports better policy decisions.

"""
    )






st.divider()





# ---------------------------------------
# Recovery Analysis
# ---------------------------------------


st.subheader(

    "📈 COVID Recovery Analysis"

)




recovery = df[

    df["Year"].isin(

        [

            2020,

            2021

        ]

    )

]





pivot = recovery.pivot(

    index="Country Name",

    columns="Year",

    values="Unemployment Rate"

)





pivot["Recovery Change"] = (

    pivot[2021]

    -

    pivot[2020]

)




st.write(

    "Countries with strongest unemployment improvement after COVID"

)




st.dataframe(

    pivot

    .sort_values(

        "Recovery Change"

    )

    .head(10)

)







# ---------------------------------------
# Footer
# ---------------------------------------



st.divider()



st.caption(

    "🌍 Global Unemployment Analysis | Data Analytics Portfolio Project"

)