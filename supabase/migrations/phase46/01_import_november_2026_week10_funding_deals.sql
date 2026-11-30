-- =============================================================================
-- November 2026 Funding Deals Import — Week 10 (8 deals, announced Nov 20–26 2026)
-- =============================================================================
-- source_name 'funding_deals_november_2026_week10'. Amounts in millions, EUR.
-- USD converted at 0.86 (rate used for other autumn-2026 USD rounds),
-- is_estimated TRUE.
--
-- New orgs: Ulys (New York; no French entity found in the registry; country
--   'USA' as for other US-HQ startups), Pepina, Melia, Scialytics.
-- Existing orgs: Atypique, Catalog, Circul'egg, Nimesis Technology — each gets
--   the new round plus missing SIREN/description/founders/sectors.
-- SIRENs verified against the official French company registry:
--   Atypique 894732346 = AGRIAGORA (brand ATYPIQUE, Lyon)
--   Pepina 910839539 = MBB (Angers; officers Victor Bureau, Antoine Michel,
--     Emmanuel Berson)
--   Circul'egg 883118408 (Janzé) — city corrected from Paris to Janzé
--   Melia 952579258 (Strasbourg)
--   Catalog 950871848 = CATALOG (Bordeaux); new round raised via Delaware
--     entity Catalog Solutions, Inc. (SEC Form D)
--   Nimesis Technology 508776010 (Mécleuves) — the 8-digit SIREN supplied
--     (50877601) was missing its last digit; city corrected from 'Grand'
--   Scialytics 989262084 (Strasbourg)
-- Circul'egg's round has no disclosed stage, so 'undisclosed' is used.
-- Scialytics' amount is undisclosed (amount_eur NULL).
-- Atypique and Catalog had only the placeholder 'other' sector; it is replaced.
-- =============================================================================

CREATE EXTENSION IF NOT EXISTS "unaccent";

-- Step 0: cities
INSERT INTO cities (id, name, slug, country, created_at, updated_at) VALUES
  (uuid_generate_v4(), 'Janzé', 'janze', 'France', NOW(), NOW()),
  (uuid_generate_v4(), 'Mécleuves', 'mecleuves', 'France', NOW(), NOW())
ON CONFLICT (slug) DO NOTHING;

-- Step 1: new organizations
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"name":"Ulys","slug":"ulys","country":"USA","website":"https://ulys.ai/","description":"Develops a conversational AI investment assistant that translates users' investment ideas into personalized portfolios of tokenized stocks, ETFs, gold, and cryptocurrencies. Users retain custody of their assets and approve proposed transactions before execution."},
  {"name":"Pepina","slug":"pepina","country":"France","website":"https://pepina.fr/","description":"Operates shared production facilities for artisans, makers, and creative entrepreneurs, providing access to professional equipment, workshops, kitchens, private studios, and coworking spaces. Its model enables small businesses to share the costs of premises and machinery rather than investing individually."},
  {"name":"Melia","slug":"melia","country":"France","website":"https://www.melia.green/","description":"Develops an industrial process for converting non-forest wood recovered from the maintenance of parks, gardens, and other green spaces into heating pellets for collective heating systems. Its technology provides an alternative to conventional forest-based biomass while valorizing locally available waste."},
  {"name":"Scialytics","slug":"scialytics","country":"France","website":"https://www.scialytics.io/","description":"Develops AI-powered software that analyzes video from minimally invasive surgical procedures to provide real-time assistance to surgeons and enable postoperative performance reviews. Its first application focuses on improving safety during gallbladder removal by helping surgical teams identify anatomical structures and perform critical safety checks."}
]$json$) AS (name TEXT, slug TEXT, country TEXT, website TEXT, description TEXT))
INSERT INTO organizations (id, name, slug, organization_type, description, website, status, country, legacy_source, created_at, updated_at)
SELECT uuid_generate_v4(), s.name, s.slug, 'startup'::organization_type, s.description, s.website, 'active'::organization_status, s.country, 'funding_deals_november_2026_week10', NOW(), NOW()
FROM source s ON CONFLICT (slug) DO NOTHING;

