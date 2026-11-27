"""Ejemplo sintético del vínculo entre un dictamen y el cambio revisado."""
import hashlib
import json
import unittest


def huella(diff):
    return hashlib.sha256(diff.encode()).hexdigest()


def evaluar(cambio, dictamen, evidencia):
    if cambio["autor"] == dictamen["juez"]:
        return "RECHAZADO: revisión sin independencia"
    if not {"unitaria", "integración"} <= set(evidencia):
        return "RECHAZADO: cobertura de la cadena incompleta"
    for campo in ("base", "head", "diff"):
        if cambio[campo] != dictamen[campo]:
            return "RECHAZADO: dictamen de otro cambio"
    if dictamen["resultado"] != "PASS":
        return "RECHAZADO: dictamen desfavorable"
    return "ACEPTADO"


class Demostracion(unittest.TestCase):
    """Resultados esperados para cambios y dictámenes ficticios."""

    def test_flujo(self):
        cambio = {"autor": "implementador", "base": "base-demo", "head": "head-demo",
                  "diff": huella("- anterior\n+ corregido")}
        dictamen = {**cambio, "juez": "revisor", "resultado": "PASS"}
        evidencia = ["unitaria", "integración"]
        escenarios = [
            ("cambio revisado", cambio, dictamen, evidencia, "ACEPTADO"),
            ("dictamen antiguo", {**cambio, "diff": huella("+ otro cambio")},
             dictamen, evidencia, "RECHAZADO: dictamen de otro cambio"),
            ("evidencia parcial", cambio, dictamen, ["unitaria"],
             "RECHAZADO: cobertura de la cadena incompleta"),
            ("autorrevisión", cambio, {**dictamen, "juez": "implementador"},
             evidencia, "RECHAZADO: revisión sin independencia"),
            ("dictamen desfavorable", cambio, {**dictamen, "resultado": "FAIL"},
             evidencia, "RECHAZADO: dictamen desfavorable"),
        ]
        for nombre, solicitud, veredicto, pruebas, esperado in escenarios:
            with self.subTest(nombre=nombre):
                resultado = evaluar(solicitud, veredicto, pruebas)
                print(json.dumps({"escenario": nombre, "resultado": resultado},
                                 ensure_ascii=False))
                self.assertEqual(resultado, esperado)


if __name__ == "__main__":
    unittest.main()
