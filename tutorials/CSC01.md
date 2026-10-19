# CSC01: Information Representation — Bits, Encodings and Computational Models

**Module ID:** CSC01  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [F02](F02.md), [F03](F03.md) and SDE02 or equivalent beginner programming logic  
**Outcome:** Explain how numbers, text and simple images can be represented as bits and distinguish representation from meaning or computation.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper, calculator or a tiny Python/JavaScript/Thonny exercise; no advanced mathematics required.  
**Safety/ethics:** Use synthetic values only. No sensitive binary dumps or memory scraping.  
**Status:** Complete written tutorial; live learner/client/employer validation remains pending  
**Reviewed:** 19 October 2026

> Computers do not secretly understand the letter A. They are extremely organized about agreed representations.

## 1. Why this matters

Computer science starts with representation: finite symbols encode numbers, text, media and instructions. Understanding the difference between value, encoding and interpretation prevents many later misconceptions.

## 2. Learning objectives

1. Explain bit and byte.
2. Convert small unsigned integers between binary and decimal.
3. Explain character encoding conceptually.
4. Distinguish text characters from encoded bytes.
5. Explain simple pixel/color representation.
6. Describe a basic computational model as state plus operations.

## 3. Core model

~~~mermaid
flowchart LR
    Goal[Goal or requirement] --> Evidence[Evidence and constraints]
    Evidence --> Plan[Plan or agreement]
    Plan --> Action[Perform or communicate]
    Action --> Check[Check result]
    Check --> Improve[Improve, close or escalate]
~~~

**Text alternative:** Start with the goal or requirement, gather evidence and constraints, create a plan or agreement, act, check the result, then improve, close or escalate.

## 4. Key terms

| Term | Plain meaning |
| --- | --- |
| Bit | Binary digit: 0 or 1. |
| Byte | Common group of 8 bits. |
| Binary | Base-2 numeral system. |
| Encoding | Agreed mapping between information and stored/transmitted symbols. |
| Unicode | Standard assigning code points to characters across many writing systems. |
| Computational model | Simplified way to describe stored state and operations acting on it. |

## 5. Core ideas

### 1. Bits represent states

Bits can encode numbers, characters, colors, instructions or flags depending on the agreed interpretation.

### 2. Binary numbers

Place values are powers of two; 1010₂ represents decimal 10.

### 3. Bytes and limits

Fixed bit widths have finite ranges; signed/unsigned representation matters later.

### 4. Text encodings

Unicode defines characters/code points, while encodings such as UTF-8 map them to bytes.

### 5. Images

A raster image can be represented as a grid of pixels whose channels are numeric values.

### 6. Meaning is contextual

The same byte pattern can be interpreted differently by different formats/programs; representation alone is not semantics.

## 6. Guided activity: encode a tiny message and image

1. Convert decimal 5, 10 and 13 to binary using place values.
2. Convert binary 0110 and 1001 to decimal.
3. Use a supplied UTF-8 example table to compare an ASCII-range character and a non-ASCII character.
4. Explain why character count and byte count can differ.
5. Represent a 2×2 black/white image as four binary pixel values.
6. Describe a toy machine with three state variables and two allowed operations.

### Expected evidence

The learner can separate the abstract character/value from its binary/byte representation and explains that interpretation depends on a format/model.

## 7. Repeat with a different scenario

Use a four-color 2×2 image and two-bit pixel values.

## 8. Independent task: representation worksheet

Create a worked sheet showing number, text and tiny-image representations and one toy state machine.

### Deliverables
- Four decimal/binary conversions.
- Character/code-point/byte explanation.
- Tiny image encoding.
- State-machine description.
- Two interpretation caveats.
- Self-check answers.

## 9. Verification and recovery flow

~~~mermaid
flowchart TD
    Try[Attempt] --> Good{Clear accurate and within scope?}
    Good -->|Yes| Record[Record evidence and next step]
    Good -->|No| Diagnose[Identify the specific gap]
    Diagnose --> Change[Change one justified thing or seek support]
    Change --> Retry[Retry]
    Retry --> Good
~~~

**Text alternative:** Attempt the task and check whether it is clear, accurate and within scope. If not, identify the specific gap, make one justified change or seek support, then retry and record the result.

## 10. Model answer / checking guidance

A strong explanation avoids saying everything is literally text or that binary has inherent meaning without an encoding/format.

## 11. Common mistakes

| Mistake | Better response |
| --- | --- |
| Binary digits read as decimal digits | Use powers of two. |
| Byte = character always | UTF-8 can use varying bytes. |
| Unicode and UTF-8 treated as identical concepts | Code points versus encoding. |
| Pixel = whole image | Pixel is one sample/location. |
| Bits said to understand meaning | Programs interpret representation. |

## 12. Accessibility and low-resource alternatives

Use tactile cards, spoken place values or tables. Binary conversion speed is not the objective; reasoning is.

## 13. Assessment rubric (30 points)

| Skill | Max |
| --- | ---: |
| Bits/bytes | 5 |
| Binary conversion | 5 |
| Text encoding | 5 |
| Image representation | 5 |
| Computational model | 5 |
| Independent explanation | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30 with critical conditions passed.

### Critical conditions

Do not mark mastery if the learner consistently treats encoded representation as meaning itself or cannot explain that interpretation depends on context.

## 14. Quick review
1. What is a bit?
2. How many bits are commonly in a byte?
3. What does binary 1010 represent in decimal?
4. Unicode versus UTF-8?
5. What is a pixel?
6. Why can the same bits have different meanings?

## 15. Next step

**Previous / related:** CSC entry bridge: F02 + F03 + SDE02  
**Next:** [CSC02: Algorithms, Inputs, Outputs, Correctness and Test Cases](CSC02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live validation remains pending.