import Foundation
import Speech

let audioUrl = URL(fileURLWithPath: "/Users/ashu/.gemini/antigravity/brain/63655506-1285-4c72-a794-4a073af4d14c/scratch/voice_note.wav")
guard let recognizer = SFSpeechRecognizer(locale: Locale(identifier: "en-GB")) ?? SFSpeechRecognizer(locale: Locale(identifier: "en-US")) else {
    print("Recognizer not available")
    exit(1)
}

let request = SFSpeechURLRecognitionRequest(url: audioUrl)
let semaphore = DispatchSemaphore(value: 0)

recognizer.recognitionTask(with: request) { result, error in
    if let result = result {
        if result.isFinal {
            print("TRANSCRIPTION:\n" + result.bestTranscription.formattedString)
            semaphore.signal()
        }
    }
    if let error = error {
        print("Error: \(error.localizedDescription)")
        semaphore.signal()
    }
}

let timeout = semaphore.wait(timeout: .now() + 15)
if timeout == .timedOut {
    print("Timed out transcription")
}
