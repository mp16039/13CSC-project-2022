
from flask import Flask, render_template, url_for, request, redirect
import sqlite3
app = Flask(__name__)

###Custom Database functions###

#add a row to the table
def addrow(table_name):
   #hours = request.form.get('hours')
   #minutes = request.form.get('hours')
   #meridien = request.form.get('hours')
   #waterQuantity = request.form.get('hours')
   #for i in range(4):
      #storage[i]Quantity = request.
   #conn = sqlite3.connect(f'{}.db')
   #c = conn.cursor()
   #c.execute(f"""INSERT INTO '{table_name}' (task, status, time, description) VALUES (?,?,?,?)""", (task, "1", time, description))
   #conn.commit()
   #c.close()
   return '-'



###Custom Serverside functions###

#checks if navigation buttons are pressed
def navCheck():
   dayPages = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday']
   parentPages = ['viewWeek', 'remote', 'activity', 'settings']
   for item in parentPages:
      if request.form.get(f'{item}Button') == 'redirect':
         return redirect(url_for(f'{item}'))
   for weekDay in dayPages:
      if request.form.get(f'{weekDay}Button') == 'redirect':
         return redirect(url_for('viewDay', weekDay=weekDay))
   if request.form.get('homeButton') == 'redirect':
         return redirect(url_for('viewWeek'))
   else:
      return 'null'

#checks which viewDay buttons are pressed, parameter 'page' is linked with navCheck()
def dayCheck(day, page):
   if page !='null':
      return page
   if request.form.get('addButton') == 'redirect':
      return redirect(url_for('addTime', weekDay=day))
   if request.form.get('backButton') == 'redirect':
      return redirect(url_for('viewDay', weekDay=day))

def dateTimeForm(day):
   if request.form.get('dateTimeFormButton') == 'submit':
      return redirect(url_for('viewDay', weekDay=day))
      
#create time sets on request
def timeSet(type):
   if type == 'hours':
      hourSet = [f'{i}' for i in range(1,13)]
      print(hourSet)
      return hourSet
   elif type == 'minutes':
      minuteSet =  [(str(i//10) + f'{i}'[-1]) for i in range(60)]
      return minuteSet



###main routine###

#Return user to default page (viewWeek)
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


#view week > view day route
@app.route('/viewDay/<weekDay>', methods=['GET', 'POST'])
def viewDay(weekDay):
   if request.method == 'POST':
      page = dayCheck(weekDay, navCheck())
      return page 

   elif request.method == 'GET':
      return render_template('viewDay.html', weekDay=weekDay)


#view day > 'add' route
@app.route('/viewDay/<weekDay>/add', methods=['GET', 'POST'])
def addTime(weekDay):
   if request.method == 'POST':
      page = dayCheck(weekDay, navCheck())
      return page 

   elif request.method == 'GET':
      return render_template('addTime.html', weekDay=weekDay, hourSet=timeSet('hours'), minuteSet=timeSet('minutes'))

@app.route('/viewDay/<weekDay>/edit', methods=['GET', 'POST'])
def editTime(weekDay):
   if request.method == 'POST':
      page = dayCheck(weekDay, navCheck())
      return page

   elif request.method == 'GET':
      return render_template('viewDay.html', weekDay=weekDay)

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