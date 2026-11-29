-- =============================================================================
-- AI patent filers missing from Navigator (from the INPI AI patents dataset)
-- =============================================================================
-- source: data/inpi_ai_patents/smaller_companies.csv (companies with 5+ AI patent
-- filings, FR/EP/WO 2016-2025, not found in Navigator). legacy_source
-- 'inpi_ai_patents_2026'. Every SIREN verified against the French company
-- registry (via Pappers) on 2026-11-29; all five are active (not ceased).
-- Descriptions are based on each company's registered business purpose and
-- its patent titles.
--
-- New organisations (5):
-- * MyScript      419963806  Nantes, created 1998. 65 AI filings (27 since 2022).
-- * ID4US         922076252  Saint-Martin-d'Heres, created 2022. 22 AI filings.
-- * Unissey       838971406  Paris, created 2018. 11 AI filings. (A 2023
--   liquidation notice under this name was retracted in March 2023.)
-- * KerQuest      802642157  Chindrieux (Savoie), created 2014. 8 AI filings.
--   No city row exists for Chindrieux, so city is left empty.
-- * Zhor Tech     808187280  Nancy, created 2014. 5 AI filings. Under a
--   court-approved recovery plan since 3 Sept 2024 (redressement judiciaire
--   opened 4 June 2024); still trading. Registered website baliston-health.com.
--
-- Existing organisation completed (1):
-- * Oso (slug 'oso', website oso-ai.com) had no legal entity. Its legal entity
--   is ORIKIO, SIREN 844900639 (Brest, created 2018; registry lists oso-ai.com).
--
-- Not added, checked against the registry:
-- * Already in Navigator under a brand name: Substrate HD = Volta Medical
--   (820967875), Digital for Mental Health = MyndBlue (810392308).
-- * Ceased or in liquidation: Datakalab (struck off 2025-12-30), Sispia
--   (ceased 2022-11-25), Eclypia (liquidation judiciaire opened 2026-01-13).
-- * Not start-ups: Avantix (created 1979), ECAT Egg-Chick Automated
--   Technologies (2006 industrial firm), Cynove (IT consultancy, 2000).
-- * Ambiguous registry match: Lysia (58 homonyms), Moduleus (no own entry).
-- =============================================================================

INSERT INTO organizations (id, name, slug, organization_type, description, website, status, country, legacy_source, created_at, updated_at)
VALUES
 (uuid_generate_v4(), 'MyScript', 'myscript', 'startup'::organization_type,
  'Develops handwriting and digital-ink recognition software. Its technology recognises handwritten text, mathematical symbols and mixed input, and reconstructs and generates ink strokes for digital documents. One of the most active French start-up filers of AI patents (65 filings at INPI, EPO and WIPO in 2016-2025).',
  'https://www.myscript.com', 'active'::organization_status, 'France', 'inpi_ai_patents_2026', NOW(), NOW()),
 (uuid_generate_v4(), 'ID4US', 'id4us', 'startup'::organization_type,
  'Designs biometric and information-security hardware. Its patents cover ultrasound capture and imaging devices and the processing of ultrasound images. 22 AI-classified patent filings since its creation in 2022.',
  'https://id4us.fr', 'active'::organization_status, 'France', 'inpi_ai_patents_2026', NOW(), NOW()),
 (uuid_generate_v4(), 'Unissey', 'unissey', 'startup'::organization_type,
  'Develops AI-based remote identity verification. Its patents cover facial biometrics: face comparison, liveness detection from video, and continuous learning for biometric neural networks.',
  'https://unissey.com', 'active'::organization_status, 'France', 'inpi_ai_patents_2026', NOW(), NOW()),
 (uuid_generate_v4(), 'KerQuest', 'kerquest', 'startup'::organization_type,
  'Develops technology for authenticating physical objects. Its patents cover authentication and integrity checks of material items, matching candidate images against reference images, and authentication from "glass" patterns using neural networks. Also designs robotised industrial machines for material functionalisation.',
  'https://kerquest.com', 'active'::organization_status, 'France', 'inpi_ai_patents_2026', NOW(), NOW()),
 (uuid_generate_v4(), 'Zhor Tech', 'zhor-tech', 'startup'::organization_type,
  'Develops electronic and software solutions based on motion sensors. Its patents cover biomechanical analysis, such as a cyclist''s pedalling technique and gait parameters, and the encoding of motion-sensor data.',
  'https://baliston-health.com', 'active'::organization_status, 'France', 'inpi_ai_patents_2026', NOW(), NOW())
ON CONFLICT (slug) DO NOTHING;

-- Cities (Chindrieux has no city row)
WITH c(org, city) AS (VALUES ('myscript','nantes'),('id4us','saint-martin-dheres'),('unissey','paris'),('zhor-tech','nancy'))
UPDATE organizations o SET city_id = COALESCE(o.city_id, ci.id), updated_at = NOW()
FROM c JOIN cities ci ON ci.slug = c.city
WHERE o.slug = c.org;

-- Sectors
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"org":"myscript","sec":"artificial-intelligence","p":true},{"org":"myscript","sec":"saas","p":false},
  {"org":"id4us","sec":"cybersecurity","p":true},{"org":"id4us","sec":"hardware","p":false},{"org":"id4us","sec":"deeptech","p":false},
  {"org":"unissey","sec":"cybersecurity","p":true},{"org":"unissey","sec":"artificial-intelligence","p":false},
  {"org":"kerquest","sec":"deeptech","p":true},{"org":"kerquest","sec":"artificial-intelligence","p":false},
  {"org":"zhor-tech","sec":"hardware","p":true},{"org":"zhor-tech","sec":"healthtech","p":false},{"org":"zhor-tech","sec":"artificial-intelligence","p":false}
]$json$) AS (org TEXT, sec TEXT, p BOOLEAN))
INSERT INTO organization_sectors (id, organization_id, sector_id, is_primary, created_at)
SELECT uuid_generate_v4(), o.id, sec.id, s.p, NOW()
FROM source s JOIN organizations o ON o.slug = s.org JOIN sectors sec ON sec.slug = s.sec
ON CONFLICT (organization_id, sector_id) DO NOTHING;

-- Legal entities (5 new + Oso)
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"org":"myscript","legal":"MyScript","siren":"419963806"},
  {"org":"id4us","legal":"ID4US","siren":"922076252"},
  {"org":"unissey","legal":"UNISSEY","siren":"838971406"},
  {"org":"kerquest","legal":"KerQuest","siren":"802642157"},
  {"org":"zhor-tech","legal":"ZHOR TECH","siren":"808187280"},
  {"org":"oso","legal":"ORIKIO","siren":"844900639"}
]$json$) AS (org TEXT, legal TEXT, siren TEXT))
INSERT INTO legal_entities (id, organization_id, legal_name, siren, country, is_primary, created_at, updated_at)
SELECT uuid_generate_v4(), o.id, s.legal, s.siren, 'France', TRUE, NOW(), NOW()
FROM source s JOIN organizations o ON o.slug = s.org
WHERE NOT EXISTS (SELECT 1 FROM legal_entities le WHERE le.siren = s.siren);

SELECT o.name, o.slug, o.status, le.siren, c.slug AS city,
       (SELECT COUNT(*) FROM organization_sectors os WHERE os.organization_id = o.id) AS sectors
FROM organizations o
LEFT JOIN legal_entities le ON le.organization_id = o.id
LEFT JOIN cities c ON c.id = o.city_id
WHERE o.slug IN ('myscript','id4us','unissey','kerquest','zhor-tech','oso')
ORDER BY o.name;
