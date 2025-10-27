import pandas as pd
import requests
import re
import time
import urllib.parse
from sqlalchemy import create_engine, text


OMDB_API_KEY = "5bf4a925"  
MYSQL_USER = "root"
MYSQL_PASSWORD = "tiger" 
MYSQL_HOST = "localhost"
MYSQL_DB = "movie"

# Extract Data
print("📥 Extracting data from CSV files...")

movies_df = pd.read_csv("movies.csv")
ratings_df = pd.read_csv("ratings.csv")

print(f"Extracted {len(movies_df)} movies and {len(ratings_df)} ratings.")

# Transform Data
print("Cleaning and transforming data")

movies_df.drop_duplicates(inplace=True)
ratings_df.dropna(inplace=True)

avg_ratings = ratings_df.groupby("movieId")["rating"].mean().reset_index()
avg_ratings.rename(columns={"rating": "average_rating"}, inplace=True)
movies_df = pd.merge(movies_df, avg_ratings, on="movieId", how="left")

print("Data cleaned and formatted.")

# Enrich with OMDb API
print("Fetching movie details from OMDb API..")

movie_details = []

for idx, row in movies_df.iterrows():
    title = row["title"]

    match = re.search(r"\((\d{4})\)", title)
    year = match.group(1) if match else ""

    clean_title = re.sub(r"\s*\(\d{4}\)", "", title).strip()
    encoded_title = urllib.parse.quote(clean_title)

    url = f"http://www.omdbapi.com/?t={encoded_title}&apikey={OMDB_API_KEY}"
    if year:
        url += f"&y={year}"

    try:
        response = requests.get(url, timeout=5)
        data = response.json()

        if data.get("Response") == "True":
            print(f"Found: {data['Title']} ({data['Year']})")
            movie_details.append({
                "movieId": row["movieId"],
                "title": clean_title,
                "year": data.get("Year"),
                "genre": data.get("Genre"),
                "average_rating": row["average_rating"],
                "director": data.get("Director"),
                "actors": data.get("Actors"),
                "plot": data.get("Plot"),
                "language": data.get("Language"),
                "country": data.get("Country"),
                "imdbRating": data.get("imdbRating")
            })
        else:
            print(f"Not found: {title}")

        time.sleep(0.3)

    except Exception as e:
        print(f"Error fetching {title}: {e}")

omdb_df = pd.DataFrame(movie_details)
print(f"Enriched {len(omdb_df)} movies with OMDb data.")

# Load into MySQL
print("Loading data into MySQL...")

engine = create_engine(f"mysql+mysqlconnector://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}/{MYSQL_DB}")

with engine.connect() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=0;"))

movies_df.to_sql("movies", con=engine, if_exists="replace", index=False)
ratings_df.to_sql("ratings", con=engine, if_exists="replace", index=False)
omdb_df.to_sql("movies_enriched", con=engine, if_exists="replace", index=False)

with engine.connect() as conn:
    conn.execute(text("SET FOREIGN_KEY_CHECKS=1;"))

print("Data successfully loaded into MySQL database!")
print("ETL pipeline completed successfully.")
