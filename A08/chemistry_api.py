import requests

CHEMBL_URL = "https://www.ebi.ac.uk/chembl/api/data/molecule.json"


def search_chembl(smiles):
    """Search ChEMBL by SMILES. Returns dictionary with data of the first compound or None"""
    params = {"molecule_structures__canonical_smiles__flexmatch": smiles, "limit": 1}
    try:
        response = requests.get(CHEMBL_URL, params=params, timeout=30)
        if response.status_code != 200:
            return None
        molecules = response.json()["molecules"]
    except Exception as e:
        print(f"Error searching ChEMBL: {e}")
        return None

    if len(molecules) == 0:
        return None
    mol = molecules[0]

    structures = mol.get("molecule_structures") or {}
    properties = mol.get("molecule_properties") or {}

    # unique synonyms
    synonyms = []
    for syn in mol.get("molecule_synonyms") or []:
        name = syn["molecule_synonym"]
        if name not in synonyms:
            synonyms.append(name)

    chembl_id = mol["molecule_chembl_id"]
    return {
        "chembl_id": chembl_id,
        "name": mol.get("pref_name"),
        "type": mol.get("molecule_type"),
        "smiles": structures.get("canonical_smiles"),
        "inchi": structures.get("standard_inchi"),
        "inchikey": structures.get("standard_inchi_key"),
        "properties": properties,
        "synonyms": synonyms[:15],
        "image_url": f"https://www.ebi.ac.uk/chembl/api/data/image/{chembl_id}.svg",
        "page_url": f"https://www.ebi.ac.uk/chembl/compound_report_card/{chembl_id}/",
        "source": "ChEMBL",
    }
