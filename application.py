from flask import Flask,render_template
FAI=Flask(__name__)

@FAI.route('/first')
def first():
    return 'Directly returns string'


@FAI.route('/second')
def second():
    return 'directly returns second string'


@FAI.route('/newpage')
def newpage():
    return render_template('newpage.html')

@FAI.route('/data')
def data():
    return render_template('data.html',name='rakshi',age=22)

FAI.run(debug=True)