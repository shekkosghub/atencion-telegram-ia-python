import io
import json
import os
import unittest
from unittest.mock import patch

from bot import responder, responder_con_ia


class RespuestasTest(unittest.TestCase):
    def test_reglas(self):
        self.assertIn("lunes a viernes", responder("¿Cuál es el horario?"))
        self.assertIn("contacto@example.com", responder("contacto"))
        self.assertIsNone(responder("¿Abren mañana?"))

    @patch.dict(os.environ, {"OPENAI_API_KEY": "prueba"})
    @patch("bot.urlopen")
    def test_clasificacion_simulada(self, abrir):
        datos = {"output": [{"content": [{"type": "output_text", "text": "horario"}]}]}
        abrir.return_value.__enter__.return_value = io.BytesIO(json.dumps(datos).encode())
        self.assertEqual(responder_con_ia("¿A qué hora abren?"), responder("horario"))

    @patch.dict(os.environ, {"OPENAI_API_KEY": "prueba"})
    @patch("bot.urlopen", side_effect=OSError)
    def test_fallo_deriva(self, abrir):
        self.assertIn("equipo", responder_con_ia("¿Abren mañana?"))


if __name__ == "__main__":
    unittest.main()
