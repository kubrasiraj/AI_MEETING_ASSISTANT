from gtts import gTTS


text = """
Good morning everyone.

Today we are discussing the progress of our artificial intelligence project.
The main goal of this project is to build an AI meeting assistant that can convert audio recordings into text and generate useful summaries.

First, we reviewed the backend development progress.
The development team has completed the initial API structure and started working on the integration with language models.

The machine learning team is currently testing the speech recognition system using the Whisper model.
The system will convert meeting conversations into text and allow users to search and ask questions from the transcript.

We also discussed the upcoming tasks.
The frontend team will focus on improving the user interface, while the backend team will optimize the RAG pipeline and database performance.

The team agreed that the next milestone will be completed by Friday.
After that, we will perform testing and collect feedback from users.

Thank you everyone for your contribution.
The meeting is now concluded.
"""


audio = gTTS(
    text=text,
    lang="en"
)


audio.save("audio/meeting.mp3")


print("Meeting audio created successfully!")