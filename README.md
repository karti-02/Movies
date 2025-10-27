# Movie Data Pipeline

This project builds a simple data pipeline that reads movie and rating data, cleans and transforms it, enriches it with OMDb API data, and loads it into a MySQL database.

---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/karti-02/Movies.git
cd Movies


---

## HOW TO RUN — STEP BY STEP

1. **Open terminal / CMD**  
   `cd Movies`

2. **Install libraries**  
   `pip install -r requirements.txt`

3. **Start MySQL** and create database:  
   `mysql -u root -p < schema.sql`

4. **Run ETL script**  
   `python etl.py`

5. **Verify data**  
   In MySQL:
   ```sql
   USE movie;
   SELECT * FROM movies LIMIT 5;
   SELECT * FROM ratings LIMIT 5;

