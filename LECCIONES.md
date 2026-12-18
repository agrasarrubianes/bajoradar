# Lecciones Bajo Radar

- Canal antes del 16-12-2026 (vídeos de jun 2026): vistas 15–638. El mejor fue sobre CIA/Fidel (638 intentos), luego Corea del Norte (352) y Putin 1999 (170). Temas sobre Taiwan, Xi y China 5000 años rindieron peor (19–56).
- 16-12-2026: primer vídeo con la tubería v2 (Corea del Norte, serie y pena de muerte), programado 20:45. Pendiente medir.

## 17-12-2026 (revisión diaria)
- Metricool (getAnalyticsDataByMetrics, youtube): el canal tiene 5 suscriptores, 0 suscriptores ganados/perdidos en el último mes, ~1–2 vistas/día (YTEV02) y 0 vistas el 17-12. Las métricas por vídeo (YTVP/YTVV: vistas, retención, likes, comentarios) devuelven null o filas vacías, incluso para los vídeos de junio: no hay señal por vídeo disponible vía Metricool. El vídeo de Corea del Norte (16-12, publicado 20:45) lleva <24 h: sin datos. No se puede concluir qué temas/ganchos funcionan; no sacar conclusiones fuertes.
- Sin datos propios, la hipótesis de trabajo sigue siendo la de junio (vistas 15–638): lo mejor fue una historia de "hombre/misterio con gancho concreto" (CIA/Fidel 638); lo peor, temas abstractos (Taiwan, Xi, China 5000 años 19–56). Gancho = cifra o paradoja concreta en los primeros 10 s.
- Pendiente de comprobar (cuando haya >48 h y vistas): CTR de la miniatura y retención de Corea del Norte frente a Bir Tawil (tema nuevo: geografía/paradoja con mapas animados).
- Tema del 17-12: Bir Tawil (Egipto–Sudán), 4:00, 1080p30. Mejoras técnicas vs el vídeo del 16-12: cámara de mapa en movimiento en casi todas las escenas (zoom Egipto-Sudán → Bir Tawil, pantalla dividida 1899/1902, barras y contadores animados, línea de tiempo con flechas), nuevo módulo geo3.py (África NE) y escenas3.py reutilizable.
- Técnica: no poner nada importante en la franja inferior (y > 880 de 1080): ahí van los subtítulos quemados y se pisan. Los polígonos de Bir Tawil/Halaib del vídeo son esquemas aproximados (se rotulan "ESQUEMA · NO A ESCALA"); si hay tiempo, sustituirlos por coordenadas reales.
- Técnica: engine.T falla con tamaño de fuente 0 (OSError ppem); ya hay guarda en engine.py. Kokoro tarda ~6 min en narrar 4 min de guion en 2 CPU: lanzar con nohup y no usar pkill -f con el nombre del script en el mismo comando (mata la propia shell).
- Metricool: el campo videoThumbnailUrl solo se muestra si el canal está verificado; el vídeo mp4 se sube desde la URL raw de GitHub (el repo debe ser público).

## 17-12-2026 (tarde): dirección del dueño
- Pide más Shorts, más duración si conviene y copiar fórmulas que funcionan. Estrategia anotada en RUNBOOK.md (sección "Estrategia de crecimiento y monetización"). Primer día del vídeo 16-12: 2 vistas; hay que atacar la distribución con Shorts diarios.

## 18-12-2026 (revisión diaria)
- Metricool: 6 suscriptores (+1 desde el 16-12), ~1 vista/día; YTVP/YTVV siguen devolviendo null para vídeos (Corea del Norte 16-12: sin métricas por vídeo); sin tráfico por fuente. Bir Tawil (17-12 20:00) y su Short (21:30) figuran PUBLISHED; <24 h, sin datos. Sin señal para decidir tema/formato: se mantiene la hipótesis "paradoja concreta + gancho con cifra".
- WebSearch de tendencias en español devolvió poco útil (listados genéricos); aplicado: gancho en 1 s con cifra/paradoja ("menos de 1 hectárea, cambia de país 2 veces al año"), Short vertical con banderas y mapa en movimiento.
- Tema 18-12: isla de los Faisanes (Bidasoa). Fuentes: Público 01-08-2022, Vozpópuli 30-01-2026, idealista 07-05-2025. Wikipedia no accesible por WebFetch (pide permiso). Datos contradictorios entre medios (350 vs ~370 años): no se da cifra. Vídeo 3:26 (no 8-12 min: no hay material verificado para más; no rellenar). Short 35 s.
- Técnica: pipeline v4 (script4/narrate4/scenes4/geo4/render4/audio4/subs4/thumb4 y short/*_s4). Narrar 3:26 con Kokoro tardó ~2 min con 2 CPU; render en 2 mitades ~8 min; mux con crf 24 ~2 min (lanzar con nohup: los comandos largos en foreground se cortan a 2 min). Glifos como ⇄ no existen en Montserrat: evitarlos.

## 18-12-2026 (noche): primeros datos reales por vídeo (conector Windsor.ai, YouTube)
- Vistas acumuladas (Windsor, 18-12 ~18:00): Short Bir Tawil 1.115 (23 likes, 46 s); "El país que decidió desaparecer" (jun) 353; "1999 Rusia" 170; "CIA 638 intentos" 59; "De dormir en una cueva… a desafiar a EE.UU" 56; "2027: el año que podría partir el mundo" 23; "La Civilización que Sobrevivió a TODO" 19; "Fidel Castro" 15; Corea del Norte (16-12) 2; Bir Tawil largo (17-12) 1.
- CORRECCIÓN: la nota del 16-12 ("vistas 15–638, el mejor fue CIA/Fidel") confundía "638 intentos" (título) con vistas. Lo mejor del archivo de junio es "El país que decidió desaparecer" (353) y 1999 Rusia (170); CIA solo 59.
- EMBUDO ROTO: el Short (1.115 vistas) no llevó vistas al largo de Bir Tawil (1 vista) ni al de Corea del Norte (2). Conversión ≈ 0. Medidas: Shorts-teaser con pregunta abierta, enlace en el primer comentario, "vídeo relacionado" en Studio (manual).
- Retención/tráfico por vídeo en Windsor llegan con 1-3 días de retraso y el plan no permite refresco manual (cache). Para el día en curso usar video_view_count / video_like_count de la tabla "Data - Video".
