# ACC02: Readability, Captions, Alt Text, Contrast and Content Structure

**Module ID:** ACC02  
**Stage / field:** ACC · Digital Accessibility and Assistive Technology  
**Prerequisites:** [ACC01](ACC01.md) and [F08](F08.md)  
**Outcome:** Repair a small piece of content so headings, text, images, captions, contrast and reading order communicate meaning accessibly.  
**Estimated time:** 60–120 minutes plus independent practice  
**Tools/access:** Document/slides/web sample plus optional contrast checker; free/offline alternatives accepted.  
**Safety/ethics:** Use original/tutor-provided media. Accessibility fixes must preserve meaning rather than hide important content from some users.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> Alt text is not an opportunity to write 'image of image.jpg'.

## 1. Why this matters

Content accessibility starts with clear structure and alternatives so information is available when a person cannot see, hear or visually parse the original presentation in the expected way.

## 2. Learning objectives

1. Use meaningful headings.
2. Write useful alt text.
3. Distinguish decorative images.
4. Provide captions/transcripts for meaningful audio/video.
5. Use sufficient contrast.
6. Avoid color-only meaning.

## 3. Core model

~~~mermaid
flowchart LR
    A[Need or situation] --> B[Understand people and constraints]
    B --> C[Choose an approach]
    C --> D[Build, communicate or support]
    D --> E[Test with evidence]
    E --> F[Improve]
~~~

**Text alternative:** Start from a need or situation, understand the people and constraints, choose an approach, build or communicate, test it with evidence, then improve it.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Alt text | Text alternative conveying an image's purpose/meaning. |
| Caption | Synchronized text for spoken words and relevant sounds. |
| Transcript | Text version of audio/video content. |
| Contrast | Difference in luminance/color helping distinguish foreground/background. |
| Heading structure | Semantic organization of sections. |
| Decorative image | Image adding no information needed for understanding. |

## 5. Core ideas

### 1. Structure

Headings and lists should represent meaning, not just visual size.

### 2. Alt text depends on purpose

The same image may need different text in different contexts.

### 3. Decorative images

Pure decoration can often be ignored by assistive technology.

### 4. Captions

Meaningful video needs accurate captions; auto-captions require review.

### 5. Contrast

WCAG 2.2 Level AA commonly uses at least 4.5:1 for normal text and 3:1 for large text, with defined exceptions.

### 6. Color

Use labels, patterns, icons or text as well as color for important meaning.

## 6. Guided activity: repair an inaccessible event flyer

1. Identify the heading structure.
2. Rewrite one vague heading.
3. Add purpose-based alt text for one meaningful image.
4. Mark one decorative image appropriately in the chosen medium.
5. Add/correct a short caption transcript.
6. Check text/background contrast.
7. Replace a red-versus-green-only status with labels.
8. Verify reading order.

### Expected evidence

The repaired content communicates the same essential meaning through structure, text alternatives and non-color-only cues.

## 7. Repeat with a different scenario

Repair one slide or short article with different images.

## 8. Independent task: accessible content transformation

Take a tutor-provided inaccessible one-page document or web mock-up and produce an improved version plus before/after notes.

### Deliverables
- Heading outline.
- Alt text decisions.
- Caption/transcript.
- Contrast check.
- Color-independent cue.
- Before/after evidence.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Try[Attempt] --> Check{Goal met safely and inclusively?}
    Check -->|Yes| Record[Record evidence and decision]
    Check -->|No| Diagnose[Name barrier, error or unmet need]
    Diagnose --> Change[Choose one justified change]
    Change --> Retry[Retry with evidence]
    Retry --> Check
~~~

**Text alternative:** Attempt the task, check whether the goal is met safely and inclusively, identify any barrier or error, make a justified change and retry.

## 10. Model answer / checking guidance

A strong result provides equivalent meaning rather than verbose descriptions of every pixel and verifies automated captions instead of trusting them blindly.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Alt text describes filename | Describe purpose/meaning. |
| Every image gets long alt text | Decorative images differ. |
| Auto-captions accepted blindly | Review accuracy. |
| Color alone carries status | Add labels. |
| Heading made bold instead of semantic structure | Use actual structure where supported. |

## 12. Accessibility and inclusive participation

Use accessible source files and allow screen-reader or magnifier workflows. The lesson should model the practices it teaches.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Structure | 5 |
| Alt text | 5 |
| Captions/transcripts | 5 |
| Contrast | 5 |
| Color-independent meaning | 5 |
| Before/after verification | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if essential information remains available only visually or audibly with no equivalent route.

## 14. Quick review
1. What is alt text for?
2. Does every image need descriptive alt text?
3. Why review captions?
4. What is contrast?
5. Why avoid color-only meaning?
6. Why use heading structure?

## 15. Current official references
- W3C WCAG 2.2 Recommendation: https://www.w3.org/TR/WCAG22/
- W3C WAI Images Tutorial: https://www.w3.org/WAI/tutorials/images/
- W3C WAI Captions/Subtitles guidance: https://www.w3.org/WAI/media/av/captions/

## 16. Next step

**Previous / related:** [ACC01: Diverse Access Needs and Disability-Inclusive Design](ACC01.md)  
**Next:** [ACC03: Keyboard Navigation, Focus and Accessible Forms](ACC03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided practice, independent evidence, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/user validation remains pending.