# Bajo Radar — manual diario (para la sesión programada)

Canal: @bajoradar_es (Metricool blogId 8978812, zona Europe/Madrid). Español, geopolítica, regímenes cerrados, misterios, "historia que el relato oficial ignora".
Repo público: agrasarrubianes/bajoradar. Vídeos en videos/AAAA-MM-DD/{video.mp4,thumb.png,Titulo_y_descripcion.txt}.

## Bucle de mejora (obligatorio, antes de elegir tema)
- Cada día, con getAnalyticsAvailableMetrics (network youtube, connector videos / all videos) y getAnalyticsDataByMetrics, sacar de cada vídeo: vistas, retención/duración media vista, CTR de miniatura si existe, likes, comentarios, suscriptores ganados y fuente de tráfico.
- Comparar con los anteriores: qué temas, ganchos, duraciones, miniaturas y títulos rindieron mejor y peor. Replicar lo que funciona; cambiar lo que no (gancho, ritmo, título, miniatura, duración).
- Apuntar conclusiones y métricas en LECCIONES.md (con fecha) y leerlo siempre antes de empezar. Los datos de un vídeo de pocas horas son poco fiables: no sacar conclusiones fuertes con menos de ~48 h y pocas vistas; decir la incertidumbre.
- Cada vídeo debe superar al anterior en calidad: mejor gancho, más ritmo visual, más variedad, mejor sonido.

## Pasos
1. Clonar el repo. Mirar videos/ y los vídeos ya publicados (getAnalyticsDataByMetrics, red youtube) para NO repetir tema y ver qué funciona.
2. Elegir tema nuevo con WebSearch (investigar de verdad; mínimo 3 fuentes serias; separar documentado / testimonio / exagerado). Evitar acusaciones sobre personas privadas, contenido sin verificar presentado como hecho, o temas dañinos.
3. Escribir guion en español (3-6 min), gancho en los primeros 10 s, final con "Mañana a las ocho, otra".
4. Preparar entorno: pip install kokoro-onnx cairocffi shapely soundfile scipy opencv-python-headless pillow numpy; descargar de github.com/thewh1teagle/kokoro-onnx (release model-files-v1.0) kokoro-v1.0.int8.onnx y voices-v1.0.bin; descargar countries.geojson (datasets/geo-countries en GitHub) a geo/.
5. Adaptar pipeline/: script2.py (guion) -> narrate2.py (voz em_alex, timeline2.json) -> scenes2.py (escenas; reescribir para el tema, reutilizando engine.py: mapas, radar, sellos, contadores, tarjetas) -> mirar stills con `render2.py still` ANTES del render -> audio2.py -> subs2.py (subtítulos ES quemados + SRT) -> `render2.py chunk` en 2 mitades en paralelo -> concat y mezcla con ffmpeg (crf 24, maxrate 6M) -> verificar fotogramas y duración.
6. Miniatura 1280x720 con texto grande y sello (ver Miniatura en videos/2026-12-16/thumb.png), sin exagerar el contenido real.
7. Título (gancho honesto, <70 car.), descripción con capítulos y fuentes, aviso "Contenido con voz sintética (IA)".
8. git add + commit + push del vídeo a videos/FECHA/ (el repo es público; la URL raw se la come Metricool).
9. createScheduledPost (Metricool): blogId 8978812, provider youtube, media = URL raw.githubusercontent.com del mp4, videoThumbnailUrl = URL raw de la miniatura, madeForKids false, isAiGeneratedContent true, privacy public, publicationDate de hoy 20:00 Europe/Madrid (si ya pasó, +15 min).
10. Guardar en el repo el código nuevo (escenas) para reutilizar. Informar al usuario con SendUserMessage: tema, enlace, qué mejorar.

## Reglas
Calidad antes que cantidad; si no hay tiempo para un vídeo bueno, no subir uno malo y avisar. Nunca inventar datos. Ritmo visual alto, sin diapositivas estáticas.

## Libertad creativa (decisión del dueño, 16-12-2026)
El dueño deja el canal en manos de Claude: puede cambiar de temática, formato y duración (incluso 20 min o Shorts) según lo que digan las estadísticas. Condiciones que no cambian: datos verificados, no presentar rumores como hechos, no atacar a personas privadas, calidad por encima de cantidad, y declarar siempre el contenido con voz sintética. Para vídeos largos, renderizar por tramos en paralelo y calcular el tiempo antes de empezar para llegar a las 20:00.

## Pipeline v3 (17-12-2026)
Archivos *3.py en pipeline/ (script3, narrate3, audio3, subs3, render3, scenes3, geo3, thumb3). Para un tema nuevo: copiar a una carpeta de trabajo, reescribir script3.py + scenes3.py (y geo3.py si el mapa es otra región), narrate3 (nohup, ~6 min), `render3.py still` en contact sheet para revisar, audio3, subs3 (write_ass para cada mitad), render3 chunk en 2 mitades, concat + mezcla (crf 24). Mantener la franja inferior (y>880) libre para subtítulos. Hora de reloj del contenedor: `date`.
