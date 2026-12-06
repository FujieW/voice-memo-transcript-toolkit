# Multi-Speaker Interviews & Grounded AI Meeting Notes

Raw transcripts of 60-to-180-minute interviews or meetings are difficult to scan without accurate speaker separation and hallucination-resistant summarization.

## 1. Why Speaker Diarization Matters

Standard single-stream speech-to-text merges interviewer questions and interviewee answers into a single wall of text. Multi-speaker diarization assigns consistent `Speaker A`, `Speaker B`, `Speaker C` turns with start/end timestamps so journalists, UX researchers, and recruiters can verify exact quotes in seconds.

- **Interview workflow**: **[Interview Transcription Online](https://transcribevoicememo.com/interview-transcription)** includes automatic Speaker A/B diarization with **0% speaker-label surcharge**, clickable timestamp playback, and formatted Microsoft Word `.docx` exports.
- **MP3 & podcast recordings**: **[MP3 to Text Converter](https://transcribevoicememo.com/mp3-to-text)** handles long-form Zoom exports, podcast tracks, and handheld voice recorders up to 250 MB / 3 hours.

## 2. Grounded AI Notes Prompt Design

In `prompts/meeting-notes-prompts.json`, every prompt enforces strict **transcript grounding**—the model may only extract facts, dates, metrics, and owners explicitly spoken in the recording, never inventing next steps or assumptions:

| Template Key | Output Structure | Primary Audience |
| :--- | :--- | :--- |
| `meeting_notes` | Executive TL;DR, Key Takeaways with `[MM:SS]`, Decisions Made, Action Items | Founders, PMs, Consultants |
| `clean_transcript` | Filler-free edited paragraphs preserving speaker labels & timestamps | Journalists, Writers, UX Researchers |
| `follow_up_email` | Concise subject line, call recap, and owner-tagged next steps | Sales, Agencies, Client Teams |
| `study_notes` | Structured topic headings, key definitions, and 5–8 Q&A review cards | Students, Academics, Researchers |

Try all four templates directly on any audio recording via **[Voice Memo to Notes AI](https://transcribevoicememo.com/voice-memo-to-notes)**.

## 3. Canonical Transcript JSON Schema

The Python CLI (`tools/transcript_to_srt.py`) normalizes Deepgram `results.utterances`, Whisper `segments`, and generic utterance arrays into a clean intermediate schema:

```json
{
  "utterances": [
    {
      "speaker": "Speaker A",
      "start": 0.42,
      "end": 11.85,
      "text": "Thanks everyone for hopping on. Let's lock in the iPhone Voice Memos upload workflow."
    }
  ]
}
```
