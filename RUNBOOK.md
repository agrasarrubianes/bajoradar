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

## Estrategia de crecimiento y monetización (instrucción del dueño, 17-12-2026)
Objetivo del dueño: que el canal monetice y gane lo máximo posible; 2 vistas el primer día le preocupa. Libertad total de formato.
- Problema real: con 5 suscriptores el cuello de botella es la DISTRIBUCIÓN (impresiones), no la duración. Sin tráfico no hay datos.
- Umbrales (verificar en youtube.com/creators/monetization): nivel inicial ~500 suscriptores + 3 vídeos públicos en 90 días + 3.000 h de visualización (12 meses) o 3 M de vistas de Shorts (90 días) = donaciones/membresías; nivel estándar (anuncios) ~1.000 suscriptores + 4.000 h o 10 M de vistas de Shorts. Las condiciones YPP cambian el 1-feb-2027.
- Datos de mercado (vidIQ, primeros 10 vídeos de canales nuevos): mediana de vistas a 30 días: Shorts ~1.300 por vídeo vs ~180–270 en largos; un 21 % de los Shorts supera 10.000 vistas frente al 10 % de los largos. Los largos mejoran con el tiempo (+51 % del 1º al 10º). Metricool: el algoritmo de Shorts domina el descubrimiento; largos 2–4 por semana.
- Plan: 1 Short vertical (9:16, 25–45 s) CADA día para captar suscriptores (gancho en 1 s, bucle, subtítulos grandes, sacados del mejor tramo del largo, enlazando al largo) + 2–3 vídeos largos/semana de 8–12 min (más horas de visualización por espectador). Medir por tipo y quedarse con el que dé más suscriptores por vídeo.
- Riesgo de monetización: YouTube puede considerar "contenido inauténtico/producción masiva" el contenido repetitivo con voz sintética y plantillas. Mitigación: guion propio con investigación y fuentes, variedad de formato, valor añadido real, declarar voz sintética, no clonar vídeos ajenos. NO copiar vídeos de otros: copiar fórmulas (gancho, estructura, ritmo, tipo de tema), nunca contenido.
- Antes de elegir tema: buscar qué está funcionando ahora en español (WebSearch: vídeos/Shorts de geopolítica, misterios, historia con muchas vistas esta semana) y elegir ángulos con demanda de búsqueda; títulos con cifra/paradoja/pregunta.

## Voz (17-12-2026, feedback del dueño: "artificial, asquerosa")
Usar Kokoro FP32 (github.com/thewh1teagle/kokoro-onnx, release model-files-v1.0, archivo kokoro-v1.0.onnx, ~325 MB; guardarlo como models/kokoro-fp32.onnx) con la voz em_santa (elegida por el dueño entre em_alex, em_santa y ef_dora). narrate3.py ya trocea por comas, varía la velocidad ±5 % y mete pausas irregulares; audio3.py quitó el eco metálico y suaviza agudos. El dueño sigue encontrándola artificial: es el techo de un TTS offline gratuito. HuggingFace está bloqueado desde el sandbox (no hay Piper/XTTS). Mejora real = TTS en la nube (p. ej. ElevenLabs/OpenAI TTS) con clave del dueño: proponérselo.
## Shorts (pipeline/short/)
Vertical 1080x1920 con BR_W=1080 BR_H=1920 (engine.py lee esas variables). Scripts script_s/narrate_s/scenes_s/render_s/subs_s/audio_s: contenido importante por encima de y=1250 (subtítulos y UI de Shorts abajo). Programar con youtubeData.type="short".

