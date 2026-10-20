# NET-T02: Wireshark: Inspect Authorized DNS and TCP Traffic Safely

**Module ID:** NET-T02  
**Track:** NET practical network and operations tool lab · Level 4  
**Prerequisites:** [NET01](NET01.md), [NET-T01](NET-T01.md)  
**Outcome:** Safely inspect a network or local service and explain observations with no unauthorized operations.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Actual hardware/tool behavior and novice testing pending.  
**Security:** Only use owned/approved practice devices and data; redact IPs/secrets/identifiers from shared outputs.

## 1. Everyday problem and tool use

These labs teach diagnosis on a test system. A command listed in Markdown is not proof a device actually ran it; the learner must show observed results and retain a safe recovery route.

## 2. Diagram

~~~mermaid
flowchart TD
 A[Consent and interface scope]-->B[Short packet capture]
 B-->C[Generate permitted DNS traffic]
 C-->D[Use display filter]
 D-->E[Inspect protocol fields]
 E-->F[Redact/delete capture]
~~~

**Text alternative:** Start with permitted environment, perform only read-only or scoped actions, inspect actual result, understand failures and record evidence without sensitive material.

## 3. Plain-language vocabulary

Packet capture records network frames and may contain sensitive metadata/content; capture filter limits which packets are recorded; display filter hides nonmatching captured packets without deleting them; DNS request/response carries name-resolution information; TLS usually encrypts HTTP content.

## 4. Beginner walkthrough

1. Read lab permission rule: capture only traffic on your own device and interface or a lab where administrator explicitly approved capture. Do not sniff shared school networks or intercept other users' communications.
2. Install official Wireshark with packet capture support where permitted. If privileged capture permission is unavailable, use an openly licensed instructor-provided sample capture or paper diagram, and do not bypass security.
3. Open Wireshark, inspect interface list and choose the active interface you own. Start a **short** capture only after closing private sessions, banking apps and chat.
4. Generate one safe lookup using nslookup example.com in a local terminal. Your resolver may use encrypted DNS, caching or another implementation, so visible classic DNS packets are **not guaranteed**.
5. Stop capture quickly. In Display Filter field enter dns, apply and inspect packet list. If none appear, document outcome and discuss encrypted/cached resolution instead of fabricating a DNS frame.
6. Next use tcp as display filter and inspect one safe packet's source/destination (redact actual addresses), ports and protocol details; do not infer application content from a TCP header alone.
7. Explain capture vs display filter using example capture-filter syntax port 53 and display filter dns. A display filter does not remove existing packets from the capture file.
8. Note HTTP without TLS may expose text; HTTPS encrypts protected application content in transit. Do not attempt to circumvent TLS or recover other people's private traffic.
9. Write three-line analysis: what protocol was observed, which fields were visible, what conclusions can and cannot be made. Record actual observation vs simulated teaching packets.
10. Save any permitted capture only if safe to retain under the lab's retention policy; otherwise securely discard it. Never upload a raw trace containing credentials or third-party identifiers to public GitHub.
11. If no approved packet capture is possible, draw Client → DNS Resolver → Client and label request/answer types, then mark live capture NOT RUN.

## 5. Guided variation

A dns display filter shows no frames after a successful domain lookup. Explain cache, encrypted DNS or interface choice and why you cannot create fictitious evidence.

## 6. Independent task

Make a restricted capture checklist, two display filters, one protocol observation template and a secure disposal plan for a DNS test on an authorized device.

**Submit:** command/procedure log, safe redacted output if executed, version and environment, expected-vs-observed checks, a text diagram alternative and a NOT RUN label for unavailable steps.

## 7. Answer key

Visible traffic depends on actual resolver and policy. The key concept is a filter's scope and data sensitivity; a blank capture can be a legitimate result.

## 8. Troubleshooting and safe recovery

No interfaces → driver/capture permissions; unknown third-party traffic → stop; no DNS frames → record cache/encryption possibility; huge capture → limit duration; leaked packets → restrict and remediate.

## 9. Review questions and answers

Capture vs display filter identical? No. Display filter delete frames? No. Is dns filter guaranteed to show packet? No. Can PCAP reveal sensitive data? Yes. Must scope be authorized? Yes.

## 10. Rubric (30 points)

| Criterion | Marks |
| --- | ---: |
| Tool boundaries and concepts | 5 |
| Guided or marked simulation | 5 |
| Independent variant | 5 |
| Correct evidence and interpretation | 5 |
| Error recovery and minimal privilege | 5 |
| Privacy, accessibility and clarity | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30. Paper task is not a verified network/tool operation.

## 11. Offline and low-resource route

Read mock outputs, diagram interfaces and perform arithmetic on paper. When packet capture, Docker or network access is disallowed, do not circumvent security. Use permitted instruction and label actual tool practice pending.

## 12. Next and official reading

**Next:** [NET-T03](NET-T03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://www.wireshark.org/docs/wsug_html/

**Editorial boundary:** These instructions are authored rather than actually executed against users' devices or services.
