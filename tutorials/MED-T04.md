# MED-T04: OBS Studio: Make a Safe Local Screencast

**Module ID:** MED-T04  
**Track:** MED Video and Audio · L4  
**Prerequisites:** [MED02](MED02.md), [MED03](MED03.md)  
**Outcome:** Create or design a safe, accessible teaching-media artifact and verify the result.  
**Time:** 3–5 hours  
**Status:** Written lesson authored; live tools, novice piloting and real media validation pending.  
**Safety:** Use original, rights-cleared content and no real student personal files.

## 1. Practical result

Make a clear short learning item with a text alternative. For paper-only learners, submit a storyboard rather than falsely claiming an actual filmed/exported video.

## 2. Workflow diagram

~~~mermaid
flowchart LR
 A[Clean desktop]-->B[Create scene]
 B-->C[Set window/audio sources]
 C-->D[Test recording]
 D-->E[Record tutorial]
 E-->F[Reopen and check]
~~~

**Text equivalent:** Plan and prepare safe practice material, record or edit, inspect actual file if created, correct faults and provide accessible options.

## 3. Step-by-step beginner walkthrough

1. Install OBS from official source if compatible. This lesson records locally; it does not require livestreaming.
2. Close or hide private browser tabs, password manager, chat, finance documents and desktop notifications. Create a fictional practice file.
3. Add Scene: Practice Editor. Add authorized Window Capture source of practice editor, or Display Capture with the entire desktop privacy-cleared.
4. Select microphone input if narration needed, inspect audio meters and prevent duplicate desktop/mic echo.
5. Choose modest output resolution/frame rate appropriate to actual hardware, for example target 1280×720 at 30fps if supported.
6. Press Start Recording for 10 seconds. Stop, locate file from configured output directory, open in another player. If black video appears, correct capture source.
7. Record 30–45 seconds creating practice-note.txt and saving to a non-sensitive folder, no identifiable real student files.
8. Stop and review the entire file for readable cursor/text, intelligible audio, no unwanted browser popups or secret content, and duration.
9. Document output container. Follow official remux workflow if conversion from MKV to MP4 is needed; not all formats offer same crash recovery behavior.
10. Keep transcript and still text-based steps. Record setup vs actual completed recording separately.

## 4. Supported repeat

Echo appears because microphone and desktop monitor sources overlap. Remove duplicate capture and retest.

## 5. Independent practice

Create a 45s mock spreadsheet screencast with local source, audio test, privacy sweep and playback checklist; if not recorded, label plan only.

**Deliver:** Actual source/media and transcript/captions when made, or paper plan clearly labelled SIMULATED, with PASS/FAIL/NOT RUN test table.

## 6. Model solution

A configured OBS scene without file playback is not demonstrated recording. Real output must show expected practice window and intelligible sound.

## 7. Troubleshooting

Black window -> source/config; lag -> lower settings; duplicated audio -> remove source; output missing -> inspect folder; personal data -> discard/secure and retake.

## 8. Questions and worked answers

OBS only streams? No. Scene means? Sources group. Does Window Capture guarantee safety? No. Why record trial? Check. What evidence? Output file and playback.

## 9. Assessment rubric

| Category | Points |
| --- | ---: |
| Setup and concept | 5 |
| Guided or marked simulation | 5 |
| Independent changed-data task | 5 |
| Correct answer and inspected output | 5 |
| Error correction | 5 |
| Privacy/rights and accessibility | 5 |
| **Total** | **30** |

Suggested mastery 24/30, subject to actual device/video output evidence where practical mastery is claimed.

## 10. Low-bandwidth accessibility

Provide a printed storyboard, step-by-step text transcript and descriptions of all visual steps. A learner with no supported device can practise concepts without paying for optional tools, but this does not prove software proficiency.

## 11. Next and reading

**Next:** [MED-T05](MED-T05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official documentation:** https://obsproject.com/kb/quick-start-guide

**Verification record:** This authored material has not itself been executed or tested by a novice classroom.
