-- =============================================================================
-- Phase 45 · Merge two duplicate organisations + add missing SIRENs
-- =============================================================================
-- Found while matching INPI AI patent applicants to Navigator (phase44).
--
-- 1. Duplicate pairs, folded with merge_organizations(source, target):
--    * 'another-brain' (2 funding rounds 2018/2019, 3 sectors, city; no SIREN)
--        -> 'anotherbrain' (SIREN 827693466, website anotherbrain.ai).
--      Survivor gains the rounds, sectors and city (merge fills missing fields).
--    * 'dental-monitoring' (2021 growth round EUR 127.5M, 3 sectors; no SIREN)
--        -> 'dentalmonitoring' (SIREN 824001259, description, 4 rounds, founder).
--      The 2021 round does not duplicate any of the target's rounds
--      (2013, 2018, 2019, 2026).
--    Old ids are recorded in organization_merge_map by the function.
--
-- 2. Missing SIRENs, verified against the French company registry (via Pappers)
--    on 2026-11-29. All three are active. In each case the only other registry
--    hit is a "SIDE ..." investment holding, not the company.
--    * aptimiz      APTIMIZ      842614794  Angers, created 2018-10-01
--    * brightheart  BrightHeart  918652264  Paris, created 2022-09-01
--    * emobot       EMOBOT       912457512  Paris, created 2022-04-04
-- =============================================================================

BEGIN;

SELECT merge_organizations('another-brain', 'anotherbrain');
SELECT merge_organizations('dental-monitoring', 'dentalmonitoring');

WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"org":"aptimiz","legal":"APTIMIZ","siren":"842614794"},
  {"org":"brightheart","legal":"BrightHeart","siren":"918652264"},
  {"org":"emobot","legal":"EMOBOT","siren":"912457512"}
]$json$) AS (org TEXT, legal TEXT, siren TEXT))
INSERT INTO legal_entities (id, organization_id, legal_name, siren, country, is_primary, created_at, updated_at)
SELECT uuid_generate_v4(), o.id, s.legal, s.siren, 'France', TRUE, NOW(), NOW()
FROM source s JOIN organizations o ON o.slug = s.org
WHERE NOT EXISTS (SELECT 1 FROM legal_entities le WHERE le.siren = s.siren);

COMMIT;

SELECT o.slug, le.siren, o.city_id IS NOT NULL AS has_city, o.website,
  (SELECT COUNT(*) FROM funding_rounds f WHERE f.organization_id = o.id) AS rounds,
  (SELECT COUNT(*) FROM organization_sectors s WHERE s.organization_id = o.id) AS sectors
FROM organizations o LEFT JOIN legal_entities le ON le.organization_id = o.id
WHERE o.slug IN ('anotherbrain','another-brain','dentalmonitoring','dental-monitoring','aptimiz','brightheart','emobot')
ORDER BY o.slug;