-- Step 1a: refresh existing orgs (descriptions in English, websites)
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"slug":"atypique","website":"https://atypique.eco/","description":"Operates a B2B distribution business that purchases surplus and cosmetically imperfect fruits and vegetables directly from French farmers and supplies institutional and commercial catering customers. Its model reduces agricultural waste while generating additional revenue for producers."},
  {"slug":"catalog","website":"https://www.gocatalog.ai/","description":"Develops AI agents that automate commercial and operational workflows for B2B businesses, particularly manufacturers, distributors, and mid-sized enterprises. Its software processes customer orders, quotations, and requests; integrates with existing enterprise systems; and automates tasks such as matching supplier order acknowledgments to purchase orders."},
  {"slug":"circulegg","website":"https://circulegg.fr/","description":"Develops an industrial process that transforms discarded eggshells from food-processing plants into high-value ingredients. Its Reggenerate product uses eggshell membranes for nutritional supplements, cosmetics, and pet food, while Carbio converts the remaining shells into bio-based calcium carbonate for paints, plastics, and construction materials."},
  {"slug":"nimesis-technology","website":"https://nimesis.com/","description":"Designs and manufactures intelligent actuators and mechanical devices using shape-memory alloys. Its lightweight components enable critical operations aboard satellites and launch vehicles, including solar panel and antenna deployment, structural separation, and locking mechanisms. The company has developed its own proprietary alloy, CN250X."}
]$json$) AS (slug TEXT, website TEXT, description TEXT))
UPDATE organizations o SET description=s.description, website=s.website, updated_at=NOW()
FROM source s WHERE o.slug=s.slug;

-- Step 1b: cities (Circul'egg and Nimesis held wrong cities, so overwrite those)
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"slug":"ulys","city":"new-york"},{"slug":"pepina","city":"angers"},{"slug":"melia","city":"strasbourg"},
  {"slug":"scialytics","city":"strasbourg"},{"slug":"atypique","city":"lyon"},{"slug":"catalog","city":"bordeaux"}
]$json$) AS (slug TEXT, city TEXT))
UPDATE organizations o SET city_id=COALESCE(o.city_id, c.id), updated_at=NOW()
FROM source s JOIN cities c ON c.slug=s.city WHERE o.slug=s.slug;

UPDATE organizations o SET city_id=c.id, updated_at=NOW() FROM cities c WHERE c.slug='janze' AND o.slug='circulegg';
UPDATE organizations o SET city_id=c.id, updated_at=NOW() FROM cities c WHERE c.slug='mecleuves' AND o.slug='nimesis-technology';

