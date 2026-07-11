# FFmpeg Installation Guide for Windows (OpenAI Whisper)

## Issue

Error:

```cmd
'ffmpeg' is not recognized as an internal or external command,
operable program or batch file.
```

## Root Cause

I created a separate environment variable named **ffmpeg**.

Example (Incorrect):

```
User Variables

ffmpeg = C:\ffmpeg\ffmpeg-8.1.2-essentials_build\bin
```

Windows does **not** search a variable named `ffmpeg` when executing commands.

FFmpeg must be added to the **Path** environment variable.

---

# Correct Installation Steps

## Step 1: Download FFmpeg

Download from:

https://www.gyan.dev/ffmpeg/builds/

Download:

```
ffmpeg-release-essentials.zip
```

---

## Step 2: Extract

Extract to:

```
C:\ffmpeg
```

Folder structure should be:

```
C:\ffmpeg
    └── ffmpeg-8.1.2-essentials_build
            └── bin
                    ffmpeg.exe
                    ffplay.exe
                    ffprobe.exe
```

Verify:

```
C:\ffmpeg\ffmpeg-8.1.2-essentials_build\bin\ffmpeg.exe
```

must exist.

---

## Step 3: Remove Incorrect Variable

Open

```
Environment Variables
```

Delete:

```
User Variable

ffmpeg
```

Do NOT create a variable named **ffmpeg**.

---

## Step 4: Add FFmpeg to PATH

Open

```
Environment Variables
```

Under

```
User Variables
```

Select

```
Path
```

Click

```
Edit
```

Click

```
New
```

Add

```
C:\ffmpeg\ffmpeg-8.1.2-essentials_build\bin
```

Click

```
OK
```

Save all windows.

---

## Step 5: Restart Terminal

Close

- Command Prompt
- PowerShell
- VS Code

Open a **new** terminal.

---

## Step 6: Verify Installation

Run:

```cmd
ffmpeg -version
```

Expected output:

```
ffmpeg version 8.x.x
...
```

---

## Step 7: Verify PATH

Run:

```cmd
where ffmpeg
```

Expected output:

```
C:\ffmpeg\ffmpeg-8.1.2-essentials_build\bin\ffmpeg.exe
```

---

## Step 8: Verify in Python

```python
import subprocess

subprocess.run(["ffmpeg", "-version"])
```

If version information is displayed, Whisper can use FFmpeg successfully.

---

# Common Mistakes

❌ Creating a new variable:

```
ffmpeg = C:\ffmpeg\...
```

✔ Correct:

```
Path

C:\ffmpeg\ffmpeg-8.1.2-essentials_build\bin
```

---

❌ Adding

```
C:\ffmpeg
```

✔ Correct

```
C:\ffmpeg\ffmpeg-8.1.2-essentials_build\bin
```

---

❌ Forgetting to restart Command Prompt

✔ Always close and reopen the terminal after updating PATH.

---

# Troubleshooting

Check if ffmpeg.exe exists:

```cmd
dir C:\ffmpeg\ffmpeg-8.1.2-essentials_build\bin
```

Check PATH:

```cmd
echo %PATH%
```

Locate executable:

```cmd
where ffmpeg
```

If `where ffmpeg` returns nothing:

- Ensure `ffmpeg.exe` exists.
- Ensure the `bin` folder is added to `Path`.
- Restart the terminal.
- Restart Windows if necessary.

---

# Whisper Usage

Install Whisper:

```cmd
pip install openai-whisper
```

Example:

```python
#pip install gTTS
from gtts import gTTS

text = """
Hello everyone.
Welcome to today's project status meeting.
Today we are discussing the deployment schedule.
"""

tts = gTTS(text=text, lang="en")

tts.save("meeting.mp3")

print("meeting.mp3 generated")


##### MP3 to .WAV file
#pip install pydub
from pydub import AudioSegment

audio = AudioSegment.from_mp3("meeting.mp3")

audio.export("meeting.wav", format="wav")

print("meeting.wav created")
```

Whisper internally invokes **FFmpeg** to decode MP3 files before transcription.
