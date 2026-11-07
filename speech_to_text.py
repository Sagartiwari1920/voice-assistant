
import sounddevice as sd
import numpy as np
from faster_whisper import WhisperModel

# Load Whisper model
model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

SAMPLE_RATE = 16000
BLOCK_DURATION = 0.5
VOLUME_THRESHOLD = 0.015


def start_recording():

    audio_chunks = []
    silence_time = 0
    speech_detected = False

    print("\nPress Enter to stop recording.")
    print("Waiting for microphone...")

    def callback(indata, frames, time, status):

        nonlocal silence_time, speech_detected

        audio = indata.copy()
        audio_chunks.append(audio)

        # Calculate audio volume
        volume = np.sqrt(np.mean(audio ** 2))

        # Detect voice or silence
        if volume > VOLUME_THRESHOLD:

            speech_detected = True
            silence_time = 0

            print("\r🔴 RECORDING - Voice detected    ", end="")

        else:

            silence_time += BLOCK_DURATION

            if speech_detected:
                print(
                    f"\r🟡 RECORDING - Silence: {silence_time:.1f}s   ",
                    end=""
                )
            else:
                print("\r🟡 RECORDING - Waiting for voice   ", end="")

    # Start microphone
    with sd.InputStream(
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32",
        blocksize=int(BLOCK_DURATION * SAMPLE_RATE),
        callback=callback
    ):

        input()

    print("\n\n⏹ Recording stopped.")
    print("Processing audio with Whisper...")

    if not audio_chunks:
        return ""

    # Combine audio chunks
    complete_audio = np.concatenate(audio_chunks).flatten()

    # Transcribe audio
    segments, info = model.transcribe(
        complete_audio,
        language="en",
        beam_size=5,
        vad_filter=True
    )

    # Collect complete transcript
    transcript = " ".join(
        segment.text.strip()
        for segment in segments
        if segment.text.strip()
    )
    print(transcript)
    return transcript


# Main program


    # print("\n========== FINAL TRANSCRIPT ==========")
    # print(transcript)

    # Send transcript wherever required
    # send_to_llm(transcript)
