import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 1) Veriyi yükle
df = pd.read_csv("data/movies.csv")

# 2) Özellikleri birleştir
df["combined_features"] = df["genre"] + " " + df["overview"]

# 3) Metni sayısal hale getir
vectorizer = CountVectorizer()
feature_matrix = vectorizer.fit_transform(df["combined_features"])

# 4) Benzerlik matrisi oluştur
similarity = cosine_similarity(feature_matrix)


# 5) Öneri fonksiyonu
def recommend(movie_title):
    if movie_title not in df["title"].values:
        return ["Film bulunamadı"]

    index = df[df["title"] == movie_title].index[0]

    scores = list(enumerate(similarity[index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    recommendations = []
    for i in scores[1:6]:
        recommendations.append(df.iloc[i[0]]["title"])

    return recommendations


# 6) Test
if __name__ == "__main__":
    movie = "Inception"
    print(f"\nRecommended movies for '{movie}':\n")
    
    recs = recommend(movie)
    for r in recs:
        print("-", r)