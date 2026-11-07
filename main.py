from speech_to_text import start_recording
from ai_service import aiAnswering
from text_to_speech import speaking
import msvcrt
input("Press Enter to start recording...")


while True : 
    transcript = start_recording()

    # print(transcript)

    ai_response=aiAnswering(transcript=transcript)

    speaking(ai_response)

    print(ai_response)

    print(' ')
    print("Press Enter to continue or 'q' to quit: ", end="", flush=True)
    cont = ""
    while cont not in ("\r", "\n", "q", "Q"):
        cont = msvcrt.getwch()
    print()
    if cont.lower() == "q":
        break



