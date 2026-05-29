import whisper
import json
import os

model = whisper.load_model("base")
audios = os.listdir("audios")

for audio in audios:
    if("_" in audio):
        number = audio.split("_")[0]
        tital = audio.split("_")[1][:-4]
        result = model.transcribe(audio=f"audios/{audio}", word_timestamps=False)
        # result = model.transcribe(audio=f"audios/1_ A lot to share here.mp3", word_timestamps=False)

        chunks = []
        for segment in result["segments"]:
            chunks.append({"number": number,"tital": tital, "start": segment["start"], "end": segment["end"], "text": segment["text"]})
        
        chunks_with_metadata = {"chunks": chunks, "text": result["text"]}
  
        with open(f"jsons/{audio}.json", "w") as f:
            json.dump(chunks_with_metadata, f)
