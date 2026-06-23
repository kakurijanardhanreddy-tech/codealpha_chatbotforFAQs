# ── IMPORTS ───────────────────────────────────────────────────
import nltk
import string
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from faqs import faqs

# ── SETUP ─────────────────────────────────────────────────────
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# ── STEP 1: PREPROCESS TEXT ───────────────────────────────────
def preprocess(text):
    # convert to lowercase
    text = text.lower()

    # remove punctuation like . , ! ? etc
    text = text.translate(str.maketrans('', '', string.punctuation))

    # tokenize — split sentence into individual words
    tokens = nltk.word_tokenize(text)

    # remove stopwords and lemmatize each word
    tokens = [
        lemmatizer.lemmatize(word)
        for word in tokens
        if word not in stop_words
    ]

    # join tokens back into a single string
    return ' '.join(tokens)


# ── STEP 2: PREPARE FAQ QUESTIONS ────────────────────────────
def get_faq_questions():
    # extract all questions from faqs list
    return [faq['question'] for faq in faqs]


# ── STEP 3: FIND BEST MATCHING FAQ ───────────────────────────
def get_best_match(user_question):

    # preprocess the user question
    cleaned_user_q = preprocess(user_question)

    # preprocess all FAQ questions
    faq_questions = get_faq_questions()
    cleaned_faqs  = [preprocess(q) for q in faq_questions]

    # add user question at the end of the list
    all_questions = cleaned_faqs + [cleaned_user_q]

    # convert all questions to TF-IDF vectors (numbers)
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(all_questions)

    # calculate cosine similarity between user question
    # and every FAQ question
    user_vector = tfidf_matrix[-1]        # last one is user question
    faq_vectors = tfidf_matrix[:-1]       # rest are FAQ questions

    similarity_scores = cosine_similarity(user_vector, faq_vectors)

    # find the index of the highest similarity score
    best_index = similarity_scores.argmax()
    best_score = similarity_scores[0][best_index]

    # if similarity is too low — no good match found
    if best_score < 0.2:
        return "Sorry, I could not find an answer to your question. Please contact support at support@shop.com"

    # return the answer of the best matching FAQ
    return faqs[best_index]['answer']


# ── STEP 4: QUICK TEST IN TERMINAL ───────────────────────────
if __name__ == '__main__':
    print("FAQ Chatbot is running!")
    print("Type 'quit' to exit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == 'quit':
            print("Bye! Have a great day!")
            break

        answer = get_best_match(user_input)
        print(f"Bot: {answer}\n")