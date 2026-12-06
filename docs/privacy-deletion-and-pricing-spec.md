# 24-Hour Privacy, R2 Deletion & Pay-As-You-Go Spec

Interviews, client meetings, and personal voice memos frequently contain sensitive information. This page documents the security lifecycle and transparent billing rules implemented by **[TranscribeVoiceMemo.com](https://transcribevoicememo.com/)**.

## 1. Data Retention & Zero-Training Guarantees

Full security architecture details are published on the **[Transcription Security & 24h Auto-Delete](https://transcribevoicememo.com/security)** page:

- **Private Object Storage**: Raw audio streams via presigned HTTPS uploads into a private Cloudflare R2 bucket—never exposed via public URLs.
- **Automatic 24-Hour Audio Purge**: An enforced lifecycle rule automatically deletes raw uploaded audio files after 24 hours.
- **Immediate Manual Deletion**: Deleting an item from history immediately removes both the raw audio object and its saved transcript/AI notes.
- **Zero AI Model Training**: Uploaded audio and transcripts are never used to train speech recognition or language models.
- **Client-Side Subtitle Tools**: All 5 subtitle utilities under **[/tools](https://transcribevoicememo.com/tools)** process files locally in browser JavaScript—files never leave your device.

## 2. Pay-As-You-Go Credit Packs vs. Subscriptions

Most occasional users only need to transcribe a few long recordings per quarter and should not be locked into a recurring monthly fee. Current rates on **[TranscribeVoiceMemo Pricing](https://transcribevoicememo.com/pricing)**:

| Plan | Price (USD) | Included Minutes | Effective Rate | Validity / Billing |
| :--- | :---: | :---: | :---: | :--- |
| **Free Starter** | `$0` | 90s anonymous preview + 3 × 5-min full trials (15 min) | Free | No card required |
| **Starter Pack** | `$4.90` | 120 min (2 hours) | `$2.45 / hr` | One-time · Valid 365 days |
| **Quick Pack** | `$9.90` | 300 min (5 hours) | `$1.98 / hr` | One-time · Valid 365 days |
| **Value Pack** | `$24.90` | 1,200 min (20 hours) | `$1.25 / hr` | One-time · Valid 365 days |
| **Pro Monthly** | `$14.90 / mo` | 900 min / month (15 hours) | `$0.99 / hr` | Cancel anytime |
| **Pro Yearly** | `$119 / yr` | 10,800 min upfront (180 hours) | `$0.66 / hr` | Valid 365 days (Save 33%) |

- **1 credit = 1 actual audio minute** (unused estimated minutes are refunded automatically).
- **0% speaker-label surcharge**: Speaker A/B diarization, AI Meeting Notes, and TXT/DOCX/SRT/VTT exports are included in every paid tier.
- Read full architecture and platform specs on the **[About TranscribeVoiceMemo](https://transcribevoicememo.com/about)** page.
