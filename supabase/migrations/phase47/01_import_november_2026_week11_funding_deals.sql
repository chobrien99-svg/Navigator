-- =============================================================================
-- November 2026 Funding Deals Import — Week 11 (1 deal, announced Nov 12 2026)
-- =============================================================================
-- source_name 'funding_deals_november_2026_week11'. Amounts in millions, EUR.
--
-- * Blumana: new org. SIREN 982027153 verified against the official French
--   company registry (BLUMANA, Paris, created 2023-11-27; président Maxime
--   Dupuy, DG Alain Nguyen). €750K equity round led by SideAngels, part of
--   €1.2M total financing. RetailTech mapped to the e-commerce-retail sector.
--   New investors: Xavier Marvaldi, ESSEC Alumni Business Angels.
-- =============================================================================

CREATE EXTENSION IF NOT EXISTS "unaccent";

INSERT INTO organizations (id, name, slug, organization_type, description, website, status, country, legacy_source, created_at, updated_at)
VALUES (uuid_generate_v4(), 'Blumana', 'blumana', 'startup'::organization_type,
  'Develops Blu, an AI agent that helps brands understand consumer behavior and market trends by analyzing social media, customer reviews, videos, surveys, customer service records, and AI-conducted consumer interviews. The platform transforms this information into actionable recommendations for marketing, product development, and R&D teams.',
  'https://blumana.com/', 'active'::organization_status, 'France', 'funding_deals_november_2026_week11', NOW(), NOW())
ON CONFLICT (slug) DO NOTHING;

UPDATE organizations o SET city_id=COALESCE(o.city_id, c.id), updated_at=NOW()
FROM cities c WHERE c.slug='paris' AND o.slug='blumana';

INSERT INTO funding_rounds (id, organization_id, stage, amount_eur, currency_original, amount_original, announced_date, is_estimated, is_verified, source_name, notes, created_at)
SELECT uuid_generate_v4(), o.id, 'seed'::funding_stage, 0.75, 'EUR', 750000, '2026-11-12'::DATE, FALSE, FALSE, 'funding_deals_november_2026_week11',
  '€750K equity round led by SideAngels, within €1.2M total financing, to expand Blu, its AI consumer-intelligence platform combining public conversations (TikTok, Instagram, YouTube, Reddit, etc.) with internal customer data and AI-conducted interviews. Claims insights up to 10x faster at a quarter of the cost of traditional market research (company-reported). Customers include L''Oréal, Air France, BUT, Nutripure and Zadig & Voltaire. Funds video/multimodal analysis, automated recommendations and expansion across France and Europe. Investors: SideAngels (lead), Xavier Marvaldi, Paris Business Angels, ESSEC Alumni Business Angels, Sowefund, Campus Fund, Inovexus, business angels. Source: ESSEC Alumni Business Angels, SideAngels, Stratégies.',
  NOW()
FROM organizations o WHERE o.slug='blumana'
  AND NOT EXISTS (SELECT 1 FROM funding_rounds x WHERE x.organization_id=o.id AND x.source_name='funding_deals_november_2026_week11');

INSERT INTO organizations (id, name, slug, organization_type, status, country, legacy_source, created_at, updated_at) VALUES
  (uuid_generate_v4(), 'Xavier Marvaldi', 'xavier-marvaldi', 'investor'::organization_type, 'active'::organization_status, 'France', 'funding_deals_november_2026_week11', NOW(), NOW()),
  (uuid_generate_v4(), 'ESSEC Alumni Business Angels', 'essec-alumni-business-angels', 'investor'::organization_type, 'active'::organization_status, 'France', 'funding_deals_november_2026_week11', NOW(), NOW())
ON CONFLICT (slug) DO NOTHING;

WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"inv":"side-angels","name":"SideAngels","is_lead":true},
  {"inv":"xavier-marvaldi","name":"Xavier Marvaldi","is_lead":false},
  {"inv":"paris-business-angels","name":"Paris Business Angels","is_lead":false},
  {"inv":"essec-alumni-business-angels","name":"ESSEC Alumni Business Angels","is_lead":false},
  {"inv":"sowefund","name":"Sowefund","is_lead":false},
  {"inv":"campus-fund","name":"Campus Fund","is_lead":false},
  {"inv":"inovexus","name":"Inovexus","is_lead":false},
  {"inv":"business-angels","name":"Business Angels","is_lead":false}
]$json$) AS (inv TEXT, name TEXT, is_lead BOOLEAN))
INSERT INTO funding_round_investors (id, funding_round_id, investor_id, is_lead, investor_name, created_at)
SELECT uuid_generate_v4(), fr.id, i.id, s.is_lead, s.name, NOW()
FROM source s
JOIN organizations i ON i.slug=s.inv
JOIN organizations o ON o.slug='blumana'
JOIN funding_rounds fr ON fr.organization_id=o.id AND fr.source_name='funding_deals_november_2026_week11'
WHERE NOT EXISTS (SELECT 1 FROM funding_round_investors x WHERE x.funding_round_id=fr.id AND x.investor_id=i.id);

WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"sec":"artificial-intelligence","p":true},{"sec":"martech","p":false},{"sec":"e-commerce-retail","p":false},{"sec":"saas","p":false}
]$json$) AS (sec TEXT, p BOOLEAN))
INSERT INTO organization_sectors (id, organization_id, sector_id, is_primary, created_at)
SELECT uuid_generate_v4(), o.id, sec.id, s.p, NOW()
FROM source s JOIN organizations o ON o.slug='blumana' JOIN sectors sec ON sec.slug=s.sec
ON CONFLICT (organization_id, sector_id) DO NOTHING;

WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"full_name":"Maxime Dupuy","first_name":"Maxime","last_name":"Dupuy"},
  {"full_name":"Alain Nguyen","first_name":"Alain","last_name":"Nguyen"},
  {"full_name":"Paul Leveau","first_name":"Paul","last_name":"Leveau"}
]$json$) AS (full_name TEXT, first_name TEXT, last_name TEXT))
INSERT INTO people (id, full_name, slug, first_name, last_name, legacy_source, created_at)
SELECT uuid_generate_v4(), s.full_name, lower(regexp_replace(regexp_replace(unaccent(s.full_name), '[^a-zA-Z0-9\s-]', '', 'g'), '\s+', '-', 'g')), s.first_name, s.last_name, 'funding_deals_november_2026_week11', NOW()
FROM source s ON CONFLICT (slug) DO NOTHING;

INSERT INTO organization_people (id, organization_id, person_id, role, is_current, is_founder, created_at, updated_at)
SELECT uuid_generate_v4(), o.id, pp.id, 'Founder', TRUE, TRUE, NOW(), NOW()
FROM organizations o JOIN people pp ON pp.slug IN ('maxime-dupuy','alain-nguyen','paul-leveau')
WHERE o.slug='blumana'
  AND NOT EXISTS (SELECT 1 FROM organization_people x WHERE x.organization_id=o.id AND x.person_id=pp.id)
ON CONFLICT (organization_id, person_id, role) DO NOTHING;

INSERT INTO legal_entities (id, organization_id, legal_name, siren, country, is_primary, created_at, updated_at)
SELECT uuid_generate_v4(), o.id, 'BLUMANA', '982027153', 'France', TRUE, NOW(), NOW()
FROM organizations o WHERE o.slug='blumana'
  AND NOT EXISTS (SELECT 1 FROM legal_entities le WHERE le.siren='982027153');

SELECT 'Funding Rounds' AS entity, COUNT(*) AS count FROM funding_rounds WHERE source_name='funding_deals_november_2026_week11'
UNION ALL SELECT 'Investor Links', COUNT(*) FROM funding_round_investors fri JOIN funding_rounds fr ON fr.id=fri.funding_round_id WHERE fr.source_name='funding_deals_november_2026_week11'
UNION ALL SELECT 'Founder Links', COUNT(*) FROM organization_people op JOIN organizations o ON o.id=op.organization_id WHERE o.slug='blumana' AND op.is_founder
UNION ALL SELECT 'Sectors', COUNT(*) FROM organization_sectors os JOIN organizations o ON o.id=os.organization_id WHERE o.slug='blumana'
UNION ALL SELECT 'Legal Entities', COUNT(*) FROM legal_entities WHERE siren='982027153';
