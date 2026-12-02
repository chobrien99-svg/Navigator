"""Section 6, "On file": build the page's P object from data/patents/ (copies of the INPI pipeline outputs).

The page draws only years[].label/value/share, fr, all and p50 columns 0, 1, 3 and 4.
The other fields (wide counts, EP/WO wide counts, su) are no longer displayed but are kept
so the output stays identical to the published page; drop them in a later clean-up.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
# The three patent summaries the page needs are copied into the report folder so a fresh checkout can
# rebuild it. They are produced by the INPI pipeline in data/inpi_ai_patents/ (repo root, working branch);
# refresh them with scripts/sync_patents.sh after rerunning that pipeline.
PAT = os.path.join(HERE, '..', 'data', 'patents')

NICE = {"STELLANTIS": "Stellantis", "ORANGE": "Orange", "CEA": "CEA", "THALES": "Thales", "CNRS": "CNRS",
        "SAFRAN": "Safran", "RENAULT GROUP": "Renault Group", "L'OREAL": "L'Oréal", "IDEMIA": "Idemia",
        "VALEO": "Valeo", "SCHLUMBERGER (SLB)": "Schlumberger (SLB)", "INTERDIGITAL": "InterDigital (French arms)"}
P50 = [('ORANGE', 'Orange'), ('IDEMIA', 'Idemia'), ('UNIVERSITE PARIS-SACLAY', 'Université Paris-Saclay'),
       ('THALES', 'Thales'), ('SNCF', 'SNCF'), ('EDF', 'EDF'), ('CNRS', 'CNRS'), ('CEA', 'CEA'),
       ('STELLANTIS', 'Stellantis'), ('RENAULT GROUP', 'Renault Group'), ("L'OREAL", "L'Oréal"), ('SAFRAN', 'Safran'), ('STMICROELECTRONICS', 'STMicroelectronics')]
# Legacy start-up rows (wide definition). Not displayed: the page's SU table is defined in template.html.
LEGACY_SU = [["MyScript", 65, 27, "Handwriting and digital-ink recognition"], ["GrAI Matter Labs", 48, 9, "Event-based, neuromorphic neural-network processing"], ["Dental Monitoring", 34, 6, "Analysis of dental images, models of the dental arch"], ["Mipsology", 32, 0, "Accelerating neural-network computation"], ["Pasqal", 26, 24, "Graph computation and quantum-processor configuration"], ["Isorg", 25, 9, "Image sensors and fingerprint capture"], ["ID4US", 22, 22, "Ultrasound biometric capture devices"], ["Diabeloop", 19, 9, "Insulin-dose recommendations, deep reinforcement learning"], ["Anotherbrain", 18, 6, "Anomaly detection and feature extraction"], ["Prophesee", 15, 5, "Event-based vision sensors"], ["Volta Medical", 15, 11, "Detecting heart-rhythm disorders from cardiac signals"]]


def patents_data(pat_dir=PAT):
    by = list(csv.DictReader(open(os.path.join(pat_dir, 'by_year.csv'))))
    years = [{"label": r['filing_year'] + ('*' if r['filing_year'] == '2025' else ''),
              "value": int(r['FR_core']), "wide": int(r['FR_wide']),
              "share": float(r['FR_core_share_pct']), "wshare": float(r['FR_wide_share_pct']),
              "ep": int(r['EP_wide']), "wo": int(r['WO_wide'])} for r in by]
    t = list(csv.DictReader(open(os.path.join(pat_dir, 'top_applicants.csv'))))

    def top(scope):
        return [{"label": NICE.get(x['parent'], x['parent']), "value": int(x['applications'])}
                for x in t if x['scope'] == scope and x['period'] == '2022-2025' and x['set'] == 'core'][:10]
    p = {r['parent_group']: r for r in csv.DictReader(open(os.path.join(pat_dir, 'palmares_2025_ai.csv')))}
    p50 = [[n, int(p[k]['ai_core_2023_2025']), int(p[k]['ai_wide_2023_2025']), int(p[k]['fr_published_2023_2025']),
            float(p[k]['ai_core_share_pct']), float(p[k]['ai_wide_share_pct'])] for k, n in P50]
    p50.sort(key=lambda r: -r[4])  # highest AI share first
    return {"years": years, "fr": top('FR'), "all": top('FR+EP+WO filings'), "p50": p50, "su": LEGACY_SU}
