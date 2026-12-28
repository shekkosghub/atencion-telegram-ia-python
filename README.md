# Atención al cliente en Telegram con IA y Python

Código del [artículo 2135 de elblogdeia.blog](https://elblogdeia.blog/?p=2135). El bot responde consultas de horario y contacto con reglas locales. Si una pregunta no coincide, puede clasificarla con la API de OpenAI y seleccionar una respuesta aprobada.

## Requisitos

Python 3.10 o superior, un bot creado con [BotFather](https://core.telegram.org/bots#how-do-i-create-a-bot) y su token. Para clasificación con IA, necesitas una clave de OpenAI con acceso al modelo elegido. El consumo de la API se factura por separado.

## Uso

En una terminal Bash, configura las variables de entorno con tus propias credenciales. Evita guardarlas en el código o en el historial de la terminal. Puedes introducir los valores de forma oculta con `read -s`.

```bash
read -s -p "Token de Telegram: " TELEGRAM_BOT_TOKEN
export TELEGRAM_BOT_TOKEN
read -s -p "Clave de OpenAI (opcional): " OPENAI_API_KEY
export OPENAI_API_KEY
python3 bot.py
```

Antes de ejecutar, abre el chat del bot y envíale /start. La variable opcional `OPENAI_MODEL` permite cambiar el modelo predeterminado `gpt-4.1-mini`. Sin clave de OpenAI, las consultas que no coincidan con las reglas se derivan al equipo.

El ejemplo realiza una consulta a `getUpdates` y termina. Para un servicio continuo, implementa un ciclo con gestión de `offset`, reintentos y control de duplicados. No uses `getUpdates` mientras el bot tenga un webhook activo. Los textos y el correo de contacto son ficticios. Sustitúyelos por información aprobada.

La clasificación envía el texto de consultas no reconocidas a OpenAI. Revisa las condiciones de privacidad y evita compartir datos personales innecesarios antes de usarlo con clientes.

## Pruebas locales

```bash
python3 -m unittest discover -s tests -v
```

Las pruebas usan respuestas simuladas y no requieren credenciales. La conexión real con Telegram y OpenAI debe verificarse con tus propias cuentas.

## Licencia

MIT. Consulta [LICENSE](LICENSE).
