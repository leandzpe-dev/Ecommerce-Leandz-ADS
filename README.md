# LEANDZ.pe IA ECOMMERCE PRO V1.0 — MVP web independiente

Aplicación web responsive, negro y verde limón, con 18 módulos, registro de usuarios, aprobación manual, créditos y límite diario global, historial privado por cuenta, simulador de escenarios, análisis de campaña real, generación de texto e imágenes mediante OpenAI, y enlace de consulta a Meta Ads Library Perú. No es un servicio alojado todavía.

## 1. Prueba local (Windows / PC)
Instala Python 3.11 o superior desde https://python.org. Extrae el ZIP, abre PowerShell en la carpeta y ejecuta:

```powershell
$env:ADMIN_EMAIL='admin@ejemplo.com'
$env:ADMIN_PASSWORD='CambiaEstaClavePorUnaUnicaYSegura'
# Opcional: para activar IA, coloca tu clave real solo en el entorno:
$env:OPENAI_API_KEY='TU_CLAVE_REAL'
python app.py
```

Abre http://127.0.0.1:8000 en el navegador. Sin clave API omite la tercera asignación: calculadoras, registro, administración y enlaces siguen funcionando. El servidor local es solo para pruebas. En Linux/macOS utiliza `export VARIABLE='valor'` y `python3 app.py`. El archivo .env.example es una referencia; la app no carga automáticamente archivos .env. No compartas ni subas tus claves. Cambiar ADMIN_PASSWORD después de crear la cuenta **no** cambia automáticamente la contraseña almacenada.

## 2. Activa la IA
1. Crea un proyecto y una clave API en https://platform.openai.com/api-keys y configura facturación y controles de uso del proyecto. Una suscripción de ChatGPT no incluye crédito API.
2. Usa OPENAI_API_KEY exclusivamente en el servidor. Modelos de ejemplo configurables: OPENAI_MODEL=gpt-4.1-mini, OPENAI_IMAGE_MODEL=gpt-image-1. Comprueba permisos, disponibilidad y precios de tu proyecto: https://platform.openai.com/pricing.
3. Texto por Responses API, con herramienta web_search en los módulos de investigación. La búsqueda puede no acceder a Meta Ads Library completa. Se incluyen URLs de anotaciones si están disponibles. No hay conexión a Meta Marketing API ni WhatsApp Cloud API.
4. Flyer: genera primero el brief o usa el botón visual (PNG cuadrado, 1024 × 1024); revisa texto y precio. El resultado visual se guarda en tu dispositivo, no en el historial.

## 3. Publicación con URL externa — Render
1. Crea un repositorio (preferiblemente privado) en https://github.com/new. Sube los archivos de esta carpeta, incluidos app.py, static/, requirements.txt, render.yaml, .gitignore. **No** subas data/, .env, ni claves.
2. En https://dashboard.render.com crea New > Web Service y conecta el repositorio. Selecciona Python; Build Command: `pip install -r requirements.txt`; Start Command: `gunicorn --workers 1 --threads 4 --timeout 130 --bind 0.0.0.0:$PORT app:app`. Health Check Path: `/health`.
3. En Environment configura ADMIN_EMAIL, ADMIN_PASSWORD (mínimo 12 caracteres, único), OPENAI_API_KEY, COOKIE_SECURE=1 y GLOBAL_DAILY_LIMIT=50 (ajustable). Modelos opcionales según paso 2. No incluyas espacios extra en las claves. Puedes omitir OPENAI_API_KEY para demo.
4. Para una beta desechable puedes utilizar un servicio gratuito si está disponible. **Para membresías reales**, selecciona un servicio de pago con disco persistente y móntalo en `/var/data`; define `DATABASE_PATH=/var/data/leandz.sqlite3`. Sin persistencia los usuarios, créditos e historial pueden perderse al reiniciar o desplegar. Mantén una sola instancia por ahora y realiza copias de seguridad consistentes de SQLite con la API de backup, no una copia en caliente sin control.
5. Despliega. Render asigna la URL HTTPS real `onrender.com`; copia la que aparezca en tu panel. Compártela solo tras probar los flujos. Si tienes dominio propio, usa Settings > Custom Domains y configura DNS según instrucciones del proveedor.

Documentación: https://render.com/docs/deploys ; https://render.com/docs/disks ; https://render.com/docs/configure-environment-variables .

## 4. Usuarios y membresías
Cada usuario crea una cuenta y queda pendiente. Inicia sesión como administrador, abre Administración, activa el usuario y asígnale créditos después de verificar su pago por Yape/Plin fuera de la app. Un texto cuesta 1 crédito interno, una imagen 5. Son unidades de acceso, no soles ni equivalencia de facturación API. Los intentos de API fallidos consumen créditos para limitar abuso. El límite global diario se aplica en UTC; no equivale a un tope exacto de dinero. Mantén presupuestos, alertas y límites de uso en OpenAI. Las membresías son manuales: no hay cobro recurrente, verificación automática de correo, recuperación de contraseña, expiración automática o facturación electrónica.

## 5. Uso
- Elige un módulo y escribe el nicho. Adjunta CSV/TXT (hasta 20 KB) o una captura PNG/JPEG/WebP (hasta 4 MB). No adjuntes información personal, credenciales o datos sin autorización.
- Ejecuta, revisa evidencias y exporta TXT o utiliza Imprimir / PDF del navegador. Crear infoproducto produce borradores textuales; no fabrica automáticamente paquetes extensos de PDF o Excel. Revisa el contenido antes de venderlo.
- Calculadoras locales: conservador usa CPC ×1,25 y cierre ×0,7; optimista usa CPC ×0,8 y cierre ×1,3, limitado al 100%. Son supuestos editables en el código. Ventas esperadas pueden ser decimales. El analizador real usa ingresos netos de devoluciones y costos del período. Los indicadores con denominador cero muestran N/D.
- Aprender ejemplos extrae reglas reutilizables; no entrena los pesos de un modelo. Copia las reglas al contexto de otras consultas.
- Meta Ads y WhatsApp: no se publican anuncios ni se envían mensajes automáticamente. Utiliza resultados para implementar manualmente.

## 6. Antes de vender acceso a escala
MVP, no auditoría de seguridad. Implementar verificación de correo, recuperación segura de contraseñas, MFA de administrador, protección anti-bots/rate limit por proxy, políticas de privacidad y términos, borrado completo de cuenta, renovación y cobros, monitoreo de costos, backups probados, base de datos administrada si hay múltiples instancias, y pruebas con carga real. La app almacena emails, hashes de contraseñas, historial textual y créditos; informa esto a tus usuarios y no guardes información sensible en las consultas. Las consultas y adjuntos se envían al proveedor de IA al ejecutar. Cookies de sesión HttpOnly/SameSite y Secure en HTTPS; las claves no se envían al navegador. Sin verificación de email, no asumas que la dirección pertenece al registrante. El registro es abierto y requiere aprobación manual.

## 7. Prueba técnica
`python test_app.py` prueba el flujo local con base temporal y simula respuestas de la API. No requiere claves ni consume créditos externos. Para verificar la integración real, configura una clave propia, ejecuta una consulta y un flyer y revisa el resultado y facturación.
