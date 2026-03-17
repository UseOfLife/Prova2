import os
from flask import Flask, render_template, request, url_for, redirect
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session
from sqlalchemy.ext.automap import automap_base




BASE_DIR = os.path.abspath(os.path.dirname(__file__)) 
db_path = os.path.join(BASE_DIR, "instance", "sakila_master.db")
DATABASE_URL = f"sqlite:///{db_path}"
print("Uso database:", DATABASE_URL)

engine = create_engine(DATABASE_URL, echo=False, future=True)

Base = automap_base()
Base.prepare(autoload_with=engine)
print("Tabelle mappate:", list(Base.classes.keys()))


Film = Base.classes.film
FilmActor = Base.classes.film_actor
Actor = Base.classes.actor


app = Flask(__name__)

with Session(engine) as session:

    @app.route("/", methods=["POST", "GET"])
    def index():
        if request.method == "POST":
            title = request.form.get("title")
            query = select(Film).where(Film.title.like(f"%{title}%"))
            return render_template("index.html", films = session.scalars(query).all())
        return render_template("index.html")

    @app.route("/films/<int:id>")
    def film_actors(id):
        stmt = (
            select(Actor, Film)
            .join(FilmActor, FilmActor.actor_id == Actor.actor_id)
            .join(Film, Film.film_id == FilmActor.film_id)
            .where(Film.film_id == id)
            )
        result = session.execute(stmt).all()

        return render_template("film_actors.html", rows=result)

if __name__ == "__main__":
    app.run(debug =True)