-- Step 2: funding rounds
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"slug":"ulys","stage":"seed","amount_eur":3.44,"cur":"USD","amount_original":4000000,"d":"2026-11-25","est":true,"notes":"$4M additional financing (≈€3.44M at 0.86) after the Nov 10 App Store launch of its AI investing app (tokenized stocks, ETFs, gold, crypto; self-custody, user-approved transactions). Press release headline reports $17M total funding to date. 12 employees; funds mainly marketing and AI model training. Available in 30+ countries. Co-founder Hugo Renaudin previously founded LGO (acquired by Voyager Digital, 2020) and P00LS (later acquired by Ulys). Investors: Streamlined Ventures, Tom Lee, BitMine, XBTO Ventures. Source: The Block (press release), Tech Funding News."},
  {"slug":"atypique","stage":"series_a","amount_eur":3.7,"cur":"EUR","amount_original":3700000,"d":"2026-11-23","est":false,"notes":"€3.7M to expand its distribution network for surplus/imperfect produce to the catering industry. Plans five regional logistics hubs by 2031 (alongside Paris, Lyon, Marseille), progressive insourcing of logistics, supply-chain tech, and expansion into dairy (2027) and frozen foods (2029). 35 employees, ~150 suppliers, ~800 professional customers/month incl. Sodexo, Compass Group, Newrest; 11,000+ tonnes of produce rescued (company-reported). Investors: Banque des Territoires, Impactivist, 50 Partners Impact. Source: RESTO-Today."},
  {"slug":"pepina","stage":"seed","amount_eur":1.4,"cur":"EUR","amount_original":1400000,"d":"2026-11-20","est":false,"notes":"€1.4M equity within a €2.2M financing package (the remainder's nature is not specified) to expand its network of shared workshops for artisans. Flagship 1,600 m² Angers site hosts ~70 entrepreneurs across 43 trades; occupancy reportedly 85–95%. Plans ten new sites in five years (second in 2027), prioritizing Pays de la Loire, Brittany and Centre-Val de Loire; the package funds the first three. Investors: Mint, miléun Capital, François Chollet, Dominique Herrou, business angels. Source: Pepina (LinkedIn), Angers Villactu."},
  {"slug":"circulegg","stage":"undisclosed","amount_eur":2.0,"cur":"EUR","amount_original":2000000,"d":"2026-11-24","est":false,"notes":"~€2M secured from existing investors and industrial customers as part of a €2.5M raise; a further €500K is being sought via Sowefund crowdfunding. Round stage not disclosed. Industrial facility in Janzé; >€1M revenue over 18 months and 100+ customers. Plans to raise annual capacity from 3,000 to 5,000 tonnes of eggshells, reach factory-level profitability by end-2027, hire commercial staff and expand internationally. Investors: Asterion Ventures, MTF, Unikalo, Durieu. Source: Maddyness."},
  {"slug":"melia","stage":"series_a","amount_eur":4.5,"cur":"EUR","amount_original":4500000,"d":"2026-11-26","est":false,"notes":"More than €4.5M to accelerate industrial deployment of its process turning green waste into heating pellets. First plant inaugurated in Hirsingue (Nov 2025); aims for 8x production capacity in three years, ~10 projects in France and neighboring countries, 40 direct/indirect jobs, and renewable heat for the equivalent of 50,000+ households. Follows a separate €1.8M round (Feb 2025). Investors: Les Saules, 50 Partners, Bpifrance. Source: CFNEWS."},
  {"slug":"catalog","stage":"growth","amount_eur":0.99,"cur":"USD","amount_original":1156000,"d":"2026-11-23","est":true,"notes":"$1.156M (≈€0.99M at 0.86) in securities sold to three investors via its Delaware entity Catalog Solutions, Inc., per an SEC Form D (Rule 506(b)); offering reported fully sold. No round designation, investors or use of funds disclosed. Follows a $3.2M raise in March 2024. Product has expanded into AI agents automating customer orders, supplier communications and order-acknowledgment reconciliation (Supply agents). Investors: undisclosed. Source: SEC EDGAR."},
  {"slug":"nimesis-technology","stage":"pre_seed","amount_eur":0.55,"cur":"EUR","amount_original":550000,"d":"2026-11-20","est":false,"notes":"€550,000 from business angel networks to increase manufacturing capacity, develop new space-qualified shape-memory-alloy actuators, recruit R&D engineers and strengthen international sales. €1.1M revenue in 2025; 18 employees. A second €500,000 equity tranche opened on Reforge France (Nov 23 2026 – Jan 31 2027). Previously received €2.279M France 2030 financing and a €1.69M EIC Accelerator grant (not part of this deal). Investors: YEAST, BADGE, Aerospace Angels, Alsace Business Angels, Défense Angels, business angels. Source: BADGE, Le Journal des Entreprises."},
  {"slug":"scialytics","stage":"seed","amount_eur":null,"cur":"EUR","amount_original":null,"d":"2026-11-24","est":false,"notes":"Undisclosed seed round led by Cosmo (Cosmo N.V.), which acquires a 23% stake. Funds hiring in engineering, clinical development and regulatory affairs, and preparation for European and US approvals. IHU Strasbourg completed an initial human safety study of a prototype licensed to Scialytics; its devices are still in development and not available for clinical use. Investors: Cosmo N.V. (lead), Vento. Source: Cosmo."}
]$json$) AS (slug TEXT, stage TEXT, amount_eur NUMERIC, cur TEXT, amount_original NUMERIC, d TEXT, est BOOLEAN, notes TEXT))
INSERT INTO funding_rounds (id, organization_id, stage, amount_eur, currency_original, amount_original, announced_date, is_estimated, is_verified, source_name, notes, created_at)
SELECT uuid_generate_v4(), o.id, s.stage::funding_stage, s.amount_eur, s.cur, s.amount_original, s.d::DATE,
  s.est, FALSE, 'funding_deals_november_2026_week10', s.notes, NOW()
