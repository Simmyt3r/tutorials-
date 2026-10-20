# Sacred: 25 cloud-platform internals and build-your-own mini platforms

**Purpose:** A technical knowledge library complementary to the 476+ beginner lessons in \`tutorials/\`. Learn what a cloud platform actually does and run **small, local, deliberately non-production replicas** of its essential ideas. These are NOT copies of Vercel, Aiven, Hugging Face or any company's proprietary infrastructure.

## Start here (Windows, Linux or macOS)

1. Install a supported Python 3.10+ from its official distributor; verify with \`py --version\` on Windows (if the Python launcher is installed) or \`python3 --version\` elsewhere.
2. In the repository root, list labs with \`py Sacred/lab.py list\` (Windows) or \`python3 Sacred/lab.py list\` (Linux/macOS).
3. Run your first lab: \`py Sacred/lab.py run SAC01\`. The generated web page lives under \`Sacred/_work/SAC01/site/index.html\`.
4. Verify: \`py Sacred/lab.py check SAC01\`.
5. Start a real local HTTP service: \`py Sacred/lab.py serve SAC01 --port 8765\`; visit **http://127.0.0.1:8765**. Press **Ctrl+C** to stop.
6. Validate **every lab** without overwriting your work: \`py Sacred/lab.py check\`. This checks all 25 labs in isolated temporary folders. Use \`python3\` instead of \`py\` when appropriate.

All code uses only the Python standard library. No Docker, account, credit card, GPU or external API key is required for the default route. Optional advanced labs show how to replace these toy components with real open-source software. Every lab specifies its **simulation boundary** and **real-world hardening gap**.

### Safety policy

- Bind only to loopback (\`127.0.0.1\`). **Never port-forward these services, expose them with a tunnel, run them publicly or put real data into them.**
- Sample tokens, credential flow, certificate metadata and the "auth service" are teaching examples, **not production security**. No public TLS, tenant isolation, rate limiting, DDoS protection, billing correctness, durable distributed consensus or compliance is implied.
- Never copy real production credentials into a practice project; treat local generated \`_work/\` as disposable, untracked data.
- A successful smoke test validates deterministic demonstration behavior, **not** the named real platform's proprietary implementation or availability.
- When testing actual provider accounts, always check authorization, current plan terms, and published official documentation.
- On underpowered Windows systems, start with the stdlib labs; full Docker stacks may require virtualization, more RAM and storage.

## Index of 25 studies

| File | Platform mechanism | Mini platform |
| --- | --- | --- |
| [SAC01](SAC01.md) | Hosting companies and static site hosting | Local static web host |
| [SAC02](SAC02.md) | DNS registrars and authoritative names | Local JSON zone resolver |
| [SAC03](SAC03.md) | Nginx and reverse proxies | Prefix-based route gateway |
| [SAC04](SAC04.md) | Certificate authorities and HTTPS | Certificate inventory + optional self-signed TLS |
| [SAC05](SAC05.md) | Shared hosting and cPanel-like tenants | Two practice document roots |
| [SAC06](SAC06.md) | Vercel deployments and rollback | Immutable versions + active release |
| [SAC07](SAC07.md) | Serverless functions | Allowlisted function router |
| [SAC08](SAC08.md) | CDN and caching | Local asset/cache demonstration |
| [SAC09](SAC09.md) | Aiven managed PostgreSQL | Database provisioner with SQLite analog |
| [SAC10](SAC10.md) | Aiven Apache Kafka | Append-only topic/offset store |
| [SAC11](SAC11.md) | Managed Redis/Valkey | Expiring key-value table |
| [SAC12](SAC12.md) | Backup-as-a-service | Copy, restore and hash verifier |
| [SAC13](SAC13.md) | Hugging Face Model Hub | Versioned model artifact registry |
| [SAC14](SAC14.md) | Hugging Face Spaces | Local browser demo space |
| [SAC15](SAC15.md) | Hugging Face Inference | Local rule-based API illustrating serving |
| [SAC16](SAC16.md) | Dataset repositories | Versioned CSV/data-card registry |
| [SAC17](SAC17.md) | Docker Hub/OCI registries | Manifest metadata store |
| [SAC18](SAC18.md) | Supabase backend platform | SQLite task API |
| [SAC19](SAC19.md) | Neon database branching | Independent SQLite branch |
| [SAC20](SAC20.md) | Cloudinary/media storage | Local SVG asset and integrity metadata |
| [SAC21](SAC21.md) | GitHub Actions/CI | Linted local static build |
| [SAC22](SAC22.md) | Hosted authentication | Toy signed expiring token |
| [SAC23](SAC23.md) | SMTP/mail services | Never-send .eml outbox |
| [SAC24](SAC24.md) | Observability platforms | Events and Prometheus-shaped counters |
| [SAC25](SAC25.md) | Cloud-platform architecture | Integrated site + data + model result |

## What is actually implemented?

\`Sacred/lab.py\` creates an **independent disposable working tree for each of the 25 labs** and verifies local invariants. Several are directly servable as loopback HTTP applications; others teach persistence, versioning, database isolation, signing, build output or integrity. Some components are intentionally metadata models rather than functional equivalents (e.g. SAC04 certificate policy, SAC17 registry manifest): follow the lab's **advanced route** for real TLS/OCI behavior. This limitation is essential, not a footnote.

**Content status:** 25 authored studies; actual third-party account exercises, physical-device tests and real production hardening have not been performed. Automated smoke tests check all 25 isolated demonstration outputs.

**Related training:** [Main Tutorials](../README.md) · [Tutorial Graph](../tutorial%20graph.md) · [Lab command reference](COMMANDS.md)
