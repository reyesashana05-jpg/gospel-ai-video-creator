
import os
import textwrap
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

os.makedirs("output", exist_ok=True)
os.makedirs("temp", exist_ok=True)

W, H = 720, 1280

messages = [
    "Ang Mabuting Balita ng Panginoon",
    "Mateo 5:16",
    "Paliwanagin ninyo ang inyong ilaw sa harap ng mga tao, upang makita nila ang inyong mabubuting gawa at luwalhatiin ang inyong Ama na nasa langit.",
    "Ipinapaalala sa atin ng talatang ito na maging mabuti sa kapwa at ipakita ang pagmamahal ng Diyos sa pamamagitan ng ating mga gawa.",
    "Nawa ay gabayan tayo ng Panginoon sa bawat araw. Amen."
]

def make_slide(text, number):
    img = Image.new("RGB", (W, H), (18, 30, 52))
    draw = ImageDraw.Draw(img)

    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    font = ImageFont.truetype(font_path, 39)
    small = ImageFont.truetype(font_path, 25)

    draw.text((W//2, 130), "DAILY GOSPEL", font=small,
              fill=(235, 205, 140), anchor="mm")

    lines = textwrap.wrap(text, width=25)
    y = 480 - (len(lines) * 55 // 2)

    for line in lines:
        draw.text((W//2, y), line, font=font,
                  fill="white", anchor="mm")
        y += 65

    draw.text((W//2, 1120), "GOD BLESS YOU", font=small,
              fill=(235, 205, 140), anchor="mm")

    path = f"temp/slide_{number}.png"
    img.save(path)
    return path

clips = []
audio_files = []

for i, message in enumerate(messages):
    audio_path = f"temp/voice_{i}.mp3"

    speech = gTTS(text=message, lang="tl", slow=False)
    speech.save(audio_path)
    audio_files.append(audio_path)

    audio = AudioFileClip(audio_path)
    image_path = make_slide(message, i)

    clip = ImageClip(image_path).set_duration(audio.duration + 0.3)
    clip = clip.set_audio(audio)
    clips.append(clip)

final_video = concatenate_videoclips(clips, method="compose")

final_video.write_videofile(
    "output/gospel_video.mp4",
    fps=24,
    codec="libx264",
    audio_codec="aac"
)

final_video.close()

for clip in clips:
    clip.close()

print("Gospel video created successfully!")
