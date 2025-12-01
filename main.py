
from flask import Flask, render_template
import datetime
#New Flask object-app
app = Flask(__name__)  #to je naša aplikacija. Name vsebuje ime trenutnega modula.
#aplikacija je objekt (OOP) - prednost oop-ja je da prevzame metode ozioroma funkcije...
#najbolj zahtevna stvar so kontrolerji. Za vse skrbijo kontrolerji(handlerji). Od uporabnika sprejmemo nek input,


#Controller or HANDLER
@app.route("/")  #ni mi čisto jasno za kaj se gre!!!! Strežnik poskrbi da se kreira index
def index(): #index je zadolžen da se spletna stran...
    current_year = datetime.datetime.now().year #ko spremenljivka ni uporabljena a je definirana je obarvana motno.
    greeting = "Hello user!"


    return render_template("index.html", greeting=greeting, current_year=current_year)  #pripravljeni smo da zaženemo strežnik, naš računalnik se bo obnašal
#kot strežnik. #Dodamo parametre, ki jih ločimo z vejico. 

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/gallerie")
def gallerie():
    return render_template("galerie.html")

@app.route("/images")
def images():
    return render_template("images.html")

@app.route("/dictionary")
def dictionary():
    return render_template("dictionary.html")

#naredimo prvo povezavo med main.py in index.html.

if __name__ == "__main__": #vedno lahko strežnik zaženemo iz datoteke main.py... Kaj ta blok kode naredi????   
    app.run(use_reloader=True) #kaj pomeni ta reloader???Omogoča, da v primeru posodobitve... Ne vem za kaj se gre.

#najprej se izvrši koda na strežniku. Python ima kontrolo nad index.html...

#Znotraj flask-a imamo orodje Jinja





