# MED04: Captions, Transcripts, Accessible Exports and Media Optimization

**Module ID:** MED04  
**Track:** MED Video, Audio and Digital Media · Level 4  
**Prerequisites:** [MED03](MED03.md), [UX04](UX04.md)  
**Outcome:** Plan or produce safe, understandable teaching media and verify the output.  
**Estimated time:** 3–5 hours  
**Access:** Phone/desktop when available, printable scripts and storyboards otherwise.  
**Status:** Authored teaching lesson; software/media execution and first-time learner review pending.  
**Rights:** Only original/permissioned content and properly approved recording of people.

## 1. Why it matters and key terms

**Caption:** synchronized text of speech/relevant sounds. **Transcript:** complete written text alternative. **SRT:** SubRip caption timing format. **Bitrate:** amount of encoded data per second. **Compression:** size reduction, possibly with quality loss. **Open captions:** burned into picture. **Closed captions:** separate togglable track.

Learning media must make an actual task easier and give a usable text alternative. Technical polish never excuses missing consent, unreadable captions or untested files.

## 2. Process diagram

~~~mermaid
flowchart LR
 A[Final narrated edit]-->B[Write verified transcript]
 B-->C[Create timed captions]
 C-->D[Check sync and readability]
 D-->E[Export compressed video]
 E-->F[Test sound off and low-data route]
~~~

**Text description:** Start with a clear learner goal and authorized material, produce the script/recording/edit, inspect the finished media, correct defects and offer accessible alternatives.

## 3. First-time guided lesson

1. Start with an 80-second fictional learning video and a fully written narration. Create transcript in Markdown containing spoken words and relevant nonverbal descriptions. Ensure it matches actual audio if you recorded it.
2. Write caption segments short enough to read, synced to speech and reflecting meaningful sound cues where needed. Never label an automatically transcribed file accurate without a human review against recording.
3. Demonstrate valid SRT timing as text (this example is a planned snippet rather than actual synchronization):

~~~text
1
00:00:00,000 --> 00:00:03,000
Today we will save a practice note.

2
00:00:03,000 --> 00:00:06,000
Open the editor and choose Save As.
~~~

4. Explain that milliseconds use comma in SRT and each segment has sequential number, start/end time, and text. Cues must not unintentionally overlap or remain visible after speech.
5. If editor supports importing SRT, attach it as a caption track or sidecar, preview with captions on. Do not assume every platform preserves a separate track during export.
6. Inspect captions with audio **off**: do they convey task and meaningful relevant sounds? Then inspect with audio on: are they accurately timed and spelled?
7. Produce an accessible transcript alongside the video, with numbered file-saving steps. This is essential for learners who cannot load video or need to search text.
8. Set an appropriate target resolution and encoding bitrate/quality for a small phone view. Compare two actually rendered copies at a meaningful size, recording file size and legibility rather than guessing savings.
9. Check screenshots/text overlays at 320px-equivalent preview and avoid placing captions over crucial buttons. Do not use rapid flashing or colour-only instructions.
10. Keep original high-quality master, compressed distribution file, captions and transcript with version labels and permitted rights. Publish only after privacy/ownership review.

## 4. Guided change

An SRT starts at 00:00:03,000 and ends 00:00:01,000. Identify the invalid negative interval and correct it to an appropriate later end time.

## 5. Independent production task

For a hypothetical 45-second teaching clip, produce a five-cue SRT plan, a matching readable transcript, a caption QA sheet and a low-bandwidth distribution checklist. If video was actually edited, verify every cue against audio.

**Deliver:** Script, storyboard or actual source media/edit if used, selected export and transcript/caption materials, rights/consent checklist, and tests marked PASS, FAIL or NOT RUN.

## 6. Model answer and output test

Correct SRT has ascending valid timestamps, matching transcript, enough reading time, meaningful sound cues and no unsafe private contents. A sample SRT without audio is not caption synchronization evidence.

## 7. Troubleshooting

Captions drift -> compare with final-cut audio; captions offscreen -> reposition safe area; file too large -> adjust encoding/resolution and test readability; private data in transcript -> redact before publication; platform ignores track -> supply external captions and accessible transcript.

## 8. Questions and answers

Caption vs transcript? Timed vs full text. SRT timestamp comma? Yes. Does auto transcription ensure accuracy? No. What does bitrate influence? Size/quality. Is audio-only instruction accessible to everyone? No.

## 9. Assessment (30 points)

| Criterion | Points |
| --- | ---: |
| Correct tool and concepts | 5 |
| Guided task or honest simulation | 5 |
| Independent variation | 5 |
| Measurable answer and file checking | 5 |
| Error recovery | 5 |
| Media rights, accessibility and truth | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30; practical media mastery requires actual recorded/exported and reviewed files. Paper-only work demonstrates planning.

## 10. Offline and accessibility route

Prepare printable step-by-step text, storyboard descriptions, scripts and captions without relying solely on audio or image. When recording is inaccessible, clearly label the result PRE-PRODUCTION PLAN, not a completed video.

## 11. Next and references

**Next:** MED05 (planned; not yet authored, see [Tutorial Graph](../tutorial%20graph.md))  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Guidance:** https://www.w3.org/WAI/media/av/captions/

**Author QA:** No filming, person-recording, media exports, caption alignment or independent classroom testing were performed as part of writing this file.
