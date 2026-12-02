"""Parent-group rules. Each rule: (parent, regex on normalised name, basis). First match wins."""
import re, unicodedata


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode()
    s = re.sub(r"[^A-Za-z0-9]+", ' ', s.upper())
    return re.sub(r'\s+', ' ', s).strip()


R = [
    # INPI 2025 top 50 (names as in the ranking)
    ('STELLANTIS', r'^STELLANTIS|^PSA AUTOMOBILES|^PEUGEOT|^AUTOMOBILES (PEUGEOT|CITROEN)|^FCA (US|ITALY)|^FIAT CHRYSLER|^OPEL', 'Stellantis group: PSA, Peugeot, Citroen, FCA and Opel entities'),
    ('SAFRAN', r'^SAFRAN|^MORPHO$|^MORPHO S|^SNECMA|^TURBOMECA|^MESSIER', 'Safran subsidiaries; Morpho and Safran Identity & Security filed while owned by Safran (sold to Idemia 2017)'),
    ('RENAULT GROUP', r'^RENAULT|^AMPERE S ?A ?S$', 'Renault entities; Ampere is Renault Group EV unit'),
    ("L'OREAL", r'^L ?OREAL|^OREAL$', "L'Oreal, incl. INPI abbreviation OREAL"),
    ('CEA', r'COMMISSARIAT\b.*ENERGIE ATOMIQUE|^CEA$', 'CEA full and abbreviated names'),
    ('VALEO', r'^VALEO', 'Valeo subsidiaries'),
    ('CNRS', r'^CENTRE NAT\w* (DE LA )?RECH\w* SCIENT|^CNRS', 'CNRS full and abbreviated names'),
    ('AIRBUS', r'^AIRBUS', 'Airbus subsidiaries'),
    ('ORANGE', r'^ORANGE( SA)?$|^FRANCE TELECOM', 'Orange, ex-France Telecom'),
    ('THALES', r'^THALES\b|^GEMALTO', 'Thales subsidiaries; Gemalto acquired by Thales 2019 (now Thales DIS)'),
    ('STMICROELECTRONICS', r'^STMICROELECTRONICS|^ST MICROELECTRONICS', 'STMicroelectronics sites (French and Italian entities)'),
    ('MICHELIN', r'MICHELIN', 'Michelin entities'),
    ('AIR LIQUIDE', r'AIR LIQUIDE', 'Air Liquide entities'),
    ('SEB', r'^SEB\b', 'Groupe SEB'),
    ('SAINT-GOBAIN', r'SAINT GOBAIN', 'Saint-Gobain entities'),
    ('IFP ENERGIES NOUVELLES', r'^IFP ENERGIES|^INST\w* FRANCAIS DU PETROLE', 'IFPEN, incl. INPI abbreviation "IFP ENERGIES NOW"'),
    ('ARKEMA', r'ARKEMA|^COATEX\b|^BOSTIK\b', 'Arkema entities, incl. subsidiaries Coatex and Bostik (added 2 Dec 2026)'),
    ('FORVIA', r'^FAURECIA|^FORVIA', 'Forvia, ex-Faurecia'),
    ('TOTALENERGIES', r'^TOTAL(ENERGIES)?\b|^SAFT\b|^HUTCHINSON\b', 'TotalEnergies, ex-Total, incl. subsidiaries Saft and Hutchinson (added 2 Dec 2026)'),
    ('SIDEL', r'^SIDEL', 'Sidel'),
    ('SCHAEFFLER', r'SCHAEFFLER|VITESCO', 'Schaeffler entities, incl. Vitesco Technologies, merged into Schaeffler in October 2024 (added 2 Dec 2026)'),
    ('EDF', r'^ELECTRICITE DE FRANCE|^EDF\b', 'EDF'),
    ('GTT', r'GAZTRANSPORT', 'Gaztransport et Technigaz'),
    ('INGENICO', r'^INGENICO|^BANKS AND ACQUIRERS', 'Ingenico entities; Banks and Acquirers International Holding is the Ingenico entity that files at INPI (INPI ranks it as Ingenico)'),
    ('SOITEC', r'SOITEC', 'Soitec'),
    ('ACC', r'AUTOMOTIVE CELLS', 'Automotive Cells Company'),
    ('IDEMIA', r'^IDEMIA', 'Idemia entities'),
    ('CEVA SANTE ANIMALE', r'^CEVA SANTE', 'Ceva'),
    ('CHU BORDEAUX', r'CENTRE HOSPITALIER UNIV\w* (DE )?BORDEAUX', 'CHU Bordeaux (kept apart from the university)'),
    ('INSTITUT POLYTECHNIQUE DE BORDEAUX', r'^INST\w* POLYTECHNIQUE (DE )?BORDEAUX', 'Bordeaux INP'),
    ('UNIVERSITE GRENOBLE ALPES', r'GRENOBLE ALPES', 'UGA name variants'),
    ('SAGEMCOM', r'^SAGEMCOM', 'Sagemcom entities'),
    ('INSERM', r'^INST\w* NAT\w* (DE LA )?SANTE|^INSERM', 'Inserm full and abbreviated names'),
    ('BOSCH', r'BOSCH', 'Bosch entities'),
    ('DECATHLON', r'DECATHLON', 'Decathlon'),
    ('CONTINENTAL', r'^CONTINENTAL\b', 'Continental entities (French and German)'),
    ('SKF', r'\bSKF\b', 'SKF'),
    ('UNIVERSITE DE BORDEAUX', r'^UNIV\w* (DE )?BORDEAUX$|^UNIV\w* (DE )?BORDEAUX ', 'University of Bordeaux'),
    ('SUEZ', r'^SUEZ\b', 'Suez entities'),
    ('UNIVERSITE CLAUDE BERNARD LYON 1', r'CLAUDE BERNARD', 'UCBL'),
    ('SOMFY', r'SOMFY', 'Somfy'),
    ('LVMH', r'^LVMH|LOUIS VUITTON|CHRISTIAN DIOR|^GUERLAIN\b|^HUBLOT\b|^PARFUMS GIVENCHY|^GIVENCHY\b|^BVLGARI|^BULGARI\b|^TAG HEUER|^MOET|^HENNESSY|^SEPHORA\b|^TIFFANY|^CELINE\b|^FENDI\b|^LOEWE\b|^LORO PIANA|^KENZO\b|^BERLUTI|^RIMOWA|^BENEFIT COSMETICS|^MAKE UP FOR EVER|^CHAUMET', 'LVMH and maisons (maisons list extended 2 Dec 2026)'),
    ('ROBOROCK', r'ROBOROCK', 'Beijing Roborock (foreign)'),
    ('FIVES', r'^FIVES\b', 'Fives'),
    ('SNCF', r'\bSNCF\b|SOC\w* NAT\w* (DES )?CHEMINS (DE )?FER', 'SNCF entities'),
    ('UNIVERSITE PARIS-SACLAY', r'PARIS SACLAY', 'Universite Paris-Saclay'),
    ('PIERRE FABRE', r'PIERRE FABRE', 'Pierre Fabre entities'),
    ('VERKOR', r'^VERKOR', 'Verkor'),
    ('APTAR', r'^APTAR', 'Aptar entities'),
    ('ARAYMOND', r'^A ?RAYMOND', 'ARaymond'),
    ('ARIANEGROUP', r'^ARIANE ?GROUP', 'ArianeGroup'),
    # Other large AI filers
    ('SCHLUMBERGER (SLB)', r'SCHLUMBERGER|^GEOQUEST|^SERVICES PETROLIERS', "Schlumberger/SLB entities; Services Petroliers Schlumberger is its French arm"),
    ('ATOS / EVIDEN / BULL', r'^BULL\b|^ATOS\b|^EVIDEN', 'Atos, Eviden and Bull'),
    ('DASSAULT SYSTEMES', r'^DASSAULT SYSTEMES', 'Dassault Systemes (kept apart from Dassault Aviation)'),
    ('AMADEUS', r'^AMADEUS', 'Amadeus entities'),
    ('SANOFI', r'^SANOFI', 'Sanofi entities'),
    ('INTERDIGITAL', r'^INTERDIGITAL', 'InterDigital French entities (US-owned group)'),
    ('AP-HP', r'ASSIST\w* PUBLIQUE|HOPITAUX (DE )?PARIS', 'AP-HP name variants'),
    ('INRIA', r'^INRIA|^INST\w* NAT\w* (DE )?RECH\w* (EN )?INFORMATIQUE', 'Inria full and abbreviated names'),
    ('INSTITUT MINES-TELECOM', r'^INST\w* MINES TELECOM', 'IMT'),
    ('MINES PARIS - PSL', r'MINES (DE )?PARIS|ARMINES|A R M I N E S|RECHERCHE (ET LE )?DEVEL\w* (DES )?METHODE', 'Mines Paris and Armines (Association pour la recherche et le developpement des methodes et processus industriels)'),
    ('SORBONNE UNIVERSITE', r'SORBONNE', 'Sorbonne Universite'),
    ('UNIVERSITE PARIS CITE', r'^UNIV\w* PARIS CITE|^UNIV PARIS$|^UNIVERSITE DE PARIS$', 'Universite Paris Cite, ex-Universite de Paris'),
    ('AIX-MARSEILLE UNIVERSITE', r'AIX MARSEILLE', 'AMU name variants'),
    ('FONDATION B-COM', r'\bB ?COM\b', 'b<>com'),
    ('GRAI MATTER LABS', r'^GRA[IL] MATTER', 'GrAI Matter Labs (incl. misspelling GRAL)'),
    ('ESSILORLUXOTTICA', r'^ESSILOR', 'Essilor entities'),
    ('UNIVERSITE DE LILLE', r'^UNIV\w* (DE )?LILLE', 'Univ Lille'),
    ('ECOLE POLYTECHNIQUE', r'^ECOLE POLYTECH', 'Ecole polytechnique'),
    ('GUSTAVE ROUSSY', r'GUSTAVE ROUSSY|ROUSSY INST GUSTAVE', 'Gustave Roussy'),
    ('UNIVERSITE TOULOUSE III', r'TOULOUSE 3|TOULOUSE III|PAUL SABATIER', 'Univ Toulouse 3 Paul Sabatier'),
    ('WORLDLINE', r'^WORLDLINE', 'Worldline entities'),
    ('INSTITUT CURIE', r'^INST\w* CURIE', 'Institut Curie'),
    ('NISSAN', r'^NISSAN', 'Nissan (foreign)'),
    ('TOYOTA', r'^TOYOTA', 'Toyota (foreign)'),
]
RULES = [(p, re.compile(rx), b) for p, rx, b in R]

FOREIGN_SUFFIX = re.compile(r'\b(INC|LLC|LTD|LIMITED|GMBH|AG|CORP|CORPORATION|KK|BV|B V|NV|N V|SL|S L|SPA|S P A|AB|OY|PLC|PTY|SRL|S R L|KABUSHIKI KAISHA|ASA|LP|LLP|PTE|CO)$')
FOREIGN_GROUPS = {'ROBOROCK', 'NISSAN', 'TOYOTA'}


def parent_of(raw):
    n = norm(raw)
    for p, rx, b in RULES:
        if rx.search(n):
            return p, b, n
    return n, 'own name (no merge)', n
