import collections
import os

# Parche de compatibilidad para experta en versiones recientes de Python
if not hasattr(collections, "Mapping"):
  import collections.abc

  collections.Mapping = collections.abc.Mapping

from experta import Fact, KnowledgeEngine, Rule
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)


class Uso(Fact):
  pass


class Presupuesto(Fact):
  pass


class PCBuilderExpert(KnowledgeEngine):

  def __init__(self):
    super().__init__()
    self.recomendacion = ""

  @Rule(Uso(objetivo="Gaming"), Presupuesto(nivel="Bajo"))
  def pc_gaming_bajo(self):
    self.recomendacion = (
        "PC Gamer Económica: Ryzen 5 5600G | 16GB RAM | SSD 500GB | Fuente"
        " 500W"
    )

  @Rule(Uso(objetivo="Gaming"), Presupuesto(nivel="Medio"))
  def pc_gaming_medio(self):
    self.recomendacion = (
        "PC Gamer 1080p/1440p: Core i5-13400F / Ryzen 5 7600 | RTX 4060 |"
        " 16GB RAM | SSD 1TB"
    )

  @Rule(Uso(objetivo="Gaming"), Presupuesto(nivel="Alto"))
  def pc_gaming_alto(self):
    self.recomendacion = (
        "PC Gamer Entusiasta 4K: Core i7-14700K / Ryzen 7 7800X3D | RTX"
        " 4070 Ti Super | 32GB RAM"
    )

  @Rule(Uso(objetivo="Edicion"), Presupuesto(nivel="Medio"))
  def pc_edicion_medio(self):
    self.recomendacion = (
        "Edición y Render Medio: Core i5-13500 | RTX 4060 | 32GB RAM |"
        " SSD 1TB"
    )

  @Rule(Uso(objetivo="Edicion"), Presupuesto(nivel="Alto"))
  def pc_edicion_alto(self):
    self.recomendacion = (
        "Edición Profesional / IA: Core i9-14900K | RTX 4080 Super | 64GB"
        " RAM | SSD 2TB"
    )

  @Rule(Uso(objetivo="Ofimatica"), Presupuesto(nivel="Bajo"))
  def pc_ofimatica_bajo(self):
    self.recomendacion = (
        "Ofimática / Estudio: Core i3-12100 | Gráficos Integrados | 8GB"
        " RAM | SSD 256GB"
    )


@app.route("/")
def index():
  return render_template("index.html")


@app.route("/recomendar", methods=["POST"])
def recomendar():
  datos = request.get_json(silent=True) or {}
  uso_elegido = datos.get("uso")
  presupuesto_elegido = datos.get("presupuesto")

  sistema = PCBuilderExpert()
  sistema.reset()
  sistema.declare(Uso(objetivo=uso_elegido))
  sistema.declare(Presupuesto(nivel=presupuesto_elegido))
  sistema.run()

  resultado = (
      sistema.recomendacion
      if sistema.recomendacion
      else (
          "No hay una configuración exacta para esta combinación, pero te"
          " recomendamos una PC equilibrada genérica."
      )
  )
  return jsonify({"resultado": resultado})


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)