p = "/mnt/user/appdata/vidaacast/core/dashboard.html"
h = open(p, encoding="utf-8").read()

guide_es = '''        },
        es: {
          tab: "📖 Guía",
          title: "📖 Guía completa y Preguntas frecuentes",
          cards: [
            { t: "1. Conexión a tu TV Hisense (VIDAA)", b: "En modo de red Docker Bridge (recomendado), <b>Buscar TV</b> está bloqueado. Haz clic en <b>¿No encuentras tu TV? Comprueba su dirección IP</b>, introduce la IP local de tu TV (ej.: <code>192.168.1.50</code>) y pulsa <b>Comprobar IP</b>. Luego pulsa <b>Solicitar código</b> e introduce el PIN de 4 dígitos mostrado en la pantalla del televisor." },
            { t: "2. Uso desde tu smartphone", b: "Escanea el <b>código QR</b> en la parte superior con la cámara de tu teléfono (en la misma red Wi-Fi) para abrir Sidee con tu clave de acceso ya incluida e introducir el PIN frente al televisor." },
            { t: "3. Catálogo oficial y Aplicaciones web personalizadas", b: "Una vez vinculada la TV, se desbloquean las pestañas:<br>• <b>Catálogo oficial:</b> Instala Nuvio, Stremio (versión completa VIDAA TV) o Jellyfin en un clic.<br>• <b>Aplicación personalizada:</b> Añade cualquier web mediante su URL. Para servidores autoalojados (Plex, Emby, Home Assistant…), usa siempre la <b>IP local</b> del servidor (nunca <code>localhost</code>) y un icono directo en <b>HTTPS</b> (<code>.png</code> / <code>.jpg</code>). Usa <b>🔍 Probar</b> antes de instalar." },
            { t: "4. Favoritos persistentes y Gestión de mosaicos", b: "• <b>⭐ Guardar en favoritos:</b> Guarda tus apps personalizadas en tu servidor Unraid para reinstalarlas en 1 clic desde cualquier dispositivo.<br>• <b>Gestionar mosaicos:</b> Lista las aplicaciones instaladas en la TV para abrirlas o eliminarlas a distancia." },
            { t: "5. Modo de red Docker: Bridge vs Host", b: "Por defecto, el contenedor funciona en red aislada <b>Bridge (sidee_net)</b>, lo que requiere introducir la IP de la TV manualmente. Cambiar el contenedor a modo <b>Host</b> en Unraid y quitar <code>patch_disable_find.py</code> reactiva el descubrimiento automático." },
            { t: "6. Solución de problemas y Preguntas frecuentes", b: "• <b>¿No encuentras la TV?</b> Mantén la TV encendida en la misma red local (evita el Wi-Fi de invitados).<br>• <b>¿Conexión rechazada?</b> Si la TV acaba de encenderse, espera un minuto e inténtalo de nuevo.<br>• <b>¿PIN o sesión caducados?</b> Pulsa <b>Solicitar código</b> de nuevo y confirma el nuevo PIN.<br>• <b>¿No aparece el mosaico?</b> Revisa la fila de favoritos en la pantalla de inicio o reinicia la TV.<br>• <b>¿Puedo cerrar Sidee?</b> Una vez instaladas, las apps se abren directamente desde la TV (los servidores autoalojados requieren que Unraid siga encendido)." },
            { t: "7. Televisores compatibles con Sidee", b: "• <b>Sistema requerido:</b> Televisores con <b>VIDAA Smart OS</b> (especialmente <b>VIDAA U6, U7, U8 y U9+</b>) compatibles con emparejamiento PIN y mosaicos web HTML5.<br>• <b>Gamas Hisense compatibles (2022 – 2026):</b> Mini-LED, QLED, OLED y Laser TV con VIDAA — incluyendo <b>U7S Pro, U7Q / U7Q Pro, U8Q, UR8S, UR9S, E7 Pro / E7Q Pro, E8S, U7SE, A7S, A85Q, CanvasTV S7, DécoTV S5</b> y series anteriores U6/U7/U8/A6/A7.<br>• <b>Otras marcas VIDAA:</b> Modelos seleccionados de <b>Toshiba</b> (Europa), <b>Loewe / We. by Loewe</b>, <b>Schneider</b>, <b>Nordmende</b>, <b>Element</b> y <b>Akai</b>.<br>• <b>No compatibles:</b> Televisores con <b>Google TV</b>, <b>Android TV</b>, <b>Fire TV</b> o <b>Roku TV</b>." }
          ]
        }'''

