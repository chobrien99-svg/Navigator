-- =============================================================================
-- Phase 46 · Fix start-up SIREN links found by the "Adopt AI by the Record"
--            procurement check
-- =============================================================================
-- Context: matching public-procurement records (DECP) to Navigator start-ups by
-- SIREN showed 104 start-ups whose SIREN appears under another company's name.
-- Each was checked against the French company register via Pappers on
-- 2026-12-02 (results: reports/adopt_ai_by_the_record/research/
-- startup_definition/verification/batch{1,2,3}.json). Links confirmed as the
-- start-up's own company (48) and unclear cases (5) are left unchanged.
--
-- 1. SIREN belongs to another company (the buyer, or an unrelated business):
--    the SIREN is cleared on the start-up's legal entity (row kept, so the
--    legal name survives) and verification_status records why.
-- 2. Two start-ups get their own SIREN from the register (both absorbed in 2021).
-- 3. Start-ups whose own company has since been bought: status -> 'acquired'.
--    Acquisition years are kept in the report repo
--    (reports/adopt_ai_by_the_record/data/navigator/acquired_startups.csv).
-- 4. Established businesses recorded as start-ups: type -> 'corporate'.
--
-- Every statement matches on SIREN AND current organisation name, so it does
-- nothing if a record has already changed.
-- =============================================================================

BEGIN;

-- 1. Clear SIRENs that belong to another company ------------------------------
WITH wrong(siren, org, reason) AS (VALUES
  -- buyer's / pre-existing company's SIREN
  ('410218010','TalentSoft','siren is Cegid (buyer)'),
  ('572075836','Indatechs','siren is Chauvin Arnoux (1957)'),
  ('350093704','CoWork.io','siren is Videlio (absorbed CoWork.io 2021)'),
  ('449472240','Meteo Protect','siren is Cooper Gay (insurance broker)'),
  ('497513168','Mazeberry','siren is Easyence, ex-Ysance'),
  ('632012100','Atelier Cologne','siren is L''Oreal SA'),
  ('833672413','Comiteo','siren is Bimpli (Natixis Intertitres vehicle)'),
  ('855200507','Truckfly','siren is Manufacture Francaise des Pneumatiques Michelin'),
  ('419632286','MadeForMed','siren is Claranet'),
  ('309174589','KIWATCH','siren is Scutum France (1977)'),
  ('420738577','ARIONEO','siren is LIM France (absorbed Arioneo 2021)'),
  -- unrelated company
  ('431809722','Locster','siren is Targa Telematics France, unrelated'),
  ('504766080','Seemage','siren is Vianeo, unrelated'),
  ('444724462','Magnisense','siren is Cognix Systems, unrelated'),
  ('804620359','Interima','siren is Goshaba, unrelated'),
  ('431303775','Keria (formerly Cézam)','siren is Ionos SARL, unrelated'),
  ('800532822','BuyCo​','siren is Solar Cloth System, unrelated'),
  ('851020560','AwoX','siren is Laboratoire Astelia, unrelated'),
  ('410407456','Probeautic institut','siren is Beaute et Parfums, cosmetics wholesaler (1996)')
)
UPDATE legal_entities le
SET siren = NULL, siret = NULL,
    verification_status = 'siren_removed: ' || w.reason || ' (Pappers check 2026-12-02)',
    updated_at = now()
FROM wrong w, organizations o
WHERE le.organization_id = o.id AND le.siren = w.siren AND o.name = w.org;

-- 2. Own SIRENs from the register ---------------------------------------------
INSERT INTO legal_entities (organization_id, legal_name, siren, country, is_primary, verification_status)
SELECT o.id, v.legal, v.siren, 'FR', false, 'verified_pappers_2026-12-02: absorbed 2021'
FROM (VALUES ('CoWork.io','COWORK.IO','848919924'),
             ('ARIONEO','ARIONEO','807658398')) v(org, legal, siren)
JOIN organizations o ON o.name = v.org AND o.organization_type = 'startup'
WHERE NOT EXISTS (SELECT 1 FROM legal_entities le WHERE le.siren = v.siren);

-- 3. Start-ups since acquired -------------------------------------------------
WITH acq(siren, org) AS (VALUES
  ('803476761','Deeplink Medical'), ('401762869','Novatris'), ('501106520','Purepeople'),
  ('804492726','Eqinov'), ('499907244','Vodeclic'), ('514567296','Orthodidacte'),
  ('423318971','Mondeca'), ('514061738','Kinaxia'), ('838175982','Plum Energie'),
  ('791605504','Wemanity'), ('452972649','LEOSPHERE'), ('453942948','digitick'),
  ('482218294','ALSACHIM'), ('520769225','ARIADNEXT'), ('790020606','TravelCar'),
  ('453023681','NETHEOS'), ('810418798','Atmotrack'), ('432554996','Laboratoires Cyclopharma SA'),
  ('479750960','ASCAUDIT GROUPE'), ('448390294','Universal Connect'), ('812853919','In Sun We Trust'),
  ('813043692','Andjaro'), ('477555718','Thomson Video Networks'), ('528117401','Neo-nomade'),
  ('509568416','Vade Secure'), ('523455566','Wisembly'), ('752810689','DEJAMOBILE'),
  ('805269271','HalioDx'), ('810794610','Expensya'),
  ('848919924','CoWork.io'), ('807658398','ARIONEO')
)
UPDATE organizations o SET status = 'acquired', updated_at = now()
FROM acq a, legal_entities le
WHERE le.organization_id = o.id AND le.siren = a.siren AND o.name = a.org
  AND o.organization_type = 'startup' AND o.status <> 'acquired';

-- 4. Established businesses recorded as start-ups ------------------------------
WITH corp(siren, org) AS (VALUES
  ('404162323','Acorus'),            -- construction, 1996, 1,000-1,999 staff
  ('491011698','LIBRICIEL SCOP SA'), -- cooperative (SCOP), 2006
  ('495191280','AMOES'),             -- cooperative (SCOP), 2007
  ('433428018','Advens'),            -- cybersecurity, 2000, 250-499 staff
  ('401612080','Arcade Cycle'),      -- bicycle maker, 1995
  ('423810324','Fitnessboutique'),   -- e-retailer, 1999 (N4Brands)
  ('821450749','La Maison Bleue'),   -- nursery chain (ETI)
  ('378888085','Celec France'),      -- electronics SME, 1990
  ('435198627','DSO Interactive'),   -- debt collection ETI, 2001 (iQera)
  ('810879551','Bertin IT')          -- spin-off of Bertin Technologies (large group)
)
UPDATE organizations o SET organization_type = 'corporate', updated_at = now()
FROM corp c, legal_entities le
WHERE le.organization_id = o.id AND le.siren = c.siren AND o.name = c.org
  AND o.organization_type = 'startup';

COMMIT;
