from flask import Flask, render_template, request

app = Flask(__name__)

# यह हमारा नकली डेटाबेस (Mock Database) है
land_records = [
    {"khasra": "101", "owner": "Ram Singh", "area": "0.5 Hectare", "village": "Rampur"},
    {"khasra": "102", "owner": "Sita Devi", "area": "1.2 Hectare", "village": "Rampur"},
    {"khasra": "103", "owner": "Rahul Kumar", "area": "0.8 Hectare", "village": "Lucknow"},
]

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    if request.method == 'POST':
        search_khasra = request.form.get('khasra')
        # डेटाबेस में खसरा नंबर खोजना
        for record in land_records:
            if record['khasra'] == search_khasra:
                result = record
                break
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)