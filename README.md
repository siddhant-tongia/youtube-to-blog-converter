# README

## 1. Project Title & What It Does

### **YouTube-to-Blog Converter**

A lightweight Python tool that automatically transforms any YouTube video transcript into a well-structured, professional blog post — all in Markdown format. Simply provide a YouTube video URL, and the tool fetches the transcript, sends it to an AI language model for processing, and saves the generated blog as a `Blog.md` file in your project directory.

---

## 2. Problem It Solves

- **Time-consuming manual writing**: Converting a lengthy YouTube video into a readable blog post is tedious and time-intensive when done manually.
- **Content repurposing**: Creators and marketers often need to reuse video content across platforms (blogs, newsletters, documentation) but lack the tools to do so quickly.
- **Information overload**: Long transcripts are hard to parse and restructure into an organized, engaging written format with proper headings, bullet points, and transitions.

This tool bridges that gap by **automating the transcript-to-blog pipeline** using AI.

---

## 3. How It Solves It

The workflow follows a clean three-step pipeline:

- **Step 1 — Extract**: The script parses the provided YouTube URL to extract the unique `video_id`.
- **Step 2 — Fetch**: Using the `YouTubeTranscriptApi`, it retrieves the auto-generated or manually added transcript of the video. All transcript segments are concatenated into a single text block.
- **Step 3 — Generate & Save**: The full transcript is passed as a prompt to the **DeepSeek V4 Flash** language model (via the OpenRouter API). The model restructures the content into a Markdown blog post including:
  - A catchy title
  - An introduction paragraph
  - Key sections with headings and bullet points
  - Transition sentences between sections
  - A dedicated "Key Learnings" section
  - A conclusion
  
  The final output is saved as `Blog.md`.

---

## 4. Requirements / Installation

### Prerequisites

- **Python 3.7+**
- An **OpenRouter API key** (free tier available for the `deepseek/deepseek-v4-flash:free` model)

### Required Python Packages

| Package | Purpose |
|---|---|
| `youtube-transcript-api` | Fetch transcripts from YouTube videos |
| `openai` | Communicate with OpenRouter's API (OpenAI-compatible interface) |
| `python-dotenv` | Load the API key from a `.env` file |

### Installation Steps

1. **Clone or download** the project files to your local machine.

2. **Create a virtual environment** *(recommended)*:
   ```bash
   python -m venv venv
   source venv/bin/activate       # macOS/Linux
   venv\Scripts\activate          # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install youtube-transcript-api openai python-dotenv
   ```

4. **Create a `.env` file** in the project root directory and add your API key:
   ```env
   API_KEY=your_openrouter_api_key_here
   ```

---

## 5. How to Run It on Your Computer

1. Open a terminal in the project directory.

2. Run the script:
   ```bash
   python yt_to_blog.py
   ```

3. When prompted, **paste a YouTube video URL** and press Enter:
   ```
   Enter YouTube URL: https://www.youtube.com/watch?v=abcdefgh123
   ```

4. The script will:
   - Fetch the video transcript
   - Send it to the AI model for blog generation
   - Save the output as **`Blog.md`** in the same directory

5. Open `Blog.md` to view your generated blog post.

---

## 6. Key Learnings

- **YouTube Transcript API**: Learned how to programmatically extract video transcripts using the `YouTubeTranscriptApi` library without requiring authentication or OAuth.
- **OpenAI-compatible APIs**: Explored how to use the OpenAI Python client with non-OpenAI providers (like OpenRouter) by simply changing the `base_url` — enabling access to multiple AI models through a single interface.
- **Prompt Engineering**: Crafted a detailed, structured prompt that instructs the AI to produce clean Markdown output with specific formatting rules (headings, bullet points, transitions, no promotional language).
- **Environment Variables**: Used `python-dotenv` to securely handle API keys, keeping sensitive data out of the source code.
- **Error Handling**: Implemented try/except blocks to gracefully handle failures in transcript fetching and blog generation, providing meaningful error messages to the user.

---

## 7. Future Improvements

- **Support for multiple languages**: Detect and handle non-English transcripts with language-aware prompts.
- **Customizable blog format**: Allow users to choose blog styles (e.g., tutorial, opinion, summary) via command-line arguments.
- **Multiple AI model options**: Add a configuration option to switch between different AI models on OpenRouter or other providers.
- **Thumbnail & metadata**: Automatically fetch the video title, description, and thumbnail to enrich the blog post with images and metadata.
- **Word count and SEO suggestions**: Integrate SEO-friendly features like keyword density hints, meta description generation, and target word count.
- **GUI or Web Interface**: Replace the CLI input with a simple GUI (e.g., Tkinter) or web interface (e.g., Flask/Streamlit) for non-technical users.
- **Batch processing**: Support multiple YouTube URLs at once to generate several blog posts in sequence.
- **YouTube Comments section**: Optionally include a curated "Community Highlights" section based on top comments.
- **Publishing integration**: Add direct publishing to platforms like WordPress, Medium, or Hashnode via their APIs.
- **Better transcript handling**: Support for transcripts in multiple languages and auto-translation before blog generation.

---

## 8. Project Flow

Below is the visual flow of the application showing how it processes a YouTube URL down to the final Markdown blog post:

![Project Flowchart](project_flowchart.png)