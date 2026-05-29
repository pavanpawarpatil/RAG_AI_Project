import requests
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib


def create_embedding(text_list):
    r = requests.post("http://Localhost:11434/api/embed", json={
        "model": "nomic-embed-text",
        "input": text_list
    })
    
    embedding = r.json()['embeddings']
    return embedding

def inference(prompt):
    r = requests.post("http://Localhost:11434/api/generate", json={
        "model": "llama3.2:1b",
        "prompt": prompt,
        "stream": False
    })
    
    
    response = r.json()
    print(response)
    return response
    
df = joblib.load('embeddings.joblib')


incoming_query = input("Ask a Question: ")
question_embedding = create_embedding([incoming_query])[0]

# print(question_embedding)
# find similarities of question_embedding with other embeddings
# print(np.vstack(df['embedding'].values))
# print(np.vstack(df['embedding']).shape)
Similaritys = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()
# print(Similaritys)
top_results = 3
max_index = Similaritys.argsort()[::-1][0:top_results]
# print(max_index)
new_df = df.loc[max_index]
# print(new_df[["tital", "number", "text"]])

prompt = f'''Hear are video chunks containing video tital, video number, start time in sec, end time in sec,the text at that time:

{new_df[["tital", "number", "start", "end", "text"]].to_json(orient="records")}
----------------------------------------------

{incoming_query}
User asked this question related to the video chunks, you have to answer where and how much content is taught in which video ( in which video and at wht timestamp) and guide the user to go that particular video.
if user asks unrelated question, tell him that you can only answer question related to the course
'''

with open("prompt.txt", "w") as f:
    f.write(prompt)

response = inference(prompt)["response"]
print(response)

with open("response.txt", "w") as f:
    f.write(response)


# for index, item in new_df.iterrows():
#     print(index, item["tital"], item["number"], item["text"], item["start"], item["end"])