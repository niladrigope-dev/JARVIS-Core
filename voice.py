from faster_whisper import WhisperModel
import sounddevice as sd
from scipy.io.wavfile import write
import tempfile
import os

model = WhisperModel(
    "tiny",
    device="cpu",
    compute_type="int8"
)

def listen(seconds=7):
    sample_rate = 16000

    print("Listening...")

    audio = sd.rec(
        int(seconds * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False
    ) as f:
        filename = f.name

    write(filename, sample_rate, audio)

    segments, _ = model.transcribe(
        filename,
        vad_filter=True
    )

    text = " ".join(
        segment.text.strip()
        for segment in segments
    )

    os.remove(filename)

    return text

if __name__ == "__main__":
    text = listen()
    print("You said:", text)