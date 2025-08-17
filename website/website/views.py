from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
import pandas as pd
import requests
import time

views = Blueprint('views', __name__)


@views.route('/', methods=['GET', 'POST'])
@login_required
def home():
    # Your home view code here
    return render_template("home.html", user=current_user)


@views.route('/video_screen', methods=['GET', 'POST'])
def video_screen():
    # df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})
    # Convert the DataFrame to JSON
    # df_json = df.to_json(orient='records')
    # url = 'http://127.0.0.1:5000/receive_data/' + df_json
    # print("\n\n\n")
    # print(type(response), response)
    return render_template("video_screen.html", user=current_user)

@views.route('/receive_data/<string:data>', methods=['GET'])
def receive_data(data: str) -> bool:
    """
    tutaj przekazujemy data do klasyfikatora i otrzymujemy odpowiedz
    To binarny klasyfikator więc powinien zwroć 0 lub 1
    """
    # Use the 'data' parameter received in the URL
    answer = pd.read_json(data)

    # return jsonify({"message": f"Data received successfully: {data}"}), 200
    import random
    response = int(jsonify(random.randint(0, 2)))

    return render_template("video_screen.html", response=response, user=current_user)
