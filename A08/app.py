from flask import Flask, render_template, request
from chemistry_api import search_chembl

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/search', methods=['GET', 'POST'])
def search():
    if request.method == 'POST':
        smiles = request.form.get('smiles', '').strip()

        if not smiles:
            return render_template('index.html', error='Please enter a SMILES')

        result = search_chembl(smiles)
        if result is None:
            return render_template('index.html', error=f'Compound "{smiles}" not found')

        return render_template('results.html', smiles=smiles, result=result)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
