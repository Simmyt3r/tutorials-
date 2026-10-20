# SAC09: How Aiven Manages PostgreSQL and Other Databases

**Knowledge area:** Platform engineering / cloud internals, Sacred library  
**Real platform examples:** Aiven PostgreSQL, DBaaS providers  
**Prerequisites:** [Sacred setup and safety](README.md) · [Exact lab commands](COMMANDS.md)  
**Cost:** Default lab is free, local Python standard library; advanced real-server examples can require Docker or an authorized service.  
**Expected time:** 3–6 hours depending on optional advanced exercise  
**Status:** Authored with runnable local mini-platform; real vendor replication and novice classroom validation not claimed.

## 1. What this company or platform really does

Managed PostgreSQL is not merely a SQL query editor: the provider provisions VMs/containers, selects versions, patches software, rotates credentials, configures network isolation, monitors health, stores backups and coordinates restore. Aiven additionally supports multiple managed data products; a customer's application uses connection credentials and SQL, not the internal cloud VM. Our local mini uses **SQLite as an educational substitute**, not actual PostgreSQL or Aiven operations.

### Think about the business and engineering layers

The **control plane** creates, configures, grants and deletes resources. The **data plane** serves client requests or stores events. Other necessary functions include identity, isolation, billing, support, monitoring and recovery. A successful practice script tests only a deliberately small subset.

## 2. Architecture diagram

~~~mermaid
flowchart LR
 A[Control plane creates service]-->B[Compute + database engine]
 B-->C[Encrypted connection]
 C-->D[SQL queries]
 B-->E[Automated backups and monitoring]
 E-->F[Restore or replace node]
~~~

**Text equivalent:** A Control plane creates service  → B Compute + database engine ; B → C Encrypted connection ; C → D SQL queries ; B → E Automated backups and monitoring ; E → F Restore or replace node . The diagram is conceptual and not a map of the provider's proprietary hardware.

## 3. Exact setup of your mini version

From the root of the **Tutorials** repository, use one of the sequences below. Windows Python-launcher users can replace `python` with `py`. Linux/macOS users can replace it with `python3`. Do not run as Administrator/root just to practise.

~~~sh
`python Sacred/lab.py run SAC09` followed by `python Sacred/lab.py check SAC09`; optional `python Sacred/lab.py serve SAC09 --port 8765` only offers metadata, not SQL over HTTP.
~~~

**Inspect:** `Sacred/_work/SAC09/` → managed.db (SQLite database with notes table). All data here are synthetic and disposable. The lab server, if started, binds **127.0.0.1 only**. Stop it with Ctrl+C.

## 4. Expected result and how to verify it

The checker queries SQLite and confirms one `notes` row. It is not evidence of a provisioned Aiven service.

A check means local invariants and file digests matched on the machine where it ran. It does not mean a real cloud vendor was contacted, billed or tested. Record your OS, Python version and actual observed console output. Mark unexecuted actions **NOT RUN**.

## 5. Detailed practical investigation

1. Inspect `managed.db` using an authorized SQLite browser or standard Python `sqlite3` module. The database has one row: `(1, 'hello database')`.
2. Create your own Python file in a disposable folder to query records with `sqlite3.connect(...)` and `SELECT * FROM notes`; close the connection. SQLite uses a local file while PostgreSQL is a networked database service.
3. Write a service catalog record: project, region, engine, version, service plan, allowed networks, database role, backup retention, maintenance window, budget guardrail and owner.
4. Draw secure application connectivity: app → connection pool → TLS → database role → schemas/tables. Discuss least-privilege SQL roles and credentials kept server-side.
5. Design control-plane workflow `Create → Provision → Ready → Monitor → Backup → Restore/Delete`; every state transition needs audit evidence.
6. Change toy record to new dummy text, perform a SQLite backup to a different location and test a restore separately. Preserve original before experimentation.
7. Optional **real PostgreSQL** locally where Docker is approved: run `docker run --rm --name sacred-pg -e POSTGRES_PASSWORD=only-for-local-demo -p 127.0.0.1:55432:5432 -d postgres:17`, then `docker exec sacred-pg psql -U postgres -c 'SELECT version();'`. Stop via `docker stop sacred-pg`. Test only on disposable DB and do not use the sample password for real services.
8. Compare SQLite's single-file backup and PostgreSQL WAL/PITR, replication, pools and backups. Those are provider-side engineering problems not covered by this toy.

## 6. Troubleshooting and recovery

No such table → inspect database path. Database locked → close concurrent file handles. Docker daemon unavailable → stay on SQLite route. Port already used → choose another unprivileged loopback port.

For a disposable training file edited on purpose, hash mismatch is a *useful* failure: explain which bytes changed. Run `python Sacred/lab.py run SAC09` again only if it is acceptable to overwrite that lab's generated test artifacts.

## 7. Production differences, security and realistic next stage

No actual PostgreSQL engine, network user roles, TLS, HA/failover, replication, WAL/PITR, billing, fleet control or managed upgrades.

A more credible mini production-like system needs bounded resource use, accounts/roles, isolation, proper authentication and authorization, encryption, rate limiting, resilient data, tested backups and an operating owner. Never expose the practice services to the public Internet.

## 8. Independent challenge

Design a two-tenant managed database product with provisioning states, allowed-network policy, backup retention, privacy boundary and a measured restore test. Never invent a high-availability claim.

**Evidence format:** Write a table of setup steps, expected behavior, observed behavior, PASS/FAIL/NOT RUN, and the fault-recovery method. Include one diagram and its text alternative.

## 9. Self-test and worked answer direction

**Question:** Why can a database server be reachable but still unusable to an app? Consider credentials, permissions, schema, network ACLs, TLS and pool exhaustion.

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

**Official documentation:** https://aiven.io/docs/products/postgresql/get-started  
**Next:** [SAC10](SAC10.md)  
**Return to index:** [Sacred README](README.md)

**Versioning caveat:** Vendor pricing, feature access and SDK names can change. Check official docs before any real provisioning or spending.
