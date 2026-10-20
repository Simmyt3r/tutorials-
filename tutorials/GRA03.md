# GRA03: Pixels, Raster, Vector, Resolution and File Formats

**Module ID:** GRA03  
**Track:** GRA Graphic Design · L4  
**Prerequisites:** [GRA02](GRA02.md), [F04](F04.md)  
**Outcome:** Develop an inspectable, original, accessible design using clear rules.  
**Time:** 3–5 hours  
**Access:** Paper and free/editor tools; subscriptions optional.  
**Status:** Authored Markdown; real software, print proof and learner tests pending.

## 1. Why and where

Raster uses a grid of pixels. Vector stores mathematical shapes and paths. PPI is pixels per inch at an intended print size. Alpha is transparency. Lossy compression discards detail. Editable source is an original working file.

This module uses invented educational organizations rather than real identities or copyrighted brand marks.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Content and final use]-->B{Photo or scalable shape?}
 B-->|Photo|C[Choose appropriate raster]
 B-->|Shape|D[Preserve editable vector]
 C-->E[Export to size]
 D-->E
 E-->F[Open and inspect]
~~~

**Text description:** Start with goal and permitted content, build a readable design, check the exported result and document corrections.

## 3. First-time practical with full steps

1. Draw an 8×8 grid. Each square represents one raster pixel; enlarging it does not invent lost image detail.
2. Draw a circle described by a centre and radius. Explain why the vector shape can be rerendered for a large banner from the same paths.
3. Make a five-row format table: JPEG for photographic lossy images without alpha; PNG for lossless pixel art/transparency; SVG for vector shapes; PDF for mixed document content; WebP for raster web graphics.
4. A 1200×600 pixel banner has width-height ratio 2:1; at width 600, proportional height is 300.
5. A 1500×2100 pixel image displayed/printed at nominal 300 pixels per inch corresponds to 5×7 inches at that density. Quality still depends on original content.
6. Design a fictional wordmark and make a manifest describing editable vector source plus 512×512 transparent PNG copy if a tool exports one.
7. Choose safe source and rights: track author and licence, keep editable originals, and avoid copying proprietary marks.
8. Note that SVG uploads can include scripts and external references: untrusted SVG must be sanitized or handled with appropriate security restrictions.
9. Reopen any actual exports; check whether background alpha, shape proportions and text remain correct.

## 4. Guided variation

A portrait has 800×1200 pixels. With target width 400, calculate height 600 to preserve proportion. Explain how cropping differs from stretching.

## 5. Independent learner task

For an imaginary NGO select formats for logo, original photo, transparent icon and print poster; calculate 2048×1024 banner at 1024 width, and write a rights, editability and QA table.

**Submission:** Editable source or labelled paper equivalent, original data, answer, permissions, and executed/not-run QA record.

## 6. Worked answer

A 2048×1024 banner becomes 1024×512. Original logo remains editable in a suitable vector source, photos use optimized raster, print poster has a reviewed PDF and original working file.

## 7. Troubleshooting

Pixelation -> re-export from higher-resolution source/vector; distortion -> constrain aspect ratio; transparency lost -> inspect alpha; enormous files -> compress optimized copy while retaining originals.

## 8. Five questions and model answers

Raster? Pixel grid. Vector? Paths/shapes. Ratio 1200:600? 2:1. Does JPEG normally contain transparency? No. Why keep source? For editing and reproducibility.

## 9. Mastery rubric

| Criterion | Points |
| --- | ---: |
| Correct vocabulary and reasoning | 5 |
| Guided practice or honest simulation | 5 |
| Independent changed-data attempt | 5 |
| Answer and output evidence | 5 |
| Troubleshooting | 5 |
| Accessibility, originality and explanation | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30. Offline simulation is not a practical software certificate.

## 10. Accessibility and offline route

Draw the design on paper, write text alternatives for visual hierarchy, name colours in words, and distinguish calculated results from measured tool output. Provide enlarged print where useful.

## 11. Next and trustworthy reading

**Next:** [GRA04](GRA04.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Official reference:** https://inkscape.org/learn/tutorials/

**Author QA:** No live application run or beginner learning outcome is asserted by this lesson.
