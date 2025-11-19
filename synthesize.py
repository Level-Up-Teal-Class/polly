import boto3

polly = boto3.client("polly")

    # Read text from the input file
with open(input_text_file, "r", encoding="utf-8") as file:
    text_to_convert = file.read()

    # Synthesize speech using Amazon Polly
response = polly.synthesize_speech(
    Text=text_to_convert,
    OutputFormat="mp3",
    VoiceId="Joanna"  # Choose a desired voice (e.g., Joanna, Matthew, Salli)
    )

    # Save the audio stream to an MP3 file
if "AudioStream" in response:
    with open(output_mp3_file, "wb") as file:
        file.write(response["AudioStream"].read())
        print(f"Successfully converted '{input_text_file}' to '{output_mp3_file}'")
else:
    print("Error: AudioStream not found in the Polly response.")