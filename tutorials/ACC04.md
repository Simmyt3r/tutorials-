# ACC04: Screen Readers, Magnification, Speech Input and Assistive-Technology Demonstrations

**Module ID:** ACC04  
**Stage / field:** ACC · Digital Accessibility and Assistive Technology  
**Prerequisites:** [ACC03](ACC03.md)  
**Outcome:** Demonstrate how a structured page can be explored through at least two assistive-technology interaction modes and document design implications.  
**Estimated time:** 60–120 minutes plus independent practice  
**Tools/access:** Built-in OS/browser accessibility features, NVDA or another approved screen reader where available; paper simulation only for concepts.  
**Safety/ethics:** Do not treat assistive technology as a novelty or disability simulation. Respect users who already rely on these tools as experts in their own workflows.  
**Status:** Complete written tutorial; live learner/user validation remains pending  
**Reviewed:** 19 October 2026

> A screen reader is not a magical device that repairs inaccessible markup after the developer has gone home.

## 1. Why this matters

Assistive technologies interact with the structure and semantics a product exposes. Designers and developers need practical awareness of how headings, labels, controls and zoom behavior affect real interaction.

## 2. Learning objectives

1. Explain several assistive-technology categories.
2. Navigate a structured page with a screen reader demonstration where available.
3. Use magnification/zoom without losing task access.
4. Explain speech-input needs.
5. Observe headings/links/form labels exposed to assistive tech.
6. Document limitations without pretending one demo represents every user.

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
| Screen reader | Software that presents interface/content through speech or Braille output. |
| Magnification | Enlargement of content/interface. |
| Speech input | Controlling/entering text using voice recognition. |
| Switch access | Input method using one or more switches/scanning. |
| Semantics | Meaning/role exposed by structure/markup. |
| Accessibility tree | Platform representation assistive technologies may use to understand UI elements. |

## 5. Core ideas

### 1. Assistive tech categories

Users may combine screen readers, magnification, speech, switches, alternative keyboards and other tools.

### 2. Structure matters

Headings, links, labels and roles help assistive technologies expose navigation.

### 3. Zoom/reflow

Enlargement should not make essential content unreachable or force avoidable two-dimensional scrolling where applicable.

### 4. Speech input

Controls need stable accessible names so people can target them by voice.

### 5. Native semantics first

Use native HTML/control semantics where possible before adding ARIA complexity.

### 6. One demo is not user research

Tool demonstrations reveal issues but cannot substitute for disabled-user testing.

## 6. Guided activity: explore a structured practice page with assistive tools

1. Open a tutor-provided accessible practice page.
2. List its heading structure first.
3. Use a screen reader or tutor demonstration to navigate by headings/links.
4. Compare meaningful versus vague link names.
5. Increase zoom/magnification and inspect whether content remains usable.
6. Use or discuss speech input targeting a labelled button.
7. Record what structure made each interaction easier.
8. Document one limitation of the demonstration.

### Expected evidence

The learner connects design/markup decisions to assistive-technology behavior and avoids claiming universal user experience from one tool.

## 7. Repeat with a different scenario

Compare an intentionally poorly structured version of the same content.

## 8. Independent task: assistive-technology observation report

Use at least two available interaction modes, or one live mode plus a tutor-provided recorded demonstration, to inspect a practice page and produce a structured report.

### Deliverables
- Tools/modes used.
- Heading/link observations.
- Zoom/magnification observations.
- Control-name/speech-input observations.
- Design implications.
- Limitations/user-testing note.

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

A strong report explains why structure, labels and semantics matter and clearly distinguishes demonstration evidence from real-user feedback.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Screen reader expected to fix missing labels | Repair semantics. |
| One tool represents all users | State limitation. |
| ARIA added instead of native element | Prefer native semantics where suitable. |
| Zoom considered only visual | Check usability/reflow. |
| Assistive tech used as entertainment | Treat as professional tool. |

## 12. Accessibility and inclusive participation

Learners who use assistive technology may demonstrate their normal workflow without becoming mandatory representatives of an entire disability group. Participation must be voluntary.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| AT concepts | 5 |
| Screen-reader/structure observation | 5 |
| Magnification/zoom | 5 |
| Speech/control naming | 5 |
| Design implications | 5 |
| Limitations | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner stereotypes assistive-technology users or treats a single demonstration as proof of universal accessibility.

## 14. Quick review
1. What is a screen reader?
2. Why do headings matter?
3. What is magnification?
4. Why do accessible names matter for speech input?
5. Why prefer native semantics?
6. Why is one demo not user research?

## 15. Current official references
- W3C WAI Essential Components of Web Accessibility: https://www.w3.org/WAI/fundamentals/components/
- W3C WAI-ARIA Overview: https://www.w3.org/WAI/standards-guidelines/aria/
- W3C WAI Navigation and Finding: https://www.w3.org/WAI/people-use-web/tools-techniques/navigation/

## 16. Next step

**Previous / related:** [ACC03: Keyboard Navigation, Focus and Accessible Forms](ACC03.md)  
**Next:** [ACC05: Manual and Automated Accessibility Checks](ACC05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided practice, independent evidence, recovery guidance, accessibility alternatives and a 30-point rubric. Live learner/user validation remains pending.