## Voz: pruebas de TTS sin conexión (18-12-2026)
- Kokoro es-ES es el techo de calidad anterior. Alternativa descubierta: voces Piper (VITS) descargables desde GitHub releases de k2-fsa/sherpa-onnx (tag tts-models): vits-piper-es_MX-claude-high, es_ES-davefx-medium, es_ES-sharvard-medium (2 voces, sid 0/1), es_ES-carlfm-x_low. HuggingFace sigue bloqueado; GitHub no.
- El paquete sherpa-onnx de pip NO fonemiza estos modelos (sin frontend espeak): usar pipeline/piper_run.py (clase Piper: espeak vía espeakng_loader + onnxruntime). Frases sueltas, pausas de 0,35 s entre frases; salida 22050 Hz.
- El 18-12 se enviaron al dueño 5 muestras de la misma frase (Kokoro actual + 4 Piper) para que elija. Hasta que elija, seguir con Kokoro em_santa. Claude no puede oír el audio: la elección es del dueño.
- Pendiente tras la elección: adaptar narrate4.py para usar Piper (misma salida: audio/narration4.wav + timeline4.json).

## VOZ ELEGIDA (18-12-2026): Piper es_ES-davefx-medium
El dueño escuchó las muestras y eligió la nº 3 ("es perfecta"): Piper es_ES-davefx-medium. A PARTIR DE AHORA se usa esta voz, no Kokoro.
- Modelo: curl -L https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_ES-davefx-medium.tar.bz2 | tar xj (carpeta vits-piper-es_ES-davefx-medium/ con es_ES-davefx-medium.onnx y .onnx.json en el directorio de trabajo).
- pip: onnxruntime phonemizer espeakng-loader kokoro-onnx (aporta espeakng-loader) soundfile scipy.
- Largo: `python3 narrate4p.py script4 4` (cambiar script4 por el módulo del guion; genera audio/narration4.wav y timeline4.json; pausas 0,38/0,65/0,75 s). Short: `python3 narrate4p.py script_s4 s 0.1 0.6` (genera narration_s4.wav y timeline_s4.json). Resto del pipeline igual.
- Con esta voz las escenas duran ~10 % menos que con Kokoro: revisar tiempos fijos de las escenas tras narrar.

## Dirección del dueño (18-12-2026): mercado de EE. UU. y nuevas temáticas
- Cada día, antes de elegir tema, revisar con WebSearch qué funciona ahora en YouTube EE. UU. (suelen ir por delante) y en español; analizar fórmulas (gancho 1-3 s, estructura, ritmo, títulos, miniaturas, duración) y adaptarlas al español con tema y fuentes propios. Nunca copiar contenido ni estructura frase a frase. Apuntar hallazgos en LECCIONES.md.
- Ampliar temática a misterios sin resolver y fenómenos paranormales además de geopolítica/historia; quedarse con lo que más rinda. Rigor: separar hechos documentados / testimonios / especulación; sin rumores como hechos; sin acusar a particulares ni explotar casos recientes de víctimas; sin desinformación dañina.
- Meta: monetización cuanto antes (ver umbrales en "Estrategia de crecimiento y monetización").

## Shorts: 2-3 al día (decisión del dueño, 18-12-2026; desde el 19-12)
- 2-3 Shorts diarios (18:00, 21:30 y opcional 13:00 del día siguiente), distintos entre sí; al menos uno teaser del largo con pregunta abierta; los publicados después de las 20:00 llevan firstCommentText con el enlace al largo. Revisar getScheduledPosts antes para no duplicar franjas. Si no hay calidad, menos Shorts y explicarlo.
- Riesgo a vigilar: contenido repetitivo/plantilla puede considerarse "inauténtico" para monetizar: variar gancho, ángulo y diseño.

## Datos de YouTube por vídeo: conector Windsor.ai (18-12-2026)
- Si existen las herramientas mcp__Windsor_ai_for_Social_Media__* (conector "Windsor.ai for Social Media", cuenta YouTube id 224574), usarlas cada día antes de elegir tema: get_data con connector="youtube" y campos de la tabla "Data - Video" (video_title, published_at, video_length, video_view_count, video_like_count, video_comment_count, videourl) para el total acumulado por vídeo, y de la tabla "Video" (views, average_view_percentage, average_view_duration, estimated_minutes_watched, subscribers_gained, creator_content_type) y "Traffic Source" (traffic_source) con date_from/date_to para retención y fuentes (llegan con 1-3 días de retraso). Llamar antes a get_fields si hace falta; solo lectura: NO usar las acciones de escritura (publicar, editar vídeos, borrar comentarios) salvo orden expresa del dueño.
- Si esas herramientas no están (la rutina programada necesita tenerlo añadido como conector), usar Metricool y avisar al dueño de que falta.

