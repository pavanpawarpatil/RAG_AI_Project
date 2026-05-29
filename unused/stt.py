import whisper
import json

model = whisper.load_model("base")

result = model.transcribe(audio="audios/1_ A lot to share here.mp3")
print(result["segments"])
chunks = []
for segment in result["segments"]:
    chunks.append({"start": segment["start"], "end": segment["end"], "text": segment["text"]})
    
print(chunks)

with open("output.json", "w") as f:
    json.dump(chunks, f)