from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_cosine_similarity(text1, text2):
    # Clean and check inputs
    print("Text1:", repr(text1))
    print("Text2:", repr(text2))

    if not text1.strip() or not text2.strip():
        return 0.0  # No similarity if one or both are empty

    vectorizer = TfidfVectorizer(stop_words='english')

    try:
        tfidf_matrix = vectorizer.fit_transform([text1, text2])
    except ValueError as e:
        # Handle case where all words are stop words or empty
        if "empty vocabulary" in str(e):
            return 0.0
        else:
            raise e

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    return similarity
