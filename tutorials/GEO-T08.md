# GEO-T08: PostGIS: Synthetic Points and Spatial Distance Queries

**Module ID:** GEO-T08  
**Track/level:** GEO tool lab, L4  
**Prerequisites:** [GEO04](GEO04.md), [DBE02](DBE02.md)  
**Tool/access:** Disposable authorized PostgreSQL database with PostGIS enabled; never modify production data for a tutorial.  
**Time:** 3–5 hours including independent attempt  
**Outcome:** Create and check a defensible, synthetic spatial result.  
**Status:** Authored only; hands-on software and novice classroom validation pending.  
**Safety:** Use fictitious locations or authorized permitted data; no exposure of sensitive sites, production databases, passwords or unsubstantiated scientific claims.

## 1. Purpose and expected result

The learner will open a single named tool, execute or simulate a controlled task, verify the saved output, explain what it can and cannot prove, and record failures honestly.

## 2. Diagram

~~~mermaid
flowchart LR
 A[Authorized PostgreSQL lab]-->B[PostGIS extension]
 B-->C[Create SRID4326 test points]
 C-->D[Run geography distance filter]
 D-->E[Compare measured metres]
 E-->F[Explain units and clean up]
~~~

**Text alternative:** Begin with authorized inputs and tool setup, process data, verify outcome and abstain if data or quality is inadequate.

## 3. Vocabulary

SRID = coordinate reference identifier; PostGIS = spatial extension; geometry = CRS-coordinate geometry; geography = geodetic distance-capable type; ST_DWithin = test whether two spatial objects are within distance.

## 4. First guided practical

1. Work in a disposable database. Ask an authorized owner/administrator whether CREATE EXTENSION postgis is permitted. Never apply migration to a production database.
2. Open an approved SQL editor. Paste the sample only in a training database:

~~~sql
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE TABLE demo_sites (
 id TEXT PRIMARY KEY, kind TEXT NOT NULL,
 geom geometry(Point,4326) NOT NULL
);
INSERT INTO demo_sites VALUES
('A','practice',ST_SetSRID(ST_MakePoint(8.500,7.200),4326)),
('B','practice',ST_SetSRID(ST_MakePoint(8.501,7.200),4326)),
('C','practice',ST_SetSRID(ST_MakePoint(8.520,7.200),4326));
SELECT id, ST_AsText(geom), ST_SRID(geom) FROM demo_sites;
~~~

3. Verify exactly three invented points, each with SRID 4326. ST_MakePoint uses longitude before latitude.
4. A geometry distance in EPSG:4326 uses degrees, not metres. Cast to geography for a geodetic metre-based distance check:

~~~sql
SELECT id FROM demo_sites
WHERE ST_DWithin(
 geom::geography,
 ST_SetSRID(ST_MakePoint(8.500,7.200),4326)::geography,
 200
) ORDER BY id;
~~~

5. Expected near this invented low-latitude setting: A and B within 200 metres; C farther. Verify with an actual ST_Distance geography calculation if SQL executed, and record measured values.
6. Repeat with 50 metres. Expected A only: B is about 110 metres east of A. Never treat a guessed 0.001 degree as exact 100 metres.
7. Compare query plan (EXPLAIN) only on disposable data if permitted. Spatial indexing depends on operator, cast and chosen expression; a geometry GiST index may not automatically serve a geography-cast expression.
8. Record SQL version, result and limitations without saving real passwords or connection strings. Cleanup only owned training objects with approval.

## 5. Guided repeat

Predict a 100m query if D is inserted at lon=8.5005, lat=7.20. A and D should qualify; B (about 110m away) should not.

## 6. Independent assignment

Make a second invented table with four points and test both 100m and 300m geography radius. Explain SRID, degree-vs-metre difference, evidence and safe rollback/cleanup. Use owner-approved lab only.

**Hand in:** Safe source files or code, method and output if actually executed. If not executed, a clearly labelled paper simulation and test plan.

## 7. Worked answer

A and D qualify within roughly 100m of A; C is much farther. At 300m, A, B and D qualify while C does not. Actual distances must be checked after authorized execution.

## 8. Common issues and recovery

Extension denied → ask database owner; duplicate IDs → reset disposable table; distance unexpected → inspect SRID and geography cast; leaked credentials → rotate and keep secrets out of repository.

## 9. Knowledge check with answers

Longitude/latitude order in ST_MakePoint? Longitude first. EPSG:4326 geometry units? Degrees. Geography distance units? Metres. Can this target production? No. ST_DWithin purpose? Distance threshold.

## 10. Assessment (30 points)

| Criterion | Points |
| --- | ---: |
| Correct starting conditions and definitions | 5 |
| Guided steps or honest simulation | 5 |
| Independent new-data task | 5 |
| Output and numerical checks | 5 |
| Error recovery and limitations | 5 |
| Privacy, accessibility and communication | 5 |
| **Total** | **30** |

Suggested mastery 24/30. A paper-only exercise cannot establish operational fluency with the named software.

## 11. Offline/accessible route

Print the code/steps and calculate example values manually. Include this diagram's text alternative, distinguish figures with text rather than colour alone, and allow adapted input methods. Label offline work simulated; return to supervised tools later.

## 12. Further learning

**Next:** [GMD01](GMD01.md)  
**Graph:** [Tutorial Graph](../tutorial%20graph.md)  
**Official source:** https://postgis.net/docs/ST_DWithin.html

**Editorial boundary:** Written content is not a claim of installation, live account verification, external image acquisition or real learner testing.