FROM source s JOIN organizations o ON o.slug=s.slug
WHERE NOT EXISTS (SELECT 1 FROM funding_rounds x WHERE x.organization_id=o.id AND x.source_name='funding_deals_november_2026_week10');

-- Step 3a: new investors
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"name":"Streamlined Ventures","slug":"streamlined-ventures","type":"investor","country":"USA"},
  {"name":"Tom Lee","slug":"tom-lee","type":"investor","country":"USA"},
  {"name":"BitMine","slug":"bitmine","type":"investor","country":"USA"},
  {"name":"XBTO Ventures","slug":"xbto-ventures","type":"investor","country":"USA"},
  {"name":"50 Partners Impact","slug":"50-partners-impact","type":"investor","country":"France"},
  {"name":"Mint","slug":"mint","type":"investor","country":"France"},
  {"name":"miléun Capital","slug":"mileun-capital","type":"investor","country":"France"},
  {"name":"François Chollet","slug":"francois-chollet","type":"investor","country":"France"},
  {"name":"Dominique Herrou","slug":"dominique-herrou","type":"investor","country":"France"},
  {"name":"MTF","slug":"mtf","type":"investor","country":"France"},
  {"name":"Unikalo","slug":"unikalo","type":"corporate","country":"France"},
  {"name":"Durieu","slug":"durieu","type":"corporate","country":"France"},
  {"name":"Les Saules","slug":"les-saules","type":"investor","country":"France"},
  {"name":"Cosmo N.V.","slug":"cosmo-nv","type":"corporate","country":"Ireland"}
]$json$) AS (name TEXT, slug TEXT, type TEXT, country TEXT))
INSERT INTO organizations (id, name, slug, organization_type, status, country, legacy_source, created_at, updated_at)
SELECT uuid_generate_v4(), s.name, s.slug, s.type::organization_type, 'active'::organization_status, s.country, 'funding_deals_november_2026_week10', NOW(), NOW()
FROM source s ON CONFLICT (slug) DO NOTHING;

