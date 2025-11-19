from flask import Flask, request, jsonify 
from flask_cors import CORS


from interactive_poet import InteractivePoet
from poetry_session import PoetrySession






poetrysession = PoetrySession()



app = Flask(__name__)

# Allow all CORS requests (for development)
CORS(app)


# PATCH this example endpoint later
@app.route('/api/continue_poem', methods=['POST'])
def continue_poem():
    """Endpoint to continue a poem based on user input"""
    data = request.json
    user_input = data.get('user_input', '')

    # Here you would integrate with the InteractivePoet to generate continuation
    continuation = f"Continuation based on: {user_input}"

    return jsonify({
        "continuation": continuation
    })




@app.route('/api/reset', methods=['GET'])
def reset_poem_session():
    """Endpoint to reset the poetry session"""
    poetrysession.reset_session()
    return jsonify({
        "status": "Poetry session has been reset."
    })
    


@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok"})

if __name__ == '__main__':
    app.run(debug=True, port=5001, host='0.0.0.0')