# NET01: Networks, Routers, IP Addresses and DNS from Zero

**Module ID:** NET01  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [E08](E08.md), [F06](F06.md)  
**Outcome:** Explain and perform safe, repeatable networking and infrastructure tasks using fictional or authorized practice systems.  
**Time:** 3–6 hours  
**Status:** Written tutorial authored; classroom and real infrastructure execution pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart LR
 A[Phone browser]-->B[Local Wi-Fi router]
 B-->C[ISP]
 C-->D[DNS resolver]
 D-->E[Server IP and HTTPS]
 E-->F[Page response]
~~~

**Text description:** Begin with a permitted client or practice project, identify responsible components, make only scoped changes, verify failures/results and retain a recovery path.

## 3. Beginner vocabulary

**Network** joins devices; **LAN** is local network; **router** forwards traffic between networks; **IP address** identifies network interface; **DNS** resolves domain to records; **gateway** is path to other networks; **HTTPS/TLS** protects web traffic in transit.

## 4. Guided practical from zero

1. Draw a fictional setup: one Android phone, one laptop and one home router. Make address table with *documentation-only* example IPs 192.0.2.10 and 192.0.2.11 on an invented network illustration. Explain that 192.0.2.0/24 is reserved for documentation, not a real default home LAN.
2. Describe a practical real home LAN using private address blocks such as 192.168.x.x, but never assume a particular user's router IP; inspect authorized device settings.
3. Draw LAN device → Wi-Fi access point/router → ISP → internet host. Label each role and distinguish Wi-Fi radio from internet access.
4. Trace a request for example.com conceptually: browser needs address; resolver may provide DNS answer; client communicates with service; HTTPS authenticates and protects data in transit, but does not guarantee the website owner is trustworthy.
5. Explain that DNS results may be cached and might contain several record types; looking up domain name does not itself send your entire requested document.
6. On a phone you own, use network details to inspect current Wi-Fi IP/gateway/DNS if available. Record only redacted/synthetic values in a publicly shared report.
7. Create fault branches: Wi-Fi disconnected, gateway unreachable, DNS failure, HTTPS certificate failure, server unavailable. A broken webpage does not automatically mean DNS is the cause.
8. Calculate a teaching example: 1 megabit per second for 8 seconds transfers at most about 1 megabyte at the raw rate, before protocol overhead; 8 bits per byte. This is not real speed guarantee.
9. Write a six-row troubleshooting worksheet with symptom, layer, safe diagnostic, actual observed result/NOT RUN and next step.
10. Never scan or attack other people's routers; all practical traffic must be on your own or authorized test network.

## 5. Guided variation

Wi-Fi signal is strong but a site cannot load. Give at least three possible causes beyond Wi-Fi radio strength and a safe observation for each.

## 6. Independent challenge

Draw a two-device home network with router, ISP, DNS resolver and one public web server. Explain IP vs DNS and produce five failure/recovery scenarios.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

The router bridges local and external routes, DNS resolves names, and HTTPS secures transport. No single symptom conclusively diagnoses a layer without observations.

## 8. Faults and troubleshooting

IP and URL treated identical → define; Wi-Fi called internet → distinguish; certificate warning bypassed → stop/review; published screenshots expose private identifiers → redact.

## 9. Five questions with answers

What does DNS do? Name resolution. Router role? Forward between networks. HTTPS makes operator trustworthy? No. Can Wi-Fi be up while internet down? Yes. 8Mb equals MB? 1MB.

## 10. Assessment

| Criterion | Points |
| --- | ---: |
| Core principles and vocabulary | 5 |
| Guided task or labelled simulation | 5 |
| Independent changed-data task | 5 |
| Correct diagnostic/evidence | 5 |
| Safe recovery and rights | 5 |
| Plain language and accessible diagram | 5 |
| **Total** | **30** |

**Suggested mastery:** 24/30. Written design work must not be misreported as an operationally deployed, tested service.

## 11. Offline and low-resource route

Draw topology and labelled sample files without connecting to any network. Use printed command/output examples and include a text alternative for the diagram. Record NOT RUN for actual terminal/deployment tests.

## 12. Progression and sources

**Next:** [NET02](NET02.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Web_standards/How_the_web_works

**Verification boundary:** Software provider changes and operating-system-specific behavior require supervised real tests before institutional release.