-- Step 3b: investor links
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"slug":"ulys","inv":"streamlined-ventures","name":"Streamlined Ventures","is_lead":false},
  {"slug":"ulys","inv":"tom-lee","name":"Tom Lee","is_lead":false},
  {"slug":"ulys","inv":"bitmine","name":"BitMine","is_lead":false},
  {"slug":"ulys","inv":"xbto-ventures","name":"XBTO Ventures","is_lead":false},
  {"slug":"atypique","inv":"banque-des-territoires","name":"Banque des Territoires","is_lead":false},
  {"slug":"atypique","inv":"impactivist","name":"Impactivist","is_lead":false},
  {"slug":"atypique","inv":"50-partners-impact","name":"50 Partners Impact","is_lead":false},
  {"slug":"pepina","inv":"mint","name":"Mint","is_lead":false},
  {"slug":"pepina","inv":"mileun-capital","name":"miléun Capital","is_lead":false},
  {"slug":"pepina","inv":"francois-chollet","name":"François Chollet","is_lead":false},
  {"slug":"pepina","inv":"dominique-herrou","name":"Dominique Herrou","is_lead":false},
  {"slug":"pepina","inv":"business-angels","name":"Business Angels","is_lead":false},
  {"slug":"circulegg","inv":"asterion-ventures","name":"Asterion Ventures","is_lead":false},
  {"slug":"circulegg","inv":"mtf","name":"MTF","is_lead":false},
  {"slug":"circulegg","inv":"unikalo","name":"Unikalo","is_lead":false},
  {"slug":"circulegg","inv":"durieu","name":"Durieu","is_lead":false},
  {"slug":"melia","inv":"les-saules","name":"Les Saules","is_lead":false},
  {"slug":"melia","inv":"50-partners","name":"50 Partners","is_lead":false},
  {"slug":"melia","inv":"bpifrance","name":"Bpifrance","is_lead":false},
  {"slug":"nimesis-technology","inv":"yeast","name":"YEAST","is_lead":false},
  {"slug":"nimesis-technology","inv":"business-angels-des-grandes-ecoles","name":"Business Angels des Grandes Écoles (BADGE)","is_lead":false},
  {"slug":"nimesis-technology","inv":"aerospace-angels","name":"Aerospace Angels","is_lead":false},
  {"slug":"nimesis-technology","inv":"alsace-business-angels","name":"Alsace Business Angels","is_lead":false},
  {"slug":"nimesis-technology","inv":"defense-angels","name":"Défense Angels","is_lead":false},
  {"slug":"nimesis-technology","inv":"business-angels","name":"Business Angels","is_lead":false},
  {"slug":"scialytics","inv":"cosmo-nv","name":"Cosmo N.V.","is_lead":true},
  {"slug":"scialytics","inv":"vento","name":"Vento","is_lead":false}
]$json$) AS (slug TEXT, inv TEXT, name TEXT, is_lead BOOLEAN))
INSERT INTO funding_round_investors (id, funding_round_id, investor_id, is_lead, investor_name, created_at)
SELECT uuid_generate_v4(), fr.id, i.id, s.is_lead, s.name, NOW()
FROM source s
JOIN organizations o ON o.slug=s.slug
JOIN organizations i ON i.slug=s.inv
JOIN funding_rounds fr ON fr.organization_id=o.id AND fr.source_name='funding_deals_november_2026_week10'
WHERE NOT EXISTS (SELECT 1 FROM funding_round_investors x WHERE x.funding_round_id=fr.id AND x.investor_id=i.id);

-- Step 4: sectors — drop the placeholder 'other' on Atypique and Catalog first
DELETE FROM organization_sectors os USING organizations o, sectors s
WHERE os.organization_id=o.id AND os.sector_id=s.id AND s.slug='other' AND o.slug IN ('atypique','catalog');

WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"org":"ulys","sec":"fintech"},{"org":"ulys","sec":"artificial-intelligence"},{"org":"ulys","sec":"blockchain"},{"org":"ulys","sec":"web3"},
  {"org":"atypique","sec":"foodtech"},{"org":"atypique","sec":"agritech"},
  {"org":"pepina","sec":"proptech"},
  {"org":"circulegg","sec":"cleantech"},{"org":"circulegg","sec":"biotech"},{"org":"circulegg","sec":"agritech"},
  {"org":"melia","sec":"cleantech"},{"org":"melia","sec":"climatetech"},
  {"org":"catalog","sec":"artificial-intelligence"},{"org":"catalog","sec":"saas"},
  {"org":"nimesis-technology","sec":"spacetech-aerospace"},{"org":"nimesis-technology","sec":"deeptech"},{"org":"nimesis-technology","sec":"defensetech"},{"org":"nimesis-technology","sec":"hardware"},
  {"org":"scialytics","sec":"artificial-intelligence"},{"org":"scialytics","sec":"medtech"},{"org":"scialytics","sec":"healthtech"},{"org":"scialytics","sec":"deeptech"}
]$json$) AS (org TEXT, sec TEXT))
INSERT INTO organization_sectors (id, organization_id, sector_id, is_primary, created_at)
SELECT uuid_generate_v4(), o.id, sec.id, FALSE, NOW()
FROM source s JOIN organizations o ON o.slug=s.org JOIN sectors sec ON sec.slug=s.sec
ON CONFLICT (organization_id, sector_id) DO NOTHING;

