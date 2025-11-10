import os
import re
from collections import defaultdict

def load_documents(folder_path):
    documents = {}
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            with open(os.path.join(folder_path, filename), "r", encoding="utf-8") as file:
                documents[filename] = file.read().lower()
    return documents

def tokenize(text):
    return re.findall(r'\b[a-z0-9]+\b', text)

def build_dictionary(documents):
    all_terms = set()
    for content in documents.values():
        tokens = tokenize(content)
        all_terms.update(tokens)
    return sorted(list(all_terms))

def build_inverted_index(documents):
    inverted_index = defaultdict(set)
    for doc_name, content in documents.items():
        tokens = tokenize(content)
        for token in tokens:
            inverted_index[token].add(doc_name)
    return inverted_index

def boolean_retrieval(query, inverted_index):
    query = query.lower()
    tokens = query.split()
    result = set()
    operator = None
    for token in tokens:
        if token in ["and", "or", "not"]:
            operator = token
        else:
            postings = inverted_index.get(token, set())
            if not result:
                result = postings.copy()
            else:
                if operator == "and":
                    result = result.intersection(postings)
                elif operator == "or":
                    result = result.union(postings)
                elif operator == "not":
                    result = result.difference(postings)
    return result

if __name__ == "__main__":
    folder = "."  # current folder where main.py and sample txt files exist
    documents = load_documents(folder)
    print("Loaded documents:", list(documents.keys()))

    dictionary = build_dictionary(documents)
    print("\nDictionary (first 20 terms):", dictionary[:20])

    inverted_index = build_inverted_index(documents)
    print("\nSample of Inverted Index:")
    for term in list(inverted_index.keys())[:10]:
        print(f"{term}: {inverted_index[term]}")

    print("\nEnter Boolean queries using AND / OR / NOT (type 'exit' to quit)")
    while True:
        query = input("\nQuery: ")
        if query.lower() == "exit":
            print("Exiting Information Retrieval System.")
            break
        results = boolean_retrieval(query, inverted_index)
        if results:
            print("Documents found:", results)
        else:
            print("No documents matched the query.")