## Miniaturas (feedback del dueño 19-12: la del largo de la isla era floja; las de junio eran mucho mejores)
Reglas sacadas de estudios (vidIQ jul-2026, 500 miniaturas "breakout"; Eden, 507.478 vídeos; vidIQ tips 2026) y aplicadas en pipeline/thumb5.py:
- UN solo sujeto grande y recortado de cerca, fondo oscuro con resplandor de color detrás para separarlo; 4-6 palabras en total (el rango con más éxitos en Eden: 4-6), en mayúsculas, sans-serif extra-negrita con contorno negro grueso; una insignia amarilla de una frase corta.
- Caras humanas aparecen en 75-80 % de las mejores (vidIQ); no tenemos fotos libres: usar sujeto ilustrado muy claro. NO descargar fotos de personajes públicos.
- Colores: amarillo, naranja, verde azulado; evitar rojo/blanco/negro de la interfaz de YouTube como colores dominantes. Nada importante abajo a la derecha (duración).
- Comprobar SIEMPRE la versión a 320x180 (móvil) antes de subir (thumb5.py genera thumb5_movil.png). No mucho texto ni ilustraciones recargadas.
- YouTube Studio permite probar hasta 3 miniaturas por vídeo (manual del dueño).
- Cambiar la miniatura de un vídeo ya publicado solo con el visto bueno del dueño (acción de escritura de Windsor youtube_update_video_thumbnail).

## Pipeline "wow" (19-12-2026): escenas data-driven reutilizables
- Largo: copiar pipeline/ a una carpeta de trabajo; escribir script_X.py (SCENES con id + sents) y scenes_X.py (dict SCENES id->función(c,t,ev,sd,geo=None) y sfx_for); `python3 narrate4p.py script_X 4`; render_wow.py/audio_wow.py (cambiar el import de scenes); subs4.write_ass(path,f0) para cada mitad; `render_wow.py chunk f0 f1 out ass` en 2 procesos; concat + mux crf 24. Miniatura: thumb_wow.py (sujeto grande + 2 líneas + insignia).
- Shorts: pipeline/short/scenes_ss.py con variable de entorno SHORT=A|B|C (3 Shorts distintos), script_sA/B/C.py, render_ss.py, audio_ss.py, subs_ss.py; narrar con `narrate4p.py script_sX s 0.1 0.6` en carpeta propia por Short (comparten nombres de salida).
- Reloj del contenedor: `date` avanza más despacio de lo previsto; mira siempre `date` antes de programar. El primer Short del día (18:00) no puede llevar el enlace del largo (aún no existe): se añade con send_later a las 20:15.

## Instrucción del dueño (19-12-2026, tras ver el largo de la señal Wow!): largos de ~10 min
- A partir de ahora los vídeos largos duran ~10 min (9-11), no 3-4. El dueño valoró mal el largo de 3:44.
- Consecuencias: elegir temas con material verificable para 10 min (mínimo 5-6 fuentes serias, varios actos: contexto, hechos, versiones/hipótesis, qué se sabe hoy, qué sigue abierto); no rellenar con repeticiones; más escenas distintas (≈25-30 sentencias por acto largo → ~90-110 frases), ritmo visual alto, capítulos en la descripción.
- Tiempos: narrar ~10 min con Piper tarda ~4-5 min; render 1080p30 de 10 min en 2 procesos ≈ 20-25 min (mejor 3-4 trozos secuenciales/2 en paralelo); mux ≈ 5 min. Empezar el largo a primera hora y programar a las 20:00 con margen.
- Los Shorts siguen siendo 25-45 s. Si no hay material suficiente para 10 min de calidad, no inflar: avisar al dueño y elegir otro tema.

