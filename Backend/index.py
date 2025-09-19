from email_class import Email
from list import emailsList
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)


@app.route('/')
def home():
    return "API Server is running!"

@app.route('/api/send-emails', methods=['POST'])
def SendEmails():
    try:
        subject = request.form.get('subject')
        body = request.form.get('body')

        print('Sending emails')

        email = Email(subject,body)
        email.bulkSender(emailsList)

    except Exception as e:
        print("Error:", e)
        return jsonify({"error": str(e)}), 500

    return jsonify({"success": True}), 200


if __name__ == '__main__':
    app.run(debug=True, port=5000)
