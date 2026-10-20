# NET-T04: Docker: Run an Isolated Local Practice Web Server

**Module ID:** NET-T04  
**Track:** NET practical network and operations tool lab · Level 4  
**Prerequisites:** [NET03](NET03.md), [NET05](NET05.md)  
**Outcome:** Safely inspect a network or local service and explain observations with no unauthorized operations.  
**Time:** 4–6 hours  
**Status:** Authored Markdown. Actual hardware/tool behavior and novice testing pending.  
**Security:** Only use owned/approved practice devices and data; redact IPs/secrets/identifiers from shared outputs.

## 1. Everyday problem and tool use

These labs teach diagnosis on a test system. A command listed in Markdown is not proof a device actually ran it; the learner must show observed results and retain a safe recovery route.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Docker available]-->B[Pull permitted image]
 B-->C[Run on localhost]
 C-->D[Open test page]
 D-->E[Inspect container and logs]
 E-->F[Stop and remove]
~~~

**Text alternative:** Start with permitted environment, perform only read-only or scoped actions, inspect actual result, understand failures and record evidence without sensitive material.

## 3. Plain-language vocabulary

Image is immutable template; container is a running instance; port mapping connects host port to container port; volume stores data separately; registry distributes images; localhost binds access to the local host; Docker daemon requires elevated host capabilities.

## 4. Beginner walkthrough

1. Check Docker Desktop/Engine's current official system requirements and licence; old computers, restricted school PCs or virtualization-disabled machines may not run it. Paper plan is acceptable but does not prove container skills.
2. Work on your own test machine, with Docker legitimately installed; never expose daemon socket, give containers uncontrolled host mounts or assume containers are strong security sandboxes.
3. Open terminal and inspect Docker version and daemon availability:

~~~sh
docker --version
docker info
~~~

4. Pull an approved public teaching image such as nginx from the official Docker Hub library, after checking provenance and network usage:

~~~sh
docker pull nginx:stable
docker run --name netlab-nginx --rm -d -p 127.0.0.1:8080:80 nginx:stable
~~~

5. Explain -d runs detached; --rm removes container on stop; 127.0.0.1:8080:80 maps **host loopback port 8080** to container port 80. It should not expose public network if binding is respected. Binding 0.0.0.0 would alter exposure.
6. Visit http://127.0.0.1:8080 in local browser if container started. Check welcome page. Do not claim the page loaded if port conflicts, image pulls fail, or daemon is absent.
7. Inspect live state using:

~~~sh
docker ps
docker logs netlab-nginx
docker stop netlab-nginx
~~~

8. After stop, --rm should remove the container; the pulled image remains cached unless separately removed. Confirm using docker ps -a; do not remove any unrelated container or image.
9. Add optional safe error scenario: host port 8080 already in use. Choose another permitted unused loopback port or stop own conflicting practice process, not a production service.
10. Write cleanup and verification table: image source, container name, exposed interface/port, observed output, logs, stop and whether artifacts remain. Record NOT RUN for any unavailable step.
11. Explain production caveats: image pinning/digests, resource limits, non-root user, network policy, vulnerability scanning, volume backup and secrets must be designed separately.

## 5. Guided variation

A colleague writes -p 8080:80 without loopback binding. Explain which interfaces may be exposed and why localhost-only is safer for this tutorial.

## 6. Independent task

Run or plan a local 8081→80 nginx container on loopback, with port mapping explanation, start/log/stop workflow, resource/permissions safety and five acceptance tests.

**Submit:** command/procedure log, safe redacted output if executed, version and environment, expected-vs-observed checks, a text diagram alternative and a NOT RUN label for unavailable steps.

## 7. Answer key

A tested local page requires Docker daemon, an available host port and observed browser output. Command text alone cannot prove container runtime.

## 8. Troubleshooting and safe recovery

Daemon unreachable → check sanctioned installation/permissions; port conflict → change localhost port; image unavailable → document network; unexpected exposure → stop and bind loopback; containers left running → clean owned name.

## 9. Review questions and answers

Image same as container? No. What does 127.0.0.1 do? Host-local binding. Is --rm removing image? No. Should Docker daemon be public? No. Does docker ps show running containers? Yes.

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

**Next:** [NET-T05](NET-T05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Reference:** https://docs.docker.com/get-started/

**Editorial boundary:** These instructions are authored rather than actually executed against users' devices or services.