## Notas técnicas 20-12-2026
- Largo de 10 min: pipeline en pipeline/*_dya.py (script_dya, scenes_dya, render_dya, audio_dya, thumb_dya). Narrar (<1 min), render en 2 mitades (~15-20 min con 2 CPU), concat+mux `-crf 24 -maxrate 3M` (~64 MB para 10 min; GitHub admite <100 MB).
- Shorts: pipeline/short/scenes_sd.py (SHORTX=dance|dya|hess) + runshort.sh (audio, subs, render, mux). Recomprimir con `-crf 25 -maxrate 3M` antes de subir (crf 20 daba 57 MB).
- Segundo paso diario: tras las 20:00, updateScheduledPost con firstCommentText (URL del largo) en los Shorts posteriores.

## Notas técnicas 21-12-2026
- Largo de 9:25 (Mary Celeste): pipeline/*_mc.py (script_mc, scenes_mc, render_mc, audio_mc, thumb_mc). Flujo: narrate4p (<1 min) -> stills en contact sheet (22 escenas) -> audio -> subs4.write_ass(f0) -> 2 mitades en paralelo (~25 min con 2 CPU, el ffmpeg crf 19 es el cuello) -> concat + mux crf 24 -maxrate 3M (~6 min, 47 MB). Si hay que corregir una escena: renderizar solo 0..K (K = fotograma clave de a.mp4 vía ffprobe) y concatenar h.mp4 + `-ss K/30 -c copy` del resto, sin repetir la mitad.
- Shorts: pipeline/short/scenes_sm.py (SHORTM=M|N|V) + render_sm/audio_sm + runsm.sh (carpeta por Short en /home/claude/work/sK, copiando todos los .py y enlazando el modelo Piper). Final con crf 25 -maxrate 3M: 2-3 MB.
- El reloj `date` coincide con el de Metricool (creationDate): sí se puede confiar en él para programar.
- Metricool: los Shorts y el largo de hoy usan raw.githubusercontent.com/agrasarrubianes/bajoradar/main/videos/<carpeta>/video.mp4 tras git push a main (rama main, no detached).

## Notas técnicas 22-12-2026
- Largo de 12:00 (Roanoke): pipeline/*_rk.py (script_rk, scenes_rk, render_rk, audio_rk, thumb_rk). Narración Piper <1 min; 2 mitades en paralelo (~20 min con 2 CPU; la mitad con más tarjetas va más lenta), concat+mux crf 24 -maxrate 3M (~10 min, 58 MB; GitHub avisa >50 MB pero admite <100 MB). La URL raw tarda ~1 min en servir un archivo nuevo (404 al principio): comprobar con curl -r 0-99 antes de programar.
- Shorts: pipeline/short/scenes_sr.py (SHORTR=R|F), runsr.sh K. subs_ss.py corregido: ya no parte líneas >28 caracteres (se cortaba el primer subtítulo).
- Conflicto de push: otra sesión puede editar LECCIONES.md; hacer git pull --rebase y conservar ambos bloques.
- Embudo: send_later 20:15 para añadir firstCommentText con el enlace del largo al Short de las 21:30.

## Decisión del dueño (23-12-2026)
Tras ver que las vistas de los Shorts bajan: mantener 2 o 3 Shorts al día, los que Claude vea convenientes (calidad antes que cantidad). Aplicar el filtro de gancho de LECCIONES (cifra/paradoja + persona o conflicto, comprensible sin conocer el caso) y variar la plantilla visual. Los largos se mantienen según los datos.

## Notas técnicas 23-12-2026
- Largo de 10:05 (Somerton): pipeline/*_sm2.py (script_sm2, scenes_sm2, render_sm2, audio_sm2, thumb_sm2). Narración Piper <1 min. Las escenas con `sea()` (playa) son ~4× más lentas que las de tarjetas: repartir el render en 3 trozos de duración desigual (p. ej. 0-4540, 4540-9083, 9083-fin) en vez de 2 mitades, y no lanzar los Shorts a la vez (con 4 procesos la carga llega a 12).
- Shorts: pipeline/short/scenes_so.py (SHORTO=O|S) + runso.sh K (carpeta /home/claude/work/sK con todos los .py y el modelo Piper enlazado). Cada Short tarda <5 min.
- Embudo: send_later 20:15 para añadir firstCommentText al Short de las 21:30 (post uuid anotado en la tarea).