-- primary sector where an org has none
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"org":"ulys","sec":"fintech"},{"org":"atypique","sec":"foodtech"},{"org":"pepina","sec":"proptech"},
  {"org":"circulegg","sec":"cleantech"},{"org":"melia","sec":"cleantech"},{"org":"catalog","sec":"artificial-intelligence"},
  {"org":"nimesis-technology","sec":"spacetech-aerospace"},{"org":"scialytics","sec":"artificial-intelligence"}
]$json$) AS (org TEXT, sec TEXT))
UPDATE organization_sectors os SET is_primary=TRUE
FROM source s JOIN organizations o ON o.slug=s.org JOIN sectors sec ON sec.slug=s.sec
WHERE os.organization_id=o.id AND os.sector_id=sec.id
  AND NOT EXISTS (SELECT 1 FROM organization_sectors x WHERE x.organization_id=o.id AND x.is_primary=TRUE);

-- Step 5: people
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"full_name":"Gaspard de Dreuzy","first_name":"Gaspard","last_name":"de Dreuzy"},
  {"full_name":"Hugo Renaudin","first_name":"Hugo","last_name":"Renaudin"},
  {"full_name":"Dylan Bourgeois","first_name":"Dylan","last_name":"Bourgeois"},
  {"full_name":"Simon Charmette","first_name":"Simon","last_name":"Charmette"},
  {"full_name":"Thibault Kibler","first_name":"Thibault","last_name":"Kibler"},
  {"full_name":"Antoine Michel","first_name":"Antoine","last_name":"Michel"},
  {"full_name":"Emmanuel Berson","first_name":"Emmanuel","last_name":"Berson"},
  {"full_name":"Victor Bureau","first_name":"Victor","last_name":"Bureau"},
  {"full_name":"Justine Lecallier","first_name":"Justine","last_name":"Lecallier"},
  {"full_name":"Samuel Olivier","first_name":"Samuel","last_name":"Olivier"},
  {"full_name":"Matthias Najjar","first_name":"Matthias","last_name":"Najjar"},
  {"full_name":"Lucas Lindecker","first_name":"Lucas","last_name":"Lindecker"},
  {"full_name":"Aurélien Walter","first_name":"Aurélien","last_name":"Walter"},
  {"full_name":"Julien Bellemare","first_name":"Julien","last_name":"Bellemare"},
  {"full_name":"Maxime Poitevineau-Millin","first_name":"Maxime","last_name":"Poitevineau-Millin"},
  {"full_name":"Deepak Alapatt","first_name":"Deepak","last_name":"Alapatt"},
  {"full_name":"Pietro Mascagni","first_name":"Pietro","last_name":"Mascagni"},
  {"full_name":"Nicolas Padoy","first_name":"Nicolas","last_name":"Padoy"}
]$json$) AS (full_name TEXT, first_name TEXT, last_name TEXT))
INSERT INTO people (id, full_name, slug, first_name, last_name, legacy_source, created_at)
SELECT uuid_generate_v4(), s.full_name, lower(regexp_replace(regexp_replace(unaccent(s.full_name), '[^a-zA-Z0-9\s-]', '', 'g'), '\s+', '-', 'g')), s.first_name, s.last_name, 'funding_deals_november_2026_week10', NOW()
FROM source s ON CONFLICT (slug) DO NOTHING;

