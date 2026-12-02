-- Start-ups in France Navigator with a SIREN, flagged for the procurement join.
-- Save the result as data/navigator/navigator_startups.csv (columns: siren, vc, ai).
--   vc = 1 when the organisation has at least one round with stage pre_seed, seed or series_a to series_f
--   ai = 1 when the organisation carries the Artificial Intelligence or Voice AI sector
-- One row per distinct SIREN; an organisation with several SIRENs contributes each of them.
SELECT le.siren,
       max(CASE WHEN EXISTS (SELECT 1 FROM funding_rounds f WHERE f.organization_id = o.id
                 AND f.stage::text IN ('pre_seed','seed','series_a','series_b','series_c','series_d','series_e','series_f'))
                THEN 1 ELSE 0 END) AS vc,
       max(CASE WHEN EXISTS (SELECT 1 FROM organization_sectors os JOIN sectors s ON s.id = os.sector_id
                 WHERE os.organization_id = o.id AND s.slug IN ('artificial-intelligence','voice-ai'))
                THEN 1 ELSE 0 END) AS ai
FROM organizations o
JOIN legal_entities le ON le.organization_id = o.id
WHERE o.organization_type = 'startup' AND le.siren ~ '^[0-9]{9}$'
GROUP BY le.siren
ORDER BY le.siren;

-- Counts quoted on the page (data/navigator/navigator_counts.json):
-- SELECT count(DISTINCT le.siren) AS startups_with_siren FROM organizations o JOIN legal_entities le ON le.organization_id = o.id
--   WHERE o.organization_type = 'startup' AND le.siren ~ '^[0-9]{9}$';
-- SELECT count(*) AS startups_without_siren FROM organizations o WHERE o.organization_type = 'startup'
--   AND NOT EXISTS (SELECT 1 FROM legal_entities le WHERE le.organization_id = o.id AND le.siren ~ '^[0-9]{9}$');
