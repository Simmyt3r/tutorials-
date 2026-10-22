# EDU-T04: OBS Studio: Record a Safe, Readable Tutorial with Transcript

**Module ID:** EDU-T04  
**Track:** EDU · Practical software labs · L4  
**Prerequisites:** EDU02, EDU04, I08  
**Learning outcome:** Make one checkable learner-facing educational artefact using the stated tool.  
**Expected time:** 2–4 hours (internet or installation time extra).  
**Software / cost / access:** OBS Studio on supported desktop platform, with local recording storage. Free to use, computer and installation required. No streaming account required.  
**Status:** Authored Markdown; hands-on account, software-version, accessibility and beginner checks not independently executed.  
**Safety:** Fictional educational scenarios and synthetic names only; no real students or private submissions.

## 1. Starting point and goal

The purpose of this tool lab is to convert an observable learning objective into a small teaching artefact, learner task, feedback and a checkable result. Do not confuse an edited draft with real learner performance.

## 2. Workflow diagram

~~~mermaid
flowchart TD
 A[Script harmless demo] --> B[Set scene and capture source]
 B --> C[Test audio and picture]
 C --> D{Test usable}
 D -->|No| B
 D -->|Yes| E[Record 2 minute demo]
 E --> F[Playback and transcript]
~~~

**Text alternative:** Follow the arrow sequence to create the learning material, check the response and record only evidence actually observed. Where the diagram includes a decision, repeat a failed step after correction.

## 3. First-time guided practical

1. Download OBS Studio from https://obsproject.com if you are permitted to install it. Use official installers only. Do not add unnecessary plugins.
2. Create a harmless sample note titled **Community Notice** and a folder named **Practice**. Close email/chat apps and any windows with passwords, sensitive documents or notifications before capture.
3. Write a short narration script: goal → open editor → type notice → save into Practice → close → reopen → check content. Two minutes is sufficient for this training exercise.
4. Start OBS. If needed, choose **Tools → Auto-Configuration Wizard** and prioritize recording rather than streaming.
5. Create scene **Note Demo**. In **Sources**, press **+** and select Window Capture when supported to capture only the editor. On macOS use the current macOS screen/window capture source. Avoid Display Capture if private windows could appear.
6. Verify the live preview is readable. Resize/crop the source so menu names and text can be distinguished at final playback dimensions.
7. Speak into your microphone and inspect the **Audio Mixer**. In **Settings → Audio**, choose the correct device if needed. Mute unneeded desktop audio.
8. Use **Settings → Output** to select a recording folder, quality and format. OBS documentation recommends MKV for interrupted-recording resilience; use **File → Remux Recordings** if you need MP4 and the feature is available. Options vary by version and OS.
9. Click **Start Recording** for a 20-second test. Stop and play it locally. Can you read the interface and hear each instruction? If not, fix source size, microphone or levels and retest.
10. Record the full demonstration. Stop, locate and **play back the resulting file**. Verify opening/closing, text accuracy, voice quality, total duration if measured and absence of personal information.
11. Create a written transcript of spoken steps, describe important non-verbal screen actions, and provide matching numbered text instructions. For distribution, add synchronized accurate captions; a transcript alone is not the same thing.
12. Save a test checklist. Never claim a video exists unless playback was checked.

## 4. Guided repeat

Make a second 30-second take demonstrating how to correct a note mistakenly saved in Desktop rather than Practice. Pause long enough for learners to see the correction.

## 5. Independent practice

Create a 90–150 second screen recording of inserting a document heading and two bullets, saving and reopening. Provide transcript, privacy checklist, actual playback note and one correction after reviewing the first test.

**Submission:** Saved permitted artefacts, the correct answer, short report of controls used, validation status and one accessibility/low-connectivity alternative. If a tool was inaccessible, submit a clearly marked paper simulation rather than claiming completion.

## 6. Model answer and verification

A valid submission is a locally played recording with clear audio, readable visual steps, no exposed private data and a complete transcript. Merely showing an OBS scene configuration is not proof a video was recorded.

## 7. Troubleshooting

Black window → verify window selection, permissions and source type. No audio → correct microphone/mute setting. Tiny menu → zoom UI or capture crop. Need MP4 → remux as supported. Transcript missing → add before distributing.

## 8. Knowledge questions with answers

1. Scene? A composition of capture sources. 2. Why test clip? Validate audio and visibility. 3. Transcript equals timed captions? No. 4. Remux means? Repackage container. 5. Why avoid recording personal screen content? Privacy.

## 9. Assessment rubric

| Criterion | Points |
| --- | ---: |
| Concept and tool configuration | 5 |
| Guided task executed (or honestly labelled simulation) | 5 |
| Independent different-task attempt | 5 |
| Answer and real evidence verification | 5 |
| Troubleshooting and recovery | 5 |
| Privacy, accessibility and communication | 5 |
| **Total** | **30** |

**Suggested passing:** 24/30, subject to privacy, permission and evidence integrity. Paper simulation checks **planning**, not actual tool-operation mastery.

## 10. Offline and accessibility path

On paper or in a Markdown file, outline menu choices, write a sample teaching prompt, provide the correct answer and explain the feedback. Provide text alternatives for diagrams and images; do not rely on colour, sound or high-speed internet alone. Return to the actual tool for hands-on assessment when authorized access becomes available.

## 11. Helpful references and next module

**Prior lessons:** [EDU03 assessment](EDU03.md), [EDU04 accessible delivery](EDU04.md)  
**Next in the EDU pathway:** [EDU-C](EDU-C.md), the micro-course capstone. Named-software and novice validation remain pending.  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official guidance:** [OBS quick start](https://obsproject.com/kb/quick-start-guide), [Recording guide](https://obsproject.com/kb/standard-recording-output-guide), [Formats guide](https://obsproject.com/kb/audio-video-formats-guide)

**Author verification:** Menu guidance was checked against official resources where available in October 2026, but no tool installation, account access or novice usage was executed during writing.
