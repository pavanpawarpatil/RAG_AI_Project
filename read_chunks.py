import requests
import os
import json
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def create_embedding(text_list):
    r = requests.post("http://Localhost:11434/api/embed", json={
        "model": "nomic-embed-text",
        "input": text_list
    })
    
    embedding = r.json()['embeddings']
    return embedding



jsons = os.listdir("jsons") # List all the json
my_dict = []
chunk_id = 0

for json_file in jsons:
    with open(f"jsons/{json_file}") as f: 
        content = json.load(f)
    print(f"Creating Embeddings for {json_file}")
    embeddings = create_embedding([c['text'] for c in content['chunks']])
        
    for i,chunk in enumerate(content['chunks']):
        chunk['chunk_id'] = chunk_id
        chunk['embedding'] = embeddings[i]
        chunk_id += 1
        my_dict.append(chunk)
    break
        
# print(my_dict)

df = pd.DataFrame.from_records(my_dict)
print(df)
incoming_query = input("Ask a Question: ")

question_embedding = create_embedding([incoming_query])[0]

# print(question_embedding)
# find similarities of question_embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding']).shape)
Similaritys = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
print(Similaritys)
top_results = 3
max_index = Similaritys.argsort()[::-1][0:top_results]
print(max_index)
new_df = df.loc[max_index]
print(new_df[["tital", "number", "text"]])
