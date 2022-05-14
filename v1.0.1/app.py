from flask import Flask, render_template
app = Flask(__name__)

#Return to home page
@app.route('/')
def home():
   return render_template('homepage.html')

#run server 
if __name__ == '__main__':
   app.run(host='0.0.0.0', port=80)