# CSC01: Information Representation — Bits, Encodings and Computational Models

**Module ID:** CSC01  
**Field / stage:** CSC · Computer Science and Algorithmic Foundations  
**Prerequisites:** [F02](F02.md), [F03](F03.md) and [SDE02](SDE02.md) or equivalent beginner programming logic  
**Outcome:** Explain how numbers, text and simple images can be represented as bits and distinguish representation from meaning or computation.  
**Estimated time:** 2–4 hours plus independent practice  
**Tools/access:** Paper, calculator or a tiny Python/JavaScript/Thonny exercise; no advanced mathematics required.  
**Safety/ethics:** Use synthetic values only. No sensitive binary dumps or memory scraping.  
**Status:** Complete written tutorial; live learner/client/employer validation remains pending  
**Reviewed:** 28 October 2026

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
flowchart TD
 V[Value or message] --> F[Declare format and encoding]
 F --> B[Encode as bits or bytes]
 B --> D[Decode using the same convention]
 D --> C[Check recovered value and context]
~~~

**Text alternative:** Declare the format/encoding, represent the value as bits/bytes, decode under the same convention and check the recovered value. Width, ordering, palette and character encoding are part of the convention; bits alone do not supply meaning.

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

### Supplied number, text, image and machine fixtures

For four-bit **unsigned** numbers, place values left-to-right are 8, 4, 2, 1. Thus 5=0101₂, 10=1010₂, 13=1101₂; 0110₂=6 and 1001₂=9. Leading zeroes preserve width without changing value. Four bits can represent 0–15; 16 requires a fifth bit (10000₂), so it does not fit this unsigned four-bit contract. Negative values need a separately defined signed representation.

| Text | Unicode code point(s) | UTF-8 bytes in hexadecimal | Python code-point count / byte count |
| --- | --- | --- | --- |
| A | U+0041 | 41 | 1 / 1 |
| é (precomposed) | U+00E9 | C3 A9 | 1 / 2 |
| e + combining acute | U+0065 U+0301 | 65 CC 81 | 2 / 3 |

The last two can look alike while differing in code-point sequence and bytes. Python string length counts code points, not universally user-perceived characters. A hexadecimal pair describes one byte here, not two stored text characters. Encoding is not encryption.

Image card: black=0, white=1; width=2, height=2; visit rows top-to-bottom, each row left-to-right. The image with first row black/white and second row white/black is `0110`. Without width, height, order and palette, the four bits do not specify a unique image. Four-color variation: black=00, red=01, green=10, white=11; first row black/red, second row green/white gives `00011011` (8 pixel-data bits). These totals exclude headers, padding and compression.

Toy machine: state `(position,total,halted)` begins `(0,0,False)`; fixed input is `[2,3]`. STEP, when not halted and position is within input, adds that value and increments position. HALT is permitted only when position equals input length and sets halted=True. Trace: `(0,0,False)` → STEP `(1,2,False)` → STEP `(2,5,False)` → HALT `(2,5,True)`. Further STEP is rejected. Inputs, valid operations and stopping rules define behavior; the bit representation alone does not.

Optional executable check: save as `representation.py`, run `python representation.py` without `-O` (which disables these instructional assertions).

```python
for value, bits in [(5,'0101'), (10,'1010'), (13,'1101')]:
    assert format(value, '04b') == bits
assert int('0110', 2) == 6 and int('1001', 2) == 9
for text, encoded in [('A','41'), ('\u00e9','c3a9'), ('e\u0301','65cc81')]:
    raw = text.encode('utf-8')
    assert raw.hex() == encoded and raw.decode('utf-8') == text
    print(repr(text), len(text), len(raw), raw.hex())
assert ''.join(['0','1','1','0']) == '0110'
assert ''.join(['00','01','10','11']) == '00011011'
print('representation checks passed')
```

Independent changed-input checks: 3=0011₂, 8=1000₂, 1111₂=15; swap image rows and recalculate rather than copying the original string. Explain two interpretations of `01000001`: unsigned decimal 65, or the ASCII-range UTF-8 encoding of A. Neither interpretation is inherent in the byte alone.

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

### Review answer key

A bit is a binary digit; a byte commonly contains eight bits. 1010₂=10. Unicode code points and UTF-8 byte encoding are different layers. A pixel is one image sample/location. The same bits have different meanings under different declared formats.

## 15. Next step

**Previous / related:** CSC entry bridge: F02 + F03 + SDE02  
**Next:** [CSC02: Algorithms, Inputs, Outputs, Correctness and Test Cases](CSC02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)

---

**Editorial status:** Complete written tutorial with two Mermaid diagrams, guided and independent practice, verification/recovery guidance, accessibility alternatives and a 30-point rubric. Live validation remains pending.


**Scoped verification (28 October 2026):** Executed UTF-8/binary/image checks; the three largest-value test methods, deliberate failure and both algorithms against all 3,905 lists of lengths 1–5 with integer values −2 through 2; queue/stack/map checks; and operation-count/timing code on CPython 3.12.14. Checked Python syntax and Markdown fences. Bounded enumeration is not proof for every input, and local timing is not a universal performance claim. Independent learner use and alternate runtimes/platforms remain unvalidated.
