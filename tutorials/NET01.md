# NET01: Networks, Routers, IP Addresses and DNS from Zero

**Module ID:** NET01  
**Track:** Networking, Cloud and Operations · Level 4  
**Prerequisites:** [E08](E08.md), [F06](F06.md)  
**Outcome:** Trace name resolution separately from packet routing, interpret a supplied IPv4 prefix and distinguish common network/service failure evidence.  
**Time:** 3–6 hours  
**Status:** Written tutorial with scoped local checks; classroom, Windows, browser and real infrastructure validation pending.  
**Safety:** No scanning, privileged changes or deployment against unowned devices/services; credentials stay secret.

## 1. Familiar task

Reliable digital services depend on understandable systems and evidence. Every exercise begins with a small problem and separates an intended result from an observation obtained on a real device.

## 2. Architecture or workflow diagram

~~~mermaid
flowchart TD
 A[Client browser] --> B[DNS resolver query when needed]
 B --> C[Address answer or cache]
 C --> D[Client connects to service through network route]
 D --> E[TLS verification and HTTP request]
 E --> F[Service response]
~~~

**Text description:** The client obtains an address from DNS or cache, then connects to the service using its network route. The DNS resolver does not forward the page response in this model. TLS and HTTP follow as separate steps; resolver and web-service traffic may use different paths.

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

### Supplied address and fault cards

This is a paper network; do not configure or contact these documentation addresses. LAN prefix is `192.0.2.0/24` (mask `255.255.255.0`), phone `192.0.2.10`, laptop `192.0.2.11`, gateway `192.0.2.1`; invented DNS resolver is `198.51.100.53`. Example name `portal.example` resolves to documentation server `203.0.113.20`. A resolver can be outside the LAN; it is not necessarily the next hop for page content. Normal packet delivery uses routing independently of name resolution.

| Question | Worked answer |
| --- | --- |
| Are phone and laptop in the same /24? | Yes, both have prefix 192.0.2.0/24. |
| Network / broadcast addresses? | 192.0.2.0 / 192.0.2.255; neither assigned to an ordinary host here. |
| Is 203.0.113.20 in this LAN? | No; traffic normally goes through the configured gateway. |
| Does changing DNS create a route? | No; name resolution and packet routing are separate. |
| Is a /24 always a home LAN? | No; prefix length and address allocation are independent concepts. |

Optional offline arithmetic: run this standard-library Python code. It computes address membership and sends no packets.

```python
from ipaddress import ip_address, ip_network
lan = ip_network('192.0.2.0/24')
assert ip_address('192.0.2.10') in lan
assert ip_address('192.0.2.11') in lan
assert ip_address('203.0.113.20') not in lan
assert str(lan.netmask) == '255.255.255.0'
assert len(list(lan.hosts())) == 254
print(lan.network_address, lan.broadcast_address)
```

Fault worksheet (supplied outcomes are **SIMULATED**, not commands to probe a network):

| Symptom / supplied evidence | Interpretation and next safe step |
| --- | --- |
| Wi-Fi disabled | Local link unavailable; enable only on the owned device and retry. |
| Strong Wi-Fi, no assigned address in expected LAN | Review authorized IP/DHCP settings; signal strength does not prove usable configuration. |
| All external names fail, local page works | Resolver or upstream path is a hypothesis; inspect configured DNS and local error details. |
| Name resolves, TCP connection times out | Could be route, filtering or unavailable service; ask the authorized owner for service/path evidence. |
| Browser shows certificate-name mismatch | Stop; check URL, clock and owner-managed certificate; never bypass verification as a repair. |
| HTTP 404 for one lesson, homepage works | Server is responding; inspect that URL/file/release rather than blaming Wi-Fi. |

A failed ping can reflect blocked ICMP rather than a failed application, and a successful ping does not establish HTTPS health. Repeat the address worksheet with `192.0.2.128/25`: .130 is inside, .11 outside; network=.128, broadcast=.255, 126 ordinary host addresses. The /24 and /25 counts here exclude network/broadcast; do not generalize that rule blindly to /31 point-to-point or /32 cases. See [Python ipaddress](https://docs.python.org/3.12/library/ipaddress.html).

## 5. Guided variation

Wi-Fi signal is strong but a site cannot load. Give at least three possible causes beyond Wi-Fi radio strength and a safe observation for each.

## 6. Independent challenge

Draw a two-device home network with router, ISP, DNS resolver and one public web server. Explain IP vs DNS and produce five failure/recovery scenarios.

**Deliver:** Network/process diagram with text alternative, safe commands or procedural details, actual-or-simulated findings, rights/security check and reproducible acceptance-test register.

## 7. Model solution and verification

The router forwards packets between networks, DNS resolves names, and HTTPS secures transport. No single symptom conclusively diagnoses a layer without observations.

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



**Scoped verification (28 October 2026):** Executed supplied subnet calculations, Bash file copy/rename/compare and named-file cleanup, JSON restore plus changed-backup failure, portal generation/overwrite refusal, link/data/public-inventory checks, local HTTP responses and broken-link 404, separate-tree byte comparison and post-restore HTTP checks, and Git stage/branch/commit/revert. Checked fictional cost arithmetic, Python syntax and Markdown fences. Windows/PowerShell, browser layout/keyboard/accessibility, real DNS/TLS/router/cloud behavior, independent backup storage and learner handoff remain unverified. Local HTTP/content recovery is not production deployment or full RPO/RTO evidence.
