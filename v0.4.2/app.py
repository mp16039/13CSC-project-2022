
from flask import Flask, render_template, url_for, request, redirect
import sqlite3

app = Flask(__name__)
app.config['SECRET_KEY'] = 'chickenfeeder'

###Custom Database functions###

#Read all content from one table
def readContent(table_name):
    conn = sqlite3.connect(f'dateTime.db')
    c = conn.cursor()
    c.execute(f"""SELECT ID, hourQuantity, minuteQuantity, waterQuantity, storage1Quantity, storage2Quantity, storage3Quantity, storage4Quantity
                   FROM '{table_name}'
                   ORDER BY hourQuantity ASC""")
    result = c.fetchall()
    c.close()
    return result

#Read one row by time recieved
def getRowByTime(table_name, hourSelected, minuteSelected):
   conn = sqlite3.connect(f'dateTime.db')
   c = conn.cursor()
   c.execute(f"""SELECT ID, hourQuantity, minuteQuantity, waterQuantity, storage1Quantity, storage2Quantity, storage3Quantity, storage4Quantity FROM '{table_name}' WHERE hourQuantity = '{hourSelected}' AND minuteQuantity = '{minuteSelected}'""")
   result = c.fetchall()
   c.close()
   return result

#Add row to a table
def insertRow(table_name, list, items):
   conn = sqlite3.connect('dateTime.db')
   c = conn.cursor()
   c.execute(f"""INSERT INTO '{table_name}'
            ({list[0]},{list[1]},{list[2]},{list[3]},{list[4]},{list[5]},{list[6]})
            VALUES (?,?,?,?,?,?,?)""", (items[0],items[1],items[2],items[3],items[4],items[5],items[6]))
   conn.commit()
   c.close()

#Update a row based on time intially added
def updateRow(table_name, list, items, hourInitial, minuteInitial):
   conn = sqlite3.connect('dateTime.db')
   c = conn.cursor()
   c.execute(f"""UPDATE '{table_name}' 
                  SET  {list[0]} = ?,  {list[1]} = ?, {list[2]} = ?, {list[3]} = ?, {list[4]} = ?, {list[5]} = ?, {list[6]} = ? 
                  WHERE {list[0]} = ? AND {list[1]} = ?""", (items[0],items[1],items[2],items[3],items[4],items[5],items[6],hourInitial,minuteInitial))
   conn.commit()  
   c.close()
   
#Delete a row
def deleteRow(table_name, hourInitial, minuteInitial):
   conn = sqlite3.connect('dateTime.db')
   c = conn.cursor()
   c.execute(f"""DELETE FROM '{table_name}' WHERE hourQuantity = ? AND minuteQuantity = ?""", (hourInitial, minuteInitial))
   conn.commit()
   c.close()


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
         return redirect(url_for('viewDay', weekDay=weekDay.capitalize()))
   if request.form.get('homeButton') == 'redirect':
         return redirect(url_for('viewWeek'))
   else:
      return 'null'

#checks which viewDay buttons are pressed, parameter 'page' is linked with navCheck()
def dayCheck(day, page):
   if page !='null':
      return page
   for row in readContent(day):
      if request.form.get(f'editButton{row[1]}:{row[2]}') == 'redirect':
         return redirect(url_for('editTime', weekDay=day.capitalize(), hourSelected=row[1] , minuteSelected=row[2]))
      if request.form.get(f'deleteButton{row[1]}:{row[2]}') == 'delete':
         deleteRow(day, row[1], row[2])
         return redirect(url_for('viewDay', weekDay=day.capitalize()))
   if request.form.get('dateTimeFormButton') == 'edit':  
      return 'edit'
   if request.form.get('dateTimeFormButton') == 'add':  
      return 'add'
   if request.form.get('addButton') == 'redirect':
      return redirect(url_for('addTime', weekDay=day.capitalize()))
   if request.form.get('backButton') == 'redirect':
      return redirect(url_for('viewDay', weekDay=day.capitalize()))
 
   else:
      return redirect(url_for('viewWeek'))

#function to handle dateTimeForm
def dateTimeForm(table_name, hourInitial, minuteInitial, page):
   #if page != method, pass function
   if page != 'edit' and page != 'add' and page != 'delete':
      return page
   #list of field names
   list = ["hourQuantity", "minuteQuantity", "waterQuantity", "storage1Quantity", "storage2Quantity", "storage3Quantity", "storage4Quantity"]
   items = []
   errors =[]
   try: #prevents duplicate date-time
      hour=request.form.get(list[0]).strip()
      minute=request.form.get(list[1]).strip()
      for row in readContent(table_name): 
         if str(hour) == str(row[1]) and str(minute) == str(row[2]):
            errors.append('DuplicateError')
            errors.append('DuplicateError')
            break 
   except: #unable to strip NONETYPE
      hour=request.form.get(list[0])
      minute=request.form.get(list[1])
      if hour == "" or minute =="":
         errors.append('NullError')
         errors.append('NullError')
   if len(errors) == 0: #If no errors, set error fields to 'null'
         errors.append('null')
         errors.append('null')
   items.append(hour), items.append(minute)

   #checks each field in form
   for item in list[2:]:
      print(request.form.get(item))
     #error catcher
      try: 
         #check errors if the field value can be converted to int
         value = int(request.form.get(item)) #requirement: is int?
         if value < 0: #is int -ve?
            errors.append('negativeNumberError')
            value = request.form.get(item).strip()
         else: #is int, not -ve and no transposition of 0
            errors.append('null')
      except:
         #check errors where the field value is not an int
         value = request.form.get(item).strip()
         if value == '':
            errors.append('nullError')
         else:
            errors.append('nonIntegerError')
      items.append(value)

   #error list checker
   for error in errors:
      if error != 'null':
         #ID placement (redundant info but needed for dateTime.html list parameters)
         items.insert(0, 'null')
         print(errors, items)
         return  render_template('dateTime.html', weekDay=table_name, mode=page, hourSet=timeSet('hours'), minuteSet=timeSet('minutes'), hourSelected=items[1], minuteSelected=items[2], data=items, errors=errors)

   #redirects to sqlite command to execute data into DB
   if page == 'add':
      insertRow(table_name, list, items)
   elif page == 'edit':
      updateRow(table_name, list, items, hourInitial, minuteInitial) 
   elif page == 'delete':
      deleteRow(table_name, list, items)
   return redirect(url_for('viewDay', weekDay=table_name.capitalize()))

