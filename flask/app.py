import json
from flask import Flask, jsonify, request

app = Flask(__name__)

DICTIONARY_FILE = "dictionary.json"


def load_dictionary():
    with open(DICTIONARY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_dictionary(dictionary):
    with open(DICTIONARY_FILE, "w", encoding="utf-8") as f:
        json.dump(dictionary, f, ensure_ascii=False, indent=2)


# tehtävä 1: alkuluku
def is_prime(n):
    if n <= 1:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


@app.route("/prime_number/<int:number>")
def prime_number(number):
    return jsonify({"Number": number, "isPrime": is_prime(number)})


# tehtävä 2: käännös
@app.route("/translate/<word>")
def translate(word):
    dictionary = load_dictionary()
    key = word.strip().lower()

    if key in dictionary:
        return jsonify({"English": key, "Finnish": dictionary[key]})

    return jsonify({"error": "Word not found"}), 404


# kaikki sanat
@app.route("/words")
def words():
    dictionary = load_dictionary()
    return jsonify(list(dictionary.keys()))


# tehtävä 3: sanan lisäys
@app.route("/add")
def add():
    en = request.args.get("en", "").strip().lower()
    fi = request.args.get("fi", "").strip().lower()

    if not en or not fi:
        return jsonify({"error": "Parameters 'en' and 'fi' are required"}), 400

    dictionary = load_dictionary()
    dictionary[en] = fi
    save_dictionary(dictionary)

    return jsonify({"English": en, "Finnish": fi, "status": "added"})


if __name__ == "__main__":
    app.run(port=3000)