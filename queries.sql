--1. Movie with the highest average rating
SELECT m.title, AVG(r.rating) AS avg_rating
FROM movies m
JOIN ratings r ON m.movieId = r.movieId
GROUP BY m.title
ORDER BY avg_rating DESC
LIMIT 1;

--2. Top 5 genres with the highest average rating
SELECT m.genres, AVG(r.rating) AS avg_rating
FROM movies m
JOIN ratings r ON m.movieId = r.movieId
GROUP BY m.genres
ORDER BY avg_rating DESC
LIMIT 5;

--3. Director with the most movies
SELECT director, COUNT(*) AS total_movies
FROM movies
WHERE director IS NOT NULL
GROUP BY director
ORDER BY total_movies DESC
LIMIT 1;

--4. Average rating of movies released each year
SELECT SUBSTRING_INDEX(SUBSTRING_INDEX(title, '(', -1), ')', 1) AS release_year, AVG(r.rating) AS avg_rating
FROM movies m
JOIN ratings r ON m.movieId = r.movieId
WHERE title LIKE '%(%'
GROUP BY release_year
ORDER BY release_year;
