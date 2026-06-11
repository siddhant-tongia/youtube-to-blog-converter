import os
from dotenv import load_dotenv
from openai import OpenAI
from youtube_transcript_api import YouTubeTranscriptApi

load_dotenv()

url = input("Enter YouTube URL: ")


def extract_video_id(url):
    id = url.split("?v=")[1].split("&")[0]
    return id


video_id = extract_video_id(url)


def fetch_transcript(video_id):
    try:
        ytt_api = YouTubeTranscriptApi()
        transcript_data = ytt_api.fetch(video_id)
        full_text = ""
        for item in transcript_data:
            full_text += item.text + " "
        return full_text
    except Exception as e:
        print(f"Error fetching transcript: {e}")
        return None


transcript = fetch_transcript(video_id)

if transcript is None:
    print("Could not fetch transcript.")
    exit()


def get_prompt(transcript):
    return f""" 
    You are a professional blog writer.
    Convert the following YouTube transcript into a well-structured blog post with:

    - A catchy title
    - A proper introduction paragraph (3-4 lines) explaining what the reader will learn
    - Key sections with headings, each followed by 2-3 bullet points explaining that section
    - Do not follow the video's countdown or list format — group related topics naturally
    - Add one transition sentence between each section
    - Key learnings (ONLY include insights NOT already mentioned in sections)
    - Conclusion

    Format everything in Markdown.
    Use bullet points where possible — avoid big paragraphs.
    Keep the language simple and engaging.
    Do not include any calls to action, comment requests, or promotional language from the video.
    Here is the Transcript = {transcript}
    """


print("Generating Blog, please wait...")

prompt = get_prompt(transcript)


def get_blog(prompt):
    try:
        client = OpenAI(
            api_key=os.getenv("API_KEY"),
            base_url="https://openrouter.ai/api/v1",
        )
        response = client.chat.completions.create(
            model="nex-agi/nex-n2-pro:free",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error generating Blog: {e}")
        return None


blog = get_blog(prompt)
if blog is None:
    print("Blog generation failed. Try again.")
    exit()


def save_blog(blog):
    with open("Blog.md", "w", encoding="utf-8") as file:
        file.write(blog)
        print("Blog saved as Blog.md")


save_blog(blog)
