# Convert the video to mp3
import os 
import subprocess


files = os.listdir('videos')
print(files)

for file in files:
    tutorial_number = file.split(").")[0].split(") (")[1]
    file_name = file.split(" 720P")[0].split(".com")[1]
    print(tutorial_number, file_name)
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])

# for file in files:
#     tutorial_number = file.split("(")[0].split("_#")[1]
#     Basic_Structure_of_an_HTML_Website___Sigma_Web_Development_Course_-_Tutorial_#3(720p).mp4
#     file_name = file.split("___")[0]
#     print(tutorial_number, file_name)
#     # subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])
    