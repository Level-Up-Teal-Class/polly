import boto3

polly = boto3.client("polly")

# Read text from the input file
with open('speech.txt', "r", encoding="utf-8") as file:
    text_to_convert = file.read()

# Synthesize speech using Amazon Polly
response = polly.synthesize_speech(
    Text = text_to_convert,
    OutputFormat="mp3",
    VoiceId="Joanna"  # Choose a desired voice (e.g., Joanna, Matthew, Salli)
)

# Save the audio stream to an MP3 file
if "AudioStream" in response:
    with open('audio.mp3', "wb") as file:
        file.write(response["AudioStream"].read())
        print('File was successfully converted!')
else:
    print("Error: AudioStream not found in the Polly response.")
