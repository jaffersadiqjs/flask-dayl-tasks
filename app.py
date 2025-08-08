from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def business_hours():
    hour = datetime.now().hour
    if 9 <= hour < 18:
        return "<h1>We are <b>open!</b></h1>"
    else:
        return "<h1>We are <b>closed</b> now.</h1><hr><p>Open hours: 9AM to 6PM</p>"

@app.route('/contact')
def contact():
    return '''
        <h2>Contact Us</h2>
        <p>Email: <b>support@mybusiness.com</b></p>
        <p>Phone: <b>+91 8056668693</b></p>
        <hr>
        <p>We respond within 24 hours.</p>
    '''

if __name__ == '__main__':
    app.run(debug=True)
