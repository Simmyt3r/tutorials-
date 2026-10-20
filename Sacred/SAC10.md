# SAC10: How Aiven Kafka and Event Streams Work

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** Aiven Apache Kafka, event platforms  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

Kafka provides persistent, partitioned event logs. Producers publish records to topics and consumers track offsets; replay is possible within retention. Aiven operates brokers, quotas, storage, monitoring, upgrades and network security. A queue, stream and database have different delivery/retention guarantees. Our mini uses a **SQLite append-only table** with offsets, not Kafka protocol, replication or group coordination.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart LR
 A[Producer]-->B[Topic partition log]
 B-->C[Offset 0]
 C-->D[Offset 1]
 D-->E[Consumer group]
 E-->F[Commit processed offset]
~~~

**Text equivalent:** A Producer  → B Topic partition log ; B → C Offset 0 ; C → D Offset 1 ; D → E Consumer group ; E → F Commit processed offset . The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC10` and `python Sacred/lab.py check SAC10`. Inspect `Sacred/_work/SAC10/events.db` offline; no broker is listening.
~~~

**Inspect:** `Sacred/_work/SAC10/` → events.db with messages(offset,topic,payload). All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

Two SQLite rows are present with offsets `[0, 1]`. The checker asserts exact order.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Read the two synthetic events in the `training` topic. Offsets are 0 `created` and 1 `reviewed`, demonstrating monotonically increasing order within one partition-like sequence.
2. Use Python sqlite3 to query `SELECT offset,topic,payload FROM messages ORDER BY offset`; explain why consumer offset points to a position in the event log.
3. Add a third event at offset 2 using an authorized disposable database copy; rerun `check` and note registered manifest will detect changes. Reset only demo data if acceptable.
4. Draw producer, topic, partition, consumer and committed offset. One consumer can reprocess an old event if it restarts before committing, so side effects need idempotency.
5. Explain consumer groups and partition assignment conceptually. This one-table lab has no groups, durable acknowledgements, retries, rebalance or dead-letter topic.
6. Design an order `order_created` practice event with fake ID, event version, created time and minimal payload. Do not place passwords or personal health data in a topic.
7. Estimate with synthetic throughput: 2 events each 500 bytes means 1,000 bytes of payload, ignoring broker overhead and replication. This is not provider capacity planning.
8. For closer parity, use Aiven official Kafka documentation with a local Kafka/Redpanda-compatible broker on a well-resourced authorized machine. Check its actual supported image and configuration; don't assume this tiny SQLite log is network-compatible.

## 6. Troubleshooting and recovery

Duplicate offset raises a unique-key error; retry must allocate a new offset correctly, not overwrite prior events. A consumer reprocess must not repeat a paid transfer.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC10` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No Kafka broker, binary log segments, partitions, consumer group rebalance, acknowledgment levels, replication, retention compaction, schema registry, Kafka TLS or ACLs.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Draw a three-event registration pipeline (fake data), define producer/consumer offset handling, one failure/replay scenario and how to test idempotency.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** If a consumer processes a message and crashes before committing its offset, why might it see that message again?

**Expected reasoning:** Describe which state is durable, who authorizes operations, what a replay/failure looks like and what the miniature leaves unimplemented. Using a correctly verified test value does not justify generalizing to customer-scale services.

## 10. Assessment (30 points)

| Category | Points |
| --- | ---: |
| Define provider responsibilities | 5 |
| Diagram request/control flow accurately | 5 |
| Set up and verify the local mini | 5 |
| Complete independent changed-data task | 5 |
| Diagnose limits or a deliberate failure | 5 |
| Security, permissions and honest evidence | 5 |
| **Total** | **30** |

**Suggested pass:** 24/30; claims of having executed software require real observed output, not copy-pasted example results.

## 11. Further reading

**Official documentation:** https://aiven.io/docs/products/kafka  
**Next:** [SAC11](SAC11.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.
