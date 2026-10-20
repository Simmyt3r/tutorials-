# NET-T01: Windows and Linux: Inspect IP, Gateway, DNS and Routes

**Module ID:** NET-T01  
**Track:** NET practical network and operations tool lab · Level 4  
**Prerequisites:** [NET01](NET01.md), [NET02](NET02.md)  
**Outcome:** Safely inspect a network or local service and explain observations with no unauthorized operations.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Actual hardware/tool behavior and novice testing pending.  
**Security:** Only use owned/approved practice devices and data; redact IPs/secrets/identifiers from shared outputs.

## 1. Everyday problem and tool use

These labs teach diagnosis on a test system. A command listed in Markdown is not proof a device actually ran it; the learner must show observed results and retain a safe recovery route.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Authorized device]-->B[Inspect network settings]
 B-->C[Resolve safe domain]
 C-->D[Check route]
 D-->E[Compare symptoms]
 E-->F[Record and redact]
~~~

**Text alternative:** Start with permitted environment, perform only read-only or scoped actions, inspect actual result, understand failures and record evidence without sensitive material.

## 3. Plain-language vocabulary

Adapter/interface connects a device to network; IPv4 address identifies interface; default gateway forwards nonlocal traffic; DNS resolver translates names; route table selects next hop; ping measures ICMP echo and may be blocked.

## 4. Beginner walkthrough

1. Confirm you own the test device and network or have permission to examine its settings. Do not probe a neighbor's router. Use a small worksheet containing command, expected field, observed result/NOT RUN and explanation.
2. On Windows open Settings → Network & internet → current connection → Properties. Look for assigned IPv4 address and DNS/gateway where displayed; actual settings path varies by release.
3. Open Command Prompt on your own PC and enter these read-only diagnostic commands separately:

~~~bat
ipconfig /all
route print
nslookup example.com
ping -n 2 example.com
~~~

4. On an authorized Linux desktop or VM, use:

~~~sh
ip -brief address
ip route
getent ahosts example.com
ping -c 2 example.com
~~~

5. Record only whether interfaces and a default route exist; redact real IP addresses, device names and DNS identifiers before publishing. Use documentation example 192.0.2.5 for diagrams, not as if it were measured.
6. Compare gateway vs DNS: a configured IP and route do not guarantee successful name resolution; DNS success does not guarantee the remote application is working.
7. If ping fails, explain firewalls or ICMP policy may block it even when HTTPS works. Do not diagnose "internet down" solely from one timeout.
8. On Windows, route print lists both IPv4/IPv6 routes; on Linux, ip route may default to IPv4 unless instructed otherwise. Record current command output, not guesses.
9. Write diagnostic sequence: Wi-Fi association → local IP → default route → DNS lookup → permitted website access. Stop before accessing unauthorized network services.
10. Finish with an independent text explanation of the path used by a laptop to reach a practice web page. Restore original network settings untouched; this lesson makes no config changes.

## 5. Guided variation

DNS lookup works but web page returns 500. Explain why DNS is unlikely to be the only fault; suggest an authorized app/server health check.

## 6. Independent task

Perform or plan a five-command network settings audit on your own Windows/Linux device, with output fields, safe redaction and interpretation of three failure scenarios.

**Submit:** command/procedure log, safe redacted output if executed, version and environment, expected-vs-observed checks, a text diagram alternative and a NOT RUN label for unavailable steps.

## 7. Answer key

A correct report distinguishes address, gateway, DNS and HTTP; exact live IP values cannot be predetermined. A failed ping is not proof of universal connectivity loss.

## 8. Troubleshooting and safe recovery

Command not found → choose OS variant; IP exposes private details → redact; no gateway → check connection safely; ping blocked → inspect another permitted service; tool requests admin → don't elevate unnecessarily.

## 9. Review questions and answers

What command shows Windows adapter details? ipconfig /all. Linux route? ip route. DNS command Windows? nslookup. Does ping timeout prove website offline? No. Should route settings be changed in audit? No.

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

**Next:** [NET-T02](NET-T02.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://ubuntu.com/server/docs/network-configuration

**Editorial boundary:** These instructions are authored rather than actually executed against users' devices or services.
