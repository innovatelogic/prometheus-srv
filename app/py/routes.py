from flask import render_template
from flask import Flask, render_template, jsonify, request
from flask_socketio import SocketIO, emit
from flask_socketio import emit

from flask_babel import Babel, gettext, lazy_gettext
from flask_babel import _
from flask_mobility import Mobility
from flask_mobility.decorators import mobile_template

from app import app, get_locales, get_user_nav

#----------------------------------------------------------------------------------------------
@app.route('/')
@app.route("/index")
@mobile_template('index.html')
def index(template):
    print("route index")
    server = get_locales()
    user_nav_items = get_user_nav()
    return render_template(template, title='Home', **locals())
