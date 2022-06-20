
from flask import Flask, render_template, url_for, request, redirect

app = Flask(__name__)

#checks if navigation buttons are pressed
def navCheck():
   page = 'default'
   parentPages = ['viewWeek', 'remote', 'activity', 'settings']
   dayPages = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
   for item in parentPages:
      if request.form.get(f'{item}Button') == 'redirect':
         return redirect(url_for(f'{item}'))
   for weekDay in dayPages:
      if request.form.get(f'{weekDay}Button') == 'redirect':
         return redirect(url_for('viewDay', weekDay=weekDay))
   

#Return user to home page
@app.route('/')
def default():
      return redirect(url_for('viewWeek'))

#view week route
@app.route('/viewWeek', methods=['GET', 'POST'])
def viewWeek():
   if request.method == 'POST':
      page = navCheck()
      return page

   elif request.method == 'GET':
      return render_template('viewWeek.html')

@app.route('/viewDay/<weekDay>', methods=['GET', 'POST'])
def viewDay(weekDay):
   if request.method == 'POST':
      page = navCheck()
      return page 

   elif request.method == 'GET':
      return render_template('viewWeek.html')

#remote route
@app.route('/remote', methods=['GET', 'POST'])
def remote():
   if request.method == 'POST':
      page = navCheck()
      return page

   elif request.method == 'GET':
      return render_template('remote.html')

#activity route
@app.route('/activity', methods=['GET', 'POST'])
def activity():
   if request.method == 'POST':
      page = navCheck()
      return page

   elif request.method == 'GET':
      return render_template('activity.html')

#settings route
@app.route('/settings', methods=['GET', 'POST'])
def settings():
   if request.method == 'POST':
      page = navCheck()
      return page

   elif request.method == 'GET':
      return render_template('settings.html')

#run server 
if __name__ == '__main__':
   app.run(host='0.0.0.0', port=80)