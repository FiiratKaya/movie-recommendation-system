# Movie Recommendation System

## Overview
This project is a content-based movie recommendation system that suggests similar movies based on genre and description.

## Project Goal
The goal is to recommend movies that are similar to a given movie using text-based similarity.

## Technologies Used
- Python
- Pandas
- Scikit-learn

## Dataset
A small movie dataset containing:
- Title
- Genre
- Overview

## How It Works
- Combines genre and overview text
- Converts text into numerical vectors using CountVectorizer
- Calculates similarity using cosine similarity
- Recommends the most similar movies

## Example

Input:
```bash
Inception