#sets cookie
def setcookie():
   if request.form.get('submitButton') == "submit":
      username = request.form.get('username')
      password = request.form.get('password')
      if username=='john' and password=='doe':
         resp = redirect(url_for('viewWeek'))
         resp.set_cookie('username', username)
         return resp
      else:
         return redirect(url_for('logIn'))
   else:
      return redirect(url_for('logIn'))

   
#create time sets on request
def timeSet(type):
   if type == 'hours':
      hourSet = [f'{i}' for i in range(1,24)]
      return hourSet
   elif type == 'minutes':
      minuteSet =  [(str(i//10) + f'{i}'[-1]) for i in range(0,60,5)]
      return minuteSet



###main routine###

#Return user to default page (viewWeek)
@app.route('/')
def default():
      return redirect(url_for('logIn'))

#Log in route
@app.route('/login', methods=['GET', 'POST'])
def logIn():
   if request.method == 'POST':
      page = setcookie()
      return page

   elif request.method == 'GET':
      return render_template('login.html')

#view week route
@app.route('/viewWeek', methods=['GET', 'POST'])
def viewWeek():
   username = request.cookies.get('username')
   if username == "john":
      if request.method == 'POST':
         page = navCheck()
         return page

      elif request.method == 'GET':
         return render_template('viewWeek.html')
   else:
      return redirect(url_for('logIn'))


#view week > view day route
@app.route('/viewDay/<weekDay>', methods=['GET', 'POST'])
def viewDay(weekDay):
   username = request.cookies.get('username')
   if username == "john":
      if request.method == 'POST':
         page = dayCheck(weekDay, navCheck())
         return page 

      elif request.method == 'GET':
         return render_template('viewDay.html', weekDay=weekDay, data=readContent(weekDay))
   else:
      return redirect(url_for('logIn'))


#view day > 'add' route
@app.route('/viewDay/<weekDay>/add', methods=['GET', 'POST'])
def addTime(weekDay):
   username = request.cookies.get('username')
   if username == "john":
  
      if request.method == 'POST':
         page = dateTimeForm(weekDay, 'null', 'null', dayCheck(weekDay, navCheck()))
         return page 

      elif request.method == 'GET':
         return render_template('dateTime.html', weekDay=weekDay, mode='add', hourSet=timeSet('hours'), minuteSet=timeSet('minutes'), hourSelected='12', minuteSelected='30', data='', errors='')
   else:
      return redirect(url_for('logIn'))

@app.route('/viewDay/<weekDay>/edit/<hourSelected>:<minuteSelected>', methods=['GET', 'POST'])
def editTime(weekDay, hourSelected, minuteSelected):
   username = request.cookies.get('username')
   if username == "john":
      if request.method == 'POST':
      
         page = dateTimeForm(weekDay, hourSelected, minuteSelected, dayCheck(weekDay, navCheck()))
         return page

      elif request.method == 'GET':
         return render_template('dateTime.html', weekDay=weekDay, mode='edit', data=getRowByTime(weekDay, hourSelected, minuteSelected)[0], hourSet=timeSet('hours'), minuteSet=timeSet('minutes'), hourSelected=hourSelected, minuteSelected=minuteSelected, errors='null')
   else:
      return redirect(url_for('logIn'))

#remote route
@app.route('/remote', methods=['GET', 'POST'])
def remote():
   username = request.cookies.get('username')
   if username == "john":
      if request.method == 'POST':
         page = navCheck()
         return page

      elif request.method == 'GET':
         return render_template('remote.html')
   else:
      return redirect(url_for('logIn'))

#activity route
@app.route('/activity', methods=['GET', 'POST'])
def activity():
   username = request.cookies.get('username')
   if username == "john":
      if request.method == 'POST':
         page = navCheck()
         return page

      elif request.method == 'GET':
         return render_template('activity.html')
   else:
      return redirect(url_for('logIn'))

#settings route
@app.route('/settings', methods=['GET', 'POST'])
def settings():
   username = request.cookies.get('username')
   if username == "john":
      if request.method == 'POST':
         page = navCheck()
         return page

      elif request.method == 'GET':
         return render_template('settings.html')
   else:
      return redirect(url_for('logIn'))


#run server 
if __name__ == '__main__':
   app.run(host='0.0.0.0', port=8080)
