# ages are in completed years, both limits included
# checked on 28 Dec 2026
DFS_REPORT = "https://financialservices.gov.in/sites/default/files/2026-05/DFS-ANNUAL-REPORT-ENGLISH-2025-26.pdf"

SCHEMES = [
    {
        "id": "pmsby",
        "name": "Pradhan Mantri Suraksha Bima Yojana",
        "type": "accident insurance",
        "min_age": 18,
        "max_age": 70,
        "needs_account": True,
        "excludes_taxpayers": False,
        "cost": "Rs 20 a year",
        "sources": [DFS_REPORT],
    },
    {
        "id": "pmjjby",
        "name": "Pradhan Mantri Jeevan Jyoti Bima Yojana",
        "type": "life insurance",
        "min_age": 18,
        "max_age": 50,
        "needs_account": True,
        "excludes_taxpayers": False,
        "cost": "Rs 436 a year",
        "sources": [DFS_REPORT],
    },
    {
        "id": "apy",
        "name": "Atal Pension Yojana",
        "type": "pension",
        "min_age": 18,
        "max_age": 39,
        "needs_account": True,
        "excludes_taxpayers": True,
        "cost": "depends on joining age and pension chosen",
        "sources": [
            "https://financialservices.gov.in/index.php/atal-pension-yojana",
            # unofficial copy of the gazette notification, replace with the official one
            "https://taxguru.in/?p=830950",
        ],
    },
]
