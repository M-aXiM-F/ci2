# A08 – ChEMBL compound search (Flask)

A small Flask web application. The user enters a chemical structure in **SMILES**
format, the server asks the [ChEMBL web services](https://www.ebi.ac.uk/chembl/ws)
for the matching compound and shows the information about the **first** compound
found on a web page. A new SMILES can be entered on the same page for another search.

## Functionality

- `/` shows a form with one text field for a SMILES string.
- `POST /search` sends the SMILES to the ChEMBL Web API
  (`https://www.ebi.ac.uk/chembl/api/data/molecule.json?molecule_structures__canonical_smiles__flexmatch=<SMILES>&limit=1`)
  using the `requests` package.
- The JSON answer is parsed and the first molecule is displayed: name, ChEMBL ID
  (linked to its ChEMBL report card), molecule type, development phase, canonical SMILES,
  InChI, InChI Key, physicochemical properties (formula, molecular weight, ALogP, PSA,
  H-bond donors/acceptors, ...), synonyms and cross-references to other databases.
- Empty input, an unknown compound and an unreachable ChEMBL server each produce a clear message.

## Cloning the repository

```bash
git clone git@github.com:M-aXiM-F/ci2.git
cd ci2/A08
```

## Creating a virtual environment

Linux / macOS:

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

## Running the app

```bash
python app.py
```

Then open <http://127.0.0.1:5000/> in a web browser. An internet connection is required,
because the data are downloaded from ChEMBL.

## Using the web page

1. Type a SMILES string into the text field (for example `OC(=O)CCC(=O)O`).
2. Press **Search**.
3. A results page shows the compound information (structure image, properties, synonyms).
4. To search for another compound, replace the text in the "Search again" field at the top of the results page and press **Search**.
5. If nothing is found (or the field is empty), an error message is shown above the form.

## Example: 1. succinic acid

Input SMILES: `OC(=O)CCC(=O)O`



```
ChEMBL compound search

SUCCINIC ACID

ChEMBL ID           CHEMBL576
Molecule type       Small molecule
Canonical SMILES    O=C(O)CCC(=O)O
Standard InChI      InChI=1S/C4H6O4/c5-3(6)1-2-4(7)8/h1-2H2,(H,5,6)(H,7,8)
InChI Key           KDYFGRWQOYBRFD-UHFFFAOYSA-N

Property,	Value
Molecular Formula,	C4H6O4
Molecular Weight,	118.09 g/mol
ALogP,	-0.06
Polar Surface Area,	74.60
H-bond Acceptors,	2
H-bond Donors,	2
Rotatable Bonds,	3
Synonyms:
Amber acid, Dihydrofumaric acid, E363, FEMA NO. 4719, NSC-106449, Succinic acid, Succinicum acidum

