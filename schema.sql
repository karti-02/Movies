CREATE DATABASE movie;
USE movie;

CREATE TABLE movies (
    movieId INT PRIMARY KEY,
    title VARCHAR(255),
    genres VARCHAR(255),
    director VARCHAR(255),
    plot TEXT,
    box_office VARCHAR(100)
);

CREATE TABLE ratings (
    ratingId INT AUTO_INCREMENT PRIMARY KEY,
    userId INT,
    movieId INT,
    rating FLOAT,
    timestamp BIGINT,
);

CREATE TABLE movies_enriched (
    movieId INT,
    title VARCHAR(255),
    year VARCHAR(10),
    genre VARCHAR(255),
    average_rating FLOAT,
    director VARCHAR(255),
    actors TEXT,
    plot TEXT,
    language VARCHAR(100),
    country VARCHAR(100),
    imdbRating FLOAT
);

