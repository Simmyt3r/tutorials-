# Sacred lab command reference

Run from the **repository root**. The examples below use `python`; substitute `py` on Windows if `python` is not configured.

~~~bash
python Sacred/lab.py list
python Sacred/lab.py run SAC01
python Sacred/lab.py check SAC01
python Sacred/lab.py serve SAC01 --port 8765
python Sacred/lab.py check
~~~

**Workflow:** `run` writes synthetic files to `Sacred/_work/<ID>/`, `check` validates hashes and service-specific invariants for an existing lab, and `serve` starts only a **127.0.0.1** local server. `check` with no ID independently generates/tests all 25 labs in temporary directories and deletes those test workdirs on completion.

Other exact commands:

~~~bash
python Sacred/lab.py run SAC02
python Sacred/lab.py lookup SAC02 www.practice.test
python Sacred/lab.py run SAC07
python Sacred/lab.py invoke SAC07 slug
python Sacred/lab.py run SAC06
python Sacred/lab.py rollback SAC06 v1
python Sacred/lab.py check SAC06
python Sacred/lab.py serve SAC15 --port 8765
~~~

With SAC15 serving, visit `http://127.0.0.1:8765/api/predict?text=good%20clear`. For SAC18 visit `/api/tasks`; SAC03 `/app`; SAC02 `/lookup?name=www.practice.test`; SAC08 `/asset`; SAC14 `/` and `/predict?text=good`.

Stop serving with **Ctrl+C**. If port 8765 is occupied, use another unprivileged port such as 8766. Do **not** expose on `0.0.0.0` or a public address. Multiple services on the same port cannot run simultaneously.

## Evidence to record after each lab

| Field | Example |
| --- | --- |
| Lab | SAC06 |
| Goal | Deploy v2, roll back to v1 |
| Environment | Local Python version; OS |
| Action run | `run`, `check`, `rollback`, `serve` |
| Actual observation | Result actually displayed |
| Verification | PASS / FAIL / NOT RUN |
| Simulation limit | No remote cloud deployment |
| Security finding | localhost and dummy data only |

If a check fails, inspect `Sacred/_work/<ID>/` and the exact error before retrying. Running `run` again refreshes the demonstration and may overwrite synthetic output in that lab; never treat `_work` as a production database.

## Capstone: two same-origin live API checks

After `python Sacred/lab.py run SAC25` and `python Sacred/lab.py serve SAC25 --port 8765`, open `http://127.0.0.1:8765/`, click **Load lesson** and **Run toy predictor**, or visit `/api/lessons` and `/api/predict?text=good%20clear` directly. The first reads one synthetic SQLite row, and the second uses fixed keyword rules (no trained model). Browser tests are manual; `check` verifies local file/database invariants only.
