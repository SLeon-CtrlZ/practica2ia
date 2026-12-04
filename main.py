# Compatibilidad con versiones recientes de Python.
import collections
import collections.abc
collections.Mapping = collections.abc.Mapping

from experta import Fact, KnowledgeEngine, Rule, NOT


class Sintoma(Fact):
    """Representa síntomas presentes o ausentes."""
    pass


class Diagnostico(Fact):
    """Almacena la enfermedad identificada."""
    pass


class SistemaExperto(KnowledgeEngine):
    def diagnosticar(self, nombre, recomendacion):
        self.declare(Diagnostico(nombre=nombre))
        print(f"{nombre}: {recomendacion}")

    @Rule(Sintoma(fiebre=True, tos=True, garganta=True), salience=8)
    def gripe(self):
        self.diagnosticar("Gripe", "Descansar y consultar al médico.")

    @Rule(Sintoma(fiebre=True, cabeza=True, nauseas=True), salience=7)
    def migrana(self):
        self.diagnosticar("Migraña", "Solicitar valoración médica.")

    @Rule(Sintoma(estornudos=True, congestion=True, picazon=True), salience=6)
    def alergia(self):
        self.diagnosticar("Alergia", "Evitar alérgenos y consultar al médico.")

    @Rule(Sintoma(estomago=True, diarrea=True, vomitos=True), salience=5)
    def gastroenteritis(self):
        self.diagnosticar("Gastroenteritis", "Hidratarse y buscar valoración.")

    @Rule(Sintoma(fiebre=True, tos_seca=True, sin_olfato=True), salience=4)
    def covid(self):
        self.diagnosticar("COVID-19", "Solicitar prueba y valoración médica.")

    @Rule(Sintoma(congestion=True, estornudos=True, tos_leve=True), salience=3)
    def resfriado(self):
        self.diagnosticar("Resfriado común", "Descansar e hidratarse.")

    @Rule(Sintoma(tos_persistente=True, flema=True, dificultad=True), salience=2)
    def bronquitis(self):
        self.diagnosticar("Bronquitis", "Buscar atención médica.")

    @Rule(Sintoma(ardor_orinar=True, orina_frecuente=True), salience=1)
    def infeccion(self):
        self.diagnosticar("Infección urinaria", "Consultar al médico.")

    @Rule(NOT(Diagnostico()), salience=-1)
    def respaldo(self):
        print("Sin diagnóstico: consultar al médico.")


casos = [
    ("Caso 1", ["fiebre", "tos", "garganta"]),
    ("Caso 2", ["estornudos", "congestion", "picazon"]),
    ("Caso 3", ["estomago", "diarrea", "vomitos"]),
    ("Caso 4", ["cansancio", "mareo"]),
    ("Caso 5", ["fiebre", "tos", "garganta", "estornudos", "congestion"]),
    ("COVID-19", ["fiebre", "tos_seca", "sin_olfato"]),
    ("Resfriado", ["congestion", "estornudos", "tos_leve"]),
    ("Bronquitis", ["tos_persistente", "flema", "dificultad"]),
    ("Infección urinaria", ["ardor_orinar", "orina_frecuente"]),
    ("Conflicto", ["fiebre", "tos", "garganta",
                  "estornudos", "congestion", "picazon"]),
]

if __name__ == "__main__":
    for nombre, sintomas in casos:
        print(f"\n{nombre}")
        motor = SistemaExperto()
        motor.reset()
        motor.declare(Sintoma(**dict.fromkeys(sintomas, True)))
        motor.run()