-- Step 6: founder links
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"org":"ulys","p":"gaspard-de-dreuzy"},{"org":"ulys","p":"hugo-renaudin"},{"org":"ulys","p":"dylan-bourgeois"},
  {"org":"atypique","p":"simon-charmette"},{"org":"atypique","p":"thibault-kibler"},
  {"org":"pepina","p":"antoine-michel"},{"org":"pepina","p":"emmanuel-berson"},{"org":"pepina","p":"victor-bureau"},
  {"org":"circulegg","p":"yacine-kabeche"},{"org":"circulegg","p":"justine-lecallier"},{"org":"circulegg","p":"samuel-olivier"},
  {"org":"melia","p":"matthias-najjar"},{"org":"melia","p":"lucas-lindecker"},{"org":"melia","p":"aurelien-walter"},
  {"org":"catalog","p":"julien-bellemare"},{"org":"catalog","p":"maxime-poitevineau-millin"},
  {"org":"nimesis-technology","p":"alain-hautcoeur"},
  {"org":"scialytics","p":"deepak-alapatt"},{"org":"scialytics","p":"pietro-mascagni"},{"org":"scialytics","p":"nicolas-padoy"}
]$json$) AS (org TEXT, p TEXT))
INSERT INTO organization_people (id, organization_id, person_id, role, is_current, is_founder, created_at, updated_at)
SELECT uuid_generate_v4(), o.id, pp.id, 'Founder', TRUE, TRUE, NOW(), NOW()
FROM source s JOIN organizations o ON o.slug=s.org JOIN people pp ON pp.slug=s.p
WHERE NOT EXISTS (SELECT 1 FROM organization_people x WHERE x.organization_id=o.id AND x.person_id=pp.id)
ON CONFLICT (organization_id, person_id, role) DO NOTHING;

-- Step 7: legal entities (Circul'egg and Nimesis already hold theirs)
WITH source AS (SELECT * FROM json_populate_recordset(NULL::record, $json$[
  {"org":"atypique","legal":"AGRIAGORA","siren":"894732346"},
  {"org":"pepina","legal":"MBB","siren":"910839539"},
  {"org":"melia","legal":"MELIA","siren":"952579258"},
  {"org":"catalog","legal":"CATALOG","siren":"950871848"},
  {"org":"scialytics","legal":"SCIALYTICS","siren":"989262084"}
]$json$) AS (org TEXT, legal TEXT, siren TEXT))
INSERT INTO legal_entities (id, organization_id, legal_name, siren, country, is_primary, created_at, updated_at)
SELECT uuid_generate_v4(), o.id, s.legal, s.siren, 'France', NOT EXISTS (SELECT 1 FROM legal_entities le2 WHERE le2.organization_id=o.id), NOW(), NOW()
FROM source s JOIN organizations o ON o.slug=s.org
WHERE NOT EXISTS (SELECT 1 FROM legal_entities le WHERE le.siren=s.siren);

-- Verification
SELECT 'Funding Rounds' AS entity, COUNT(*) AS count FROM funding_rounds WHERE source_name='funding_deals_november_2026_week10'
UNION ALL SELECT 'Investor Links', COUNT(*) FROM funding_round_investors fri JOIN funding_rounds fr ON fr.id=fri.funding_round_id WHERE fr.source_name='funding_deals_november_2026_week10'
UNION ALL SELECT 'Founder Links', COUNT(*) FROM organization_people op JOIN organizations o ON o.id=op.organization_id WHERE o.slug IN ('ulys','atypique','pepina','circulegg','melia','catalog','nimesis-technology','scialytics') AND op.is_founder
UNION ALL SELECT 'Legal Entities', COUNT(*) FROM legal_entities WHERE siren IN ('894732346','910839539','883118408','952579258','950871848','508776010','989262084');
