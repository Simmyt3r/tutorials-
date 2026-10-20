# SAC11: How Managed Redis and Valkey Cache Services Work

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** Aiven Valkey, Redis-compatible managed caches  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

A memory store keeps small keyed values with fast access and optional expiry. Providers manage hardware, replication, eviction policies, persistence, failover, backups and access control. Application caching must distinguish hit, miss, stale, per-user data, invalidation and expiry. This mini uses **SQLite with expires timestamps**, not in-memory Valkey, Redis network protocol or LRU eviction.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart LR
 A[App GET key]-->B[Cache lookup]
 B-->|hit|C[Return value]
 B-->|miss|D[Database or origin]
 D-->E[Set with TTL]
 E-->C
~~~

**Text equivalent:** A App GET key  → B Cache lookup ; B → |hit|C Return value ; B → |miss|D Database or origin ; D → E Set with TTL ; E → C. The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC11`, then `python Sacred/lab.py check SAC11`. Note that the test should be performed soon after generation because its example TTL is one hour.
~~~

**Inspect:** `Sacred/_work/SAC11/` → cache.db with kv(key,value,expires). All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

The stored expiry is in the future and the `banner` row can be read. No Redis protocol is used.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Open `cache.db` and inspect key `banner`, value `Practice Only`, and a Unix expiration timestamp. The checker verifies that the value has not expired during the immediate practice run.
2. Define GET semantics: if row missing or `expires` is in the past, return MISS; otherwise return cached value. Write small pseudocode or Python query.
3. Set a second pretend key `lesson:1` with value `Files` and expiry one minute later; demonstrate how a per-key TTL changes cached lifetime.
4. Draw cache-aside behavior: app checks cache; if missing reads source; cache result with TTL; return to client. Invalidate when source content changes.
5. Explain why caching private user dashboards under a shared key like `dashboard` can leak one user's data to another. The practice data are public-only.
6. Distinguish cache from authoritative database: loss of cached content should generally not destroy required business records in a cache-aside architecture.
7. Optional real local Valkey on Docker-capable PCs: follow verified official docs for a supported `valkey/valkey` image; bind port 6379 to `127.0.0.1` and inspect PING using supported `valkey-cli`. Do not expose unauthenticated Redis/Valkey to LAN/internet.
8. Make a table for memory cap, cache hit ratio, evictions, persistence, backup, ACLs and replication. Label as unimplemented until measured in real runtime.

## 6. Troubleshooting and recovery

If `check` fails after an hour, the TTL likely expired, which is expected; rerun the disposable demo. If storing a private value, stop and use a key/access partitioning design.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC11` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No Redis/Valkey protocol, memory-resident speed, eviction, multi-node replication, pub/sub, TLS, authentication, or persistence guarantees.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Design a 10-item lesson catalog cache with TTL, invalidation and fail-open origin lookup, and include a privacy failure scenario.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** Why should critical wallet balances usually not be the only data held in a cache?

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

**Official documentation:** https://aiven.io/docs/products/valkey  
**Next:** [SAC12](SAC12.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.