about_es = '''        },
        es: {
          tab: "ℹ️ Acerca de",
          title: "ℹ️ Acerca de Sidee y la Edición Unraid por Sebee",
          cards: [
            { t: "💙 El proyecto original: Sidee (Empi9245 — Licencia MIT)", b: "<b>Sidee</b> es un software libre creado por <b>Empi9245</b> y los colaboradores de Sidee con una filosofía clara: <i>«Tu TV, tu libertad»</i>.<br>• <b>Control 100 % local:</b> Descubrimiento en red local, vinculación segura mediante PIN y comunicación directa MQTT/TLS con televisores <b>Hisense / VIDAA OS</b> sin depender de la nube.<br>• <b>Instalación sencilla:</b> Permite añadir mosaicos de aplicaciones web HTML5 directamente en la pantalla de inicio del televisor." },
            { t: "🚀 Mejoras de esta Edición Unraid — Desarrollada por Sebee", b: "Este proyecto toma el núcleo open-source de <b>Sidee</b> (bajo licencia MIT) y ha sido adaptado y ampliado por <b>Sebee</b> como una solución completa para servidores <b>Unraid</b>:<br>• <b>Contenedor Docker nativo Unraid:</b> Red aislada (<code>sidee_net</code>), variables <code>SIDEE_KEY</code> y <code>SIDEE_HOST</code>, código QR local y scripts automáticos de actualización y restauración.<br>• <b>Modo Oscuro permanente y Temas:</b> Interfaz oscura cómoda con <b>4 temas de color dinámicos</b>, cabecera degradada y registro de actividad armonizado.<br>• <b>Traducción multilingüe completa:</b> Interfaz traducida a <b>5 idiomas</b> (Francés, Inglés, Español, Alemán, Italiano).<br>• <b>Apps personalizadas y Favoritos:</b> Guardado persistente en el servidor, prueba de URL en vivo (<code>🔍 Probar</code>) y vista previa instantánea de iconos HTTPS.<br>• <b>Gestión completa de mosaicos:</b> Lista de aplicaciones instaladas en la TV con apertura y eliminación remota.<br>• <b>Mando a distancia virtual VIDAA:</b> Control total de la TV (cruceta, volumen, canales, multimedia y teclado numérico 0–9) desde PC o móvil.<br>• <b>Guía interactiva integrada:</b> Documentación completa, solución de problemas y lista de televisores compatibles." },
            { t: "📜 Licencia y Atribución", b: "Esta edición respeta íntegramente los términos de la <b>licencia MIT</b> original (<i>Copyright © 2026 Sidee contributors</i>). El crédito del proyecto inicial y el enlace oficial de apoyo de su autor se conservan en el pie de página." }
          ]
        }'''

g_end = '          ]\n        }\n      };\n\n      function setGuideState'
if "es: {" not in h.split("ABOUT_DATA")[0]:
    h = h.replace(g_end, '          ]\n' + guide_es + '\n      };\n\n      function setGuideState', 1)

a_end = '          ]\n        }\n      };\n\n      function setAboutState'
if "es: {" not in h.split("ABOUT_DATA")[1]:
    h = h.replace(a_end, '          ]\n' + about_es + '\n      };\n\n      function setAboutState', 1)

open(p, "w", encoding="utf-8").write(h)
print("OK Langue Espagnole (es) ajoutée")
