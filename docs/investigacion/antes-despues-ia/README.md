# Videos de antes y después de rehabilitación dental con IA: investigación completa y traspaso

Documento de traspaso para continuar en otro chat. Recoge **todo** lo investigado y producido en la sesión del 8 y 9 de diciembre de 2026: análisis de referencia, herramientas, prompts, montaje, errores y reglas.

**Leyenda de confianza** (cuando importa):
- **[medido]**: lo comprobé con datos o herramientas en esta sesión.
- **[declarado]**: lo dice la fuente (la creadora, su web, la documentación del modelo).
- **[recomendación]**: es mi criterio, no lo verifiqué aquí.
- **[verificar]**: hay que revisarlo antes de usarlo (por ejemplo, normas legales que cambian).

---

## 0. Mapa de archivos

Todo está en el repo `isacko27/DentalGrowth`, rama `claude/video-creation-analysis-h50rh0`.

| Ruta | Contenido |
|---|---|
| `docs/investigacion/kriss-udalykh/README.md` | Informe original del reel de referencia (perfil, métricas, análisis fotograma a fotograma, sonido, tipografía, fórmula, publicación). **Leerlo junto con este documento.** |
| `docs/investigacion/kriss-udalykh/img/implantes_storyboard.jpg` | Storyboard del reel de implantes de referencia |
| `docs/investigacion/kriss-udalykh/img/carillas_storyboard.jpg` | Storyboard del reel de carillas de referencia |
| `docs/investigacion/kriss-udalykh/img/ortodoncia_storyboard.jpg` | Storyboard del reel "AI Before/After braces" de referencia |
| `docs/investigacion/kriss-udalykh/img/implantes_espectrograma_audio.png` | Espectrograma del audio de referencia |
| `docs/investigacion/kriss-udalykh/img/implantes_cierre_texto.png` | Detalle de la tipografía del cierre de referencia |
| `docs/investigacion/kriss-udalykh/piloto/piloto_all-on-4_v1.mp4` | Nuestro piloto v1 (Hailuo, 4 clips) |
| `docs/investigacion/kriss-udalykh/piloto/piloto_all-on-4_v2.mp4` | Nuestro piloto v2 (Hailuo, sonido real) |
| `docs/investigacion/antes-despues-ia/README.md` | **Este documento** |
| `docs/investigacion/antes-despues-ia/PROMPTS.md` | **Los 30 prompts exactos**, con modelo, parámetros, imágenes de entrada y job ID resultante |
| `docs/investigacion/antes-despues-ia/videos/v3_final_editado.mp4` | **Piloto v3 final** (Seedance 2.5 1080p + edición + sonido), 13,5 s |
| `docs/investigacion/antes-despues-ia/videos/v3_seedance_crudo_1080p.mp4` | El plano de Seedance sin editar (12 s, 1080×1920, 24 fps, con su audio nativo) |
| `docs/investigacion/antes-despues-ia/videos/borrador480_*.mp4` | Los 6 borradores de Seedance a 480p (d0–d3: solo arcada inferior; f0, f1: ambas arcadas) |
| `docs/investigacion/antes-despues-ia/fotogramas/*.jpg` | Todos los fotogramas clave (base0, base1, k1–k4, m0, m3, f0–f2) y el cierre y la marca de agua (png) |
| `docs/investigacion/antes-despues-ia/scripts/` | `cards.py` (cierre y marca de agua), `retime.py` (aceleración suave), `finish.sh` (cola con zoom en S y superposiciones), `mix3.py` (sonido sincronizado por eventos), `mix_v2.py`, `edit_v1.sh`, `edit_v2.sh`, `edit_v3.sh` |
| `docs/investigacion/antes-despues-ia/analisis/` | Hojas de contacto, conteo de implantes, eventos con marca de tiempo y sincronía del audio |

> Los scripts usan rutas absolutas del entorno de nube (`/tmp/claude-0/s/882392115494/scratchpad/...`). En otra máquina hay que cambiar la variable `B` o las rutas del principio de cada script.

---

## 1. Objetivo

**Qué video se quería lograr.** Un reel vertical 9:16 de 12 a 18 s que muestra un tratamiento dental completo (rehabilitación con implantes) **en un solo plano continuo**, sin voz ni música, con un sonido para cada acción, y que cierra con la sonrisa final y un título editorial. El modelo es el reel "Dental implants in one shot" de @kriss.udalykh.

**Para qué.** Hay dos usos que **no se deben mezclar**:
1. **Vender Dental Growth a clínicas** (el uso del piloto). Es un anuncio conceptual con paciente de IA, para mostrar lo que la agencia puede producir. Va en las redes de Dental Growth y en la prospección. CTA tipo "escribe SONRISA". Lleva la etiqueta "Generado con IA · anuncio conceptual · no es un resultado clínico".
2. **Que la clínica consiga pacientes** (el uso del siguiente chat, "rehacer los videos de antes y después de rehabilitación"). Aquí el resultado que se muestre **tiene que ser real**: fotos o videos del antes y el después de un paciente real, con consentimiento firmado. La IA solo puede **explicar el procedimiento** (la parte del medio), con la etiqueta "recreación con IA". Ver la sección 8.

**Pedido del usuario.** "Animaciones suaves como la seda, con curvas de movimiento parabólicas o en S". Sin cortes. Sonidos que coincidan con lo que pasa. Sin momentos muertos. Paciente coherente y procedimiento clínicamente correcto.

---

## 2. Referencias analizadas

Detalle completo en `docs/investigacion/kriss-udalykh/README.md`. Aquí van los datos clave y las conclusiones técnicas.

### 2.1 "Dental implants in one shot", @kriss.udalykh (referencia principal)

- **Enlace:** https://www.instagram.com/reel/DgYGxqNToUl/ (publicado el 30 de noviembre). Tiene restricción de edad en Instagram, probablemente por la escena "quirúrgica" **[medido: los scrapers normales no lo descargaban; solo `seemuapps/instagram-video-downloader` en Apify]**.
- **Archivo:** 720×1280, **24 fps** (no 30), 414 fotogramas, 17,25 s, H.264 ~1,6 Mbps, AAC 44,1 kHz **[medido]**. El usuario pidió revisarlo "a 30 fps": convertir 24 a 30 solo duplica fotogramas, así que se analizaron los 414 originales uno por uno.
- **Rendimiento:** 139.809 reproducciones, 1.614 likes y 334 comentarios **[medido con Apify]**. Es entre 10 y 100 veces más que el resto de su cuenta (carillas 32.827, braces 11.845, inmobiliaria 1–3 mil).
- **Técnica:** un solo plano continuo de 0 a 13,2 s, hecho con clips de IA encadenados (el último fotograma de uno es el primero del siguiente). Tiene **un único corte duro, en el segundo 13,25**, para el antes y después del cierre.
- **Ritmo en dos tiempos:**
  - 0–4,5 s: procedimiento a ~1 acción cada 0,4 s, casi seguro acelerado.
  - 4,7–13 s: lento y emocional, casi en silencio.
- **Mapa de escenas** **[medido]**:

| Tiempo | Qué pasa | Cámara | Sonido |
|---|---|---|---|
| 0,00–0,29 | Gancho: un implante gigante entra a cámara por la derecha | Fija → empieza a entrar | Whoosh + clic |
| 0,29–0,50 | Se coloca en la arcada inferior sin dientes | Dolly-in rápido | — |
| 0,50–2,42 | Implantes que se atornillan (macro); 4 implantes superiores a la vez | Macro, barridos | Un "ting" metálico por implante |
| 2,46–2,79 | Se aleja a la cara: ojos muy abiertos | Pull-back rápido | Whoosh |
| 2,79–3,50 | La prótesis inferior sube volando y encaja; la superior entra por la derecha | Fija | Clic por prótesis |
| 3,50–4,30 | Perfil 3/4 sonriendo con el separador | Órbita | Golpe |
| 4,33–4,70 | **El separador sale volando hacia la cámara** (hace de transición) | Fija | Whoosh grave |
| 4,70–9,00 | Frontal neutro → sonrisa → juega con los labios, guiña | Fija | **Silencio total** en dos tramos |
| 9,25–10,70 | Push-in a macro de los dientes con **destello** | Dolly-in | Whoosh ascendente + brillo agudo |
| 10,70–13,21 | Pull-back al plano general | Pull-back | Booms graves |
| **13,25** | **Corte duro**: retrato neutro, boca cerrada | Fija | Impacto fuerte |
| 14,50–17,25 | Sonríe y **entra el título** | Fija | Segundo impacto + destello |

- **Sonido** **[medido con espectrograma y volumen cada 0,05 s]**:
  - Sin voz y sin música.
  - "Tings" metálicos con armónicos en ~1,8 / 3,1 / 5,4 kHz.
  - Whoosh en cada movimiento de cámara.
  - Silencios de −60 dB entre 4,8–5,8 s y 6,8–9,0 s.
  - Brillo agudo sostenido de 5–10 kHz sobre los dientes.
  - Booms en el pull-back, el corte y la revelación.
  - Regla: **una acción = un sonido; el silencio prepara la revelación**. Su web lo resume: "No words, no music, just a sound for every action. Clear in any country".
- **Textos en pantalla:**
  - Durante todo el video, marca de agua pequeña centrada abajo: `■ KRISS UDALYKH · AI GENERATED`.
  - En el cierre:
    - "dental implants" (sans condensada en negrita, blanca)
    - "in one shot" (serif itálica)
    - una línea roja
    - "your real before & after can become a film like this" (serif itálica)
    - `[ ai model · not a clinic result ]` (monoespaciada)
    - `■ KRISS UDALYKH · AI GENERATED · CONCEPT AD`
  - Es un **sistema de marca** que repite en todos sus reels dentales.
- **Paleta:** fondo negro puro, una luz principal suave y cálida, piel, rosa de encía y metal. Se ve premium y clínico.
- **Errores de IA que se cuelan** **[medido]**:
  - 9,3–9,6 s: dedos deformados.
  - 12–13,2 s: manchas blancas.
  - El número de implantes cambia entre planos.
  - El público general no lo nota; **un odontólogo sí**.
- **Por qué funciona:**
  1. Gancho en el fotograma 0: algo vuela hacia la cámara.
  2. El procedimiento real comprimido da sensación de "proceso".
  3. El contraste entre ritmo rápido y lento, más el silencio, crea tensión.
  4. La reacción humana genera emoción.
  5. El plano de "producto" (macro con brillo) muestra el resultado.
  6. Al no tener idioma, sirve en cualquier país.
  7. El CTA con palabra clave ("SMILE") genera comentarios y DMs (ManyChat) que empujan el algoritmo.
  8. Pide "envíaselo a un dentista", y que lo compartan por DM pesa mucho en Reels.
- **Copy y estrategia de publicación:**
  - CTA con palabra clave en la primera línea.
  - Una frase que explica qué es.
  - "Know a dentist who needs this? Send it to them."
  - Aviso legal de IA.
  - Solo 5 hashtags.
  - Comentario fijado en español (dos mercados con un post).
- **Quién comenta** **[medido en 45 comentarios]**: casi todos escriben "SMILE". Solo ~6 parecen dentistas; la mayoría son diseñadores, agencias y creadores de IA.

### 2.2 "Veneers in one shot", @kriss.udalykh (DgQbCDtNFO4)
- 18,9 s, 32.827 reproducciones **[medido]**. Modelo: mujer de ~30 años.
- **Gancho:** dientes amarillos o rotos en primer plano.
- **Procedimiento:** escáner intraoral con hologramas azules → guía de colores → carillas que vuelan a su sitio → lámpara de polimerizar.
- **Emoción:** duda (ceño) → se mira al espejo y guiña.
- **Cierre:** misma plantilla ("veneers / in one shot").

### 2.3 "AI Before/After braces", @kriss.udalykh (DYAMG51tJxn, reel fijado)
- 16,8 s, 11.845 reproducciones **[medido]**. Modelo: mujer de ~30 años.
- **Gancho:** sonrisa torcida con separador.
- **Procedimiento:** escáner → brackets → vista oclusal → arco → alineador.
- **Cierre:** sonrisa final con brillo.
- Es el más parecido a un **antes y después clásico**, y rinde 12 veces menos que el de implantes "in one shot".

### 2.4 Fórmula común de sus reels dentales (≈17 s)
1. 0–1 s, **gancho visual** (el "antes" extremo o un instrumento entrando a cámara).
2. 1–5 s, **procedimiento comprimido**: 4–6 pasos, un sonido cada uno, en un solo plano.
3. 5–9 s, **reacción humana**, lenta y en silencio.
4. 9–12 s, **plano de producto**: macro de dientes con destello.
5. 12–13 s, **pull-back** al plano general.
6. 13–17 s, **cierre**: antes y después + título editorial + aviso de IA.

### 2.5 Su negocio (contexto de precios)
- Cobra 350 € por un video de 15–20 s 9:16 1080p, 900 € por 3 y 1.300 € por 5. Extras: voz +50 € y 16:9 +50 € **[declarado en ai-studio-kris.com]**.
- Cobra 50 % por adelantado y aprueba guion y un fotograma clave antes de producir.
- Su proceso, según declara:
  1. Guion segundo a segundo.
  2. Personajes de IA.
  3. Fotos de IA.
  4. Cámara (escena en 3D si el movimiento es complejo).
  5. Efectos.
  6. Sonido por acción.
  7. Montaje, eligiendo la mejor de 3–10 tomas por plano.
- Herramientas que declara: Nano Banana, Seedance, Seedream, Kling, Veo, Wan, ElevenLabs, entre otras. Es creadora de Higgsfield y de Luma.

---

## 3. Técnicas de antes y después (transiciones)

Lo **medido** sale de las referencias. La valoración es **[recomendación]**.

| Técnica | Cómo es | Dónde lo vi | Ventajas | Riesgos | Recomendación |
|---|---|---|---|---|---|
| **Plano único continuo ("one shot")** | El procedimiento ocurre en un solo plano: el antes se transforma en el después sin cortes | Kris (implantes, carillas) y nuestro v3 | El que mejor rinde con diferencia (139 mil vs 12 mil). Cuenta un proceso, no solo un resultado | Si el resultado se presenta como real, es engañoso. Hay que validar la anatomía | **El mejor para el anuncio conceptual y para explicar el procedimiento.** Para pacientes reales: IA solo en la parte del medio |
| **Corte duro + impacto sonoro** | Corte seco del antes al después, con un boom | Kris, segundo 13,25 | Simple; el golpe marca la revelación | Por sí solo es "un antes y después más" | Usarlo **solo una vez**, para el momento de revelación |
| **Objeto que tapa la cámara (transición oculta)** | Un objeto cruza la cámara y "limpia" el plano: el separador vuela hacia la cámara | Kris, 4,33–4,70 s | Une dos tomas sin que se note | Si la IA deforma el objeto se ve raro (nuestra v1: el separador "flotaba") | Muy recomendable. Con IA, que lo haga una **mano** (Seedance lo hizo bien en v3) |
| **Morph (transformación de IA)** | La cara o la boca se transforma poco a poco del antes al después | Así trabaja Seedance entre fotogramas inicial y final | Muy fluido | Con fotos reales **inventa los pasos intermedios** y puede cambiar la cara | Bien para conceptuales. Con pacientes reales, solo si el antes y el después son fotos reales y el morph es corto y lleva etiqueta |
| **Split screen (pantalla partida)** | Antes y después lado a lado | No lo usan las referencias | Comparación clara | En **Meta Ads** los antes y después lado a lado de procedimientos estéticos suelen ser rechazados **[verificar]**. En 9:16 queda pequeño | Evitar en anuncios pagados. Aceptable en orgánico |
| **Slider / barrido (wipe)** | Una línea recorre la imagen revelando el después | No lo usan las referencias | Muy legible, sensación de "revelación" | Mismo problema que el split en Ads **[verificar]**. Necesita antes y después **alineados** (misma cara, encuadre y luz) | Bueno en orgánico con casos reales alineados. Hacer la línea con curva en S (ease-in-out) |
| **Zoom / push-in con revelación** | La cámara entra a la boca (antes), sale y ya está el después | Kris 9,25 s y nuestro v3 | Fluido, cinematográfico | — | **Recomendado.** Es lo que da la sensación de "seda" |
| **Match cut por la boca** | Se corta del antes al después con la boca en la misma posición y tamaño | — | Con fotos reales queda limpio | Hay que alinear con precisión | Recomendado para casos reales: alinear por ojos y comisuras, y añadir un flash o whoosh de 2 cuadros |

**Mi recomendación para "rehacer los videos de antes y después de rehabilitación" con casos reales:**
1. Gancho con el **antes real** (foto o video del paciente, con consentimiento).
2. **Push-in** hacia la boca.
3. Procedimiento como **recreación con IA**, etiquetada, en un solo plano y comprimido.
4. Pull-back que sale al **después real** (alineado con el antes) usando una **transición oculta** (mano que retira el separador u objeto que cruza la cámara).
5. Corte final con impacto y cierre.

Para Meta Ads: preparar también una versión **sin antes y después explícito**: proceso + resultado, sin comparación lado a lado.

---

## 4. Herramientas y modelos

Los precios están **[medidos]** en la cuenta del usuario vía la API (MCP) de Higgsfield, el 9 de diciembre de 2026. Plan del usuario: **Higgsfield Ultra** (3.000 créditos de suscripción).

### 4.1 Lo más importante sobre costos
- **Las generaciones gratis y los modelos "UNLIMITED" de la web NO se pueden usar desde la API/MCP** **[medido]**:
  - `soul_2` con `use_free_gens` da error: "Free generations can be spent only on Higgsfield Isekai (cameo)".
  - `nano_banana_pro` y `seedance_2_0` con `use_unlim` dan error: "Unlimited generations are part of the Higgsfield free trial".
  - El usuario tiene en la **web** 9.575 generaciones gratis de Soul 2.0 e ilimitados en Seedream 5.0 Pro, FLUX.2 Pro, Nano Banana, Nano Banana Pro, GPT Image 2.6 Flare y Auto (capturas del usuario). **Solo valen en la web.**
  - **Flujo correcto:** el usuario genera personaje y fotogramas clave **en la web** (gratis) y luego se suben con `media_upload` / `media_confirm` para animarlos por API.
  - El usuario propuso:
    1. Crear el personaje desde varios ángulos con un modelo ilimitado.
    2. Darle "Create character" en Soul 2.0.
    3. Con ese personaje, hacer todos los fotogramas clave.
- **El video de Seedance siempre cuesta créditos** por API. El "200 videos" del plan es una estimación de marketing (3.000 créditos / ~15 créditos por video barato).

### 4.2 Modelos de imagen

| Modelo (ID en API) | Para qué lo usé | Costo API | Qué hizo bien | Qué hizo mal |
|---|---|---|---|---|
| **Higgsfield Soul V2** (`soul_2`) | Paciente base desde texto (9:16, count 2) | **0,12 créditos/imagen** | Retrato fotorealista muy creíble, luz premium, fondo negro | Solo texto a imagen en este uso. En la web tiene "Create character" para fijar la identidad (no lo usamos) |
| **Seedream 5.5** (`seedream_5_5`, rol `image_references`) | Todos los fotogramas clave por edición de la imagen base | **1,5 créditos/imagen** | Mantiene cara, pelo, barba, ropa y encuadre al editar. Pone el separador. Hace macros de boca coherentes con la misma barba y labios. Cuenta bien los implantes (4 o 4+4) | Un K1 salió "sin dientes" pero con encías tipo dentadura. Hay que **revisar cada imagen** |
| Nano Banana Pro (`nano_banana_pro`) | Solo cotizado: 2 créditos | 2 créditos | — | No probado |

### 4.3 Modelos de video

| Modelo (ID en API) | Ajustes usados | Costo API | Bien | Mal |
|---|---|---|---|---|
| **MiniMax Hailuo 02** (`minimax_hailuo`, variante `minimax`) | 6 s, 768p, `start_image` + `end_image` | **6 créditos/clip** | Barato. Respeta primer y último fotograma. Bueno para clips con **un solo movimiento** | Con saltos grandes entre fotogramas inventa cosas raras (prótesis que sube desde abajo de la pantalla, separador flotando, 5 implantes en vez de 4). Sin audio. Encadenar 4 clips deja uniones visibles |
| Hailuo variante `minimax-2.3` | — | 6 | — | **No acepta `end_image`** (error 422) |
| **Seedance 2.5** (`seedance_2_5`, `mode: omni_reference`) | 12–15 s, 9:16, `start_image` + `end_image` + hasta 30 `image_references`, `generate_audio: true`, `draft: true` para 480p y luego `draft_job_id` + `resolution: 1080p` + `bitrate_mode: high` | **Borrador 480p: 36 (12 s) / 45 (15 s). Final 1080p: 192 (12 s) / 240 (15 s)** | **Un solo plano de 12 s sin cortes** (verificado con detección de escenas). Sigue un **guion con tiempos dentro del prompt** (0–1,5 s…, 3–6 s…). Respeta inicio y final. Cámara con aceleración y frenado suaves cuando se pide. Hizo una **mano enguantada que quita el separador** de forma natural. El 1080p sale **idéntico** al borrador (mismo movimiento y tiempos) | No respeta números exactos: pidiendo 4 implantes por arcada **puso 6** (All-on-6). Deja tramos casi quietos ("momentos muertos") entre acciones. Su audio nativo sale muy bajo (−34 dB de media) y poco útil. 1 de 4 borradores tuvo un corte |
| Seedance 2.0 (`seedance_2_0`) | Solo cotizado | 1080p std 15 s: 180 | — | No probado. Acepta hasta 9 imágenes y 15 s |
| Seedance 2.5 Flash, Seedance 2.0 Mini | No usados | — | — | Solo 480/720p |

### 4.4 Sonido

| Herramienta | Uso | Costo | Bien | Mal |
|---|---|---|---|---|
| **ffmpeg `aevalsrc`/`anoisesrc`** (efectos sintéticos) | v1: ting, whoosh, boom, sparkle, snap generados con código | 0 | Rápido | **Suenan electrónicos y falsos**. El usuario lo notó enseguida. No usar |
| **Epidemic Sound vía Higgsfield** (`search_sound_effects` → `preview_sound_effect` → `download_sound_effect`) | v2 y v3 | Incluido (sin créditos) | Librería profesional con licencia. Muy buena calidad | Una descarga cubre **un track en un video**: hay que volver a descargar para cada video nuevo. Los enlaces caducan (~1 h en calidad alta). Hubo que permitir el host `pdn.epidemicsound.com` en la red del entorno |
| Audio nativo de Seedance | v3 (no usado en la mezcla final) | Incluido | Va sincronizado con la imagen | Muy bajo y poco definido. Mejor diseño de sonido propio |

**Efectos de Epidemic usados** (ID exacto, título y uso):

| Archivo | ID | Título | Uso |
|---|---|---|---|
| tick | `epidemic_sound:d06f47c7-7d7c-42cf-9336-0ba36b14a076` | Mechanical, Click, Click, Metal, Tiny, High | Cada implante (primer clic, 0–0,12 s) |
| drill | `epidemic_sound:d714ba52-c5ef-464a-bb8d-0f4dfecd0f90` | Tools, Power, Drill, Servos, Motor, Short, Normal Speed | Motor al empezar cada tanda de implantes (0–0,7 s) |
| screw | `epidemic_sound:4ac478e9-e756-4ab3-b42d-4953516ca989` | Tools, Hand, Precision Screwdriver, Screw, Tighten, Small Screw, Metal Squeak | Atornillado (tramo 1,80–2,75 s), en v2 |
| click | `epidemic_sound:6475a6c0-c627-43a3-8b43-3b30b6710023` | Mechanical, Click, Button, Small, Plastic 02 | Encaje de prótesis (tramos 0,22–0,32 y 0–0,05) |
| whooshlow | `epidemic_sound:460b3ae4-040a-4bf7-ab61-e1ee25986f5b` | Swooshes, Whoosh, Short, Low, Dry 01 | Entrada de cámara y prótesis |
| whoosh | `epidemic_sound:68ab0213-3a72-4e7d-9985-76dc768c2182` | Fire, Whoosh, Quick Title Whoosh | Movimientos de cámara (acercar y alejar) |
| boom | `epidemic_sound:6d82b75c-2d2f-40b3-9e1b-4d822c1173d5` | Designed, Boom, Low Hit | Encajes (suave) y entrada del cierre |
| sparkle | `epidemic_sound:ec863bd3-4878-4ca6-9224-c8fd644a3a12` | Magic, Shimmer, Spell, Cast, Dispel Magic, Cleanse, Twinkle, Glimmer, Short 05 | Dientes nuevos y sonrisa |
| room | `epidemic_sound:11933b17-3971-4036-8b5a-ce7aa03e5c1e` | Ambience, Room Tone, Very Quiet, Classroom A | Ambiente de consultorio de fondo (desde el segundo 10) |

Otros encontrados y no usados: "Tools, Power, Mini Drill, Bocsh…" (`efa9e654-fbf0-40f9-a67b-86d6df5dee23`), "Designed, Boom, Cinematic, Deep, Boom, Impact" (`2f0a40ab-f23a-4927-a911-1d70459d52e7`), "Swooshes, Whoosh, Hard, Impact, Short" (`35e5d4a6-38e2-4aeb-8540-e415b3e85b83`).

Modelos de audio por API que existen pero no sirven para efectos generales: `mirelo_text_to_audio` ("Game pipeline only"), ElevenLabs Music, Seed Audio (voz).

### 4.5 Otras herramientas
- **Apify**: para Instagram, que está bloqueado en el entorno de nube.
  - `apify/instagram-scraper` (perfil, posts, comentarios)
  - `apify/instagram-reel-scraper` (métricas, transcripción, video)
  - `seemuapps/instagram-video-downloader` (el único que bajó el reel con restricción de edad)
  - `apify/rag-web-browser` (webs de la creadora)
- **ffmpeg**: extraer fotogramas, detectar cortes (`select='gt(scene,0.12)'`), medir movimiento (`tblend=all_mode=difference,signalstats`), `silencedetect`, `volumedetect`, `showspectrumpic`, `showwavespic`, hojas de contacto con `tile`, `minterpolate`, `zoompan`, overlays, `amix` y `alimiter`.
- **Python + Pillow**: tarjetas de cierre y marca de agua (`cards.py`).
- **Red del entorno de nube**: se permitieron `api.apify.com`, `d8j0ntlcm91z4.cloudfront.net` (descargas de Higgsfield) y `pdn.epidemicsound.com`.

### 4.6 Créditos gastados (Higgsfield) **[medido con `transactions`]**

| Fase | Detalle | Créditos |
|---|---|---|
| v1 | 2 Soul (0,24) + 4 Seedream (6) + 4 Hailuo (24) | ~30 |
| v2 | 2 Seedream (3) + 4 Hailuo (24) | 27 |
| v3, ronda 1 (solo arcada inferior, **error clínico**) | 4 borradores Seedance (45+45+36+36 = 162) + 1080p de d2 (192, **desperdiciado**) | 354 |
| v3, ronda 2 (ambas arcadas) | 3 Seedream (4,5) + 2 borradores (72) + 1080p (192) | 268,5 |
| **Total** | | **~680** (saldo final 2.491,24 de 3.113,74) |

**Lección de costos:**
1. Validar la **coherencia clínica en los fotogramas clave antes** de animar. El error de la arcada superior costó 354 créditos.
2. Hacer **2 borradores**, no 4.
3. Pasar a 1080p **solo** el borrador aprobado por el usuario.

---

## 5. Prompts exactos

**Todos los prompts, completos y sin editar, están en `PROMPTS.md`** (30 generaciones), con modelo, parámetros, imágenes de entrada y resultado. Aquí van los que **mejor funcionaron**.

### 5.1 Paciente base (Soul 2): funcionó muy bien
```text
Photorealistic studio portrait of a 55-year-old Latino man with short salt-and-pepper hair and a trimmed grey beard, wearing a plain black t-shirt, sitting upright in a black leather dental chair whose headrest is visible behind his head. Pure black seamless background, single soft warm key light from the front-left, subtle rim light, premium clinical advertising look. Frontal, centered, head and upper chest in frame, calm neutral expression, mouth closed, looking straight into the camera. Sharp 85mm lens detail, natural skin texture, no text.
```

### 5.2 Fotogramas de edición (Seedream 5.5, `image_references` = imagen anterior): funcionaron
Patrón que funciona: **"Same exact photo, same framing, … Now … Everything else unchanged."** y decir el **número exacto**.

F0, frontal sin dientes en ambas arcadas (a partir de K1):
```text
Extreme frontal macro close-up of this same man's wide-open mouth held by the same black cheek retractor, camera straight in front at mouth height, the mouth fills most of the vertical frame. He is completely toothless in BOTH arches: the upper gum ridge and the lower gum ridge are smooth, healthy pink and continuous, with no teeth, no holes, no metal. Tongue visible, gray stubble beard around the lips, dark background, soft clinical studio light, realistic dental photography, sharp focus.
```
F1, implantes 4 + 4 (a partir de F0):
```text
Same exact photo, same framing, lips, retractor, beard, tongue and light. Now exactly four short titanium dental implant abutments are fixed in the upper gum ridge pointing down, and exactly four in the lower gum ridge pointing up, evenly spaced and symmetric, gums healthy pink, still no teeth. Everything else unchanged.
```
F2, ambas prótesis (a partir de F0):
```text
Same exact photo, same framing, lips, retractor, beard and light. Now he has two complete full-arch fixed dental prostheses: a full row of natural bright white upper teeth and a full row of natural white lower teeth with realistic pink gum bases, teeth slightly apart, perfect healthy smile inside the retractor. Everything else unchanged.
```
K1 (sin dientes + separador), K3 (dientes nuevos + separador, sorprendido) y K4 (sonrisa final sin separador): ver `PROMPTS.md` números 2–5.

### 5.3 El prompt de video que funcionó (Seedance 2.5, v3 final)
Entradas:
- `start_image` = K1 `49a8290c-…`
- `image_references` = F0 `6210f38c-…`, F1 `c0ac8f3f-…`, F2 `44f3d12c-…`
- `end_image` = K4 `47bf75bf-…`

Parámetros: `mode: omni_reference`, `duration: 12`, `aspect_ratio: 9:16`, `generate_audio: true`, `draft: true`. Después se pasó a 1080p con `draft_job_id` + `resolution: 1080p` + `bitrate_mode: high`.
```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. He has NO teeth at all in either jaw until the prostheses are placed. 0-1.5s: he sits in the black dental chair, a black cheek retractor holds his completely toothless mouth open (start image); the camera starts pushing in. 1.5-3s: the camera glides straight in to a frontal extreme close-up of the open mouth showing both the upper and the lower toothless gum ridges (reference image 1). 3-6s: the camera holds steady. Four titanium implants spin up into the upper gum and four spin down into the lower gum in quick succession, each stopping flush with a crisp metallic click, ending exactly as in reference image 2 (four upper, four lower). 6-8s: the complete upper full-arch bridge glides in and seats onto the upper implants, then the complete lower bridge seats onto the lower implants, each with a satisfying click, ending as in reference image 3. 8-10s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 10-12s: a gloved hand gently slides the retractor out of frame and he breaks into a big natural smile showing perfect new upper and lower teeth (end image). Audio: realistic foley only, synchronized to the action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when each bridge seats, a soft shimmer on the smile. No music, no voice.
```
**Qué partes del prompt funcionaron:**
- "One continuous single take, absolutely no cuts" + guion con **marcas de tiempo**.
- "motion-control rig … ease-in ease-out S-curve".
- "(start image) / (reference image N) / (end image)" para anclar cada tramo a su imagen.
- "a gloved hand gently slides the retractor out of frame".

**Qué no funcionó:**
- "exactly four" se ignoró: puso 6 por arcada.
- "no dead pauses" no evitó los tramos quietos (los arreglé en edición).

### 5.4 Prompts de Hailuo (v2): funcionaron, pero con defectos
Regla: **un solo movimiento por clip** y "locked-off static camera" cuando el objeto se mueve. Ver `PROMPTS.md` números 16–19. Ejemplo:
```text
Locked-off static macro camera. One by one, four small titanium dental implants descend vertically from above and spin as they screw down into the lower gum ridge, left to right, each stopping flush with the gum. Nothing else moves. No hands, no tools.
```
Los prompts de la v1 (números 10–13), con varias acciones por clip, salieron peor.

---

## 6. Cómo se armaron los videos

### 6.1 v1 (Hailuo, 17,1 s): `kriss-udalykh/piloto/piloto_all-on-4_v1.mp4`
1. Paciente base con Soul 2 → 4 fotogramas con Seedream: K1 sin dientes con separador, K2 macro con 4 implantes, K3 dientes nuevos con separador, K4 sonrisa.
2. 4 clips Hailuo de 6 s con primer y último fotograma:
   - K1→K2 (push-in, implantes)
   - K2→K3 (prótesis, alejarse)
   - K3→K4 (sale el separador)
   - base→K4 (neutro → sonrisa, para el cierre)
3. Edición con ffmpeg (`scripts/edit_v1.sh`):
   - Escalar a 1080×1920.
   - Acelerar 2x los clips 1–2 y 1,5x el inicio del 3.
   - Corte duro al clip 4.
   - Mantener la última imagen congelada 2,6 s con el cierre en fundido.
   - Marca de agua en los clips 1–3.
4. Sonido sintético hecho con código (`aevalsrc`), colocado con una lista fija de tiempos.

### 6.2 v2 (Hailuo, 21 s): `kriss-udalykh/piloto/piloto_all-on-4_v2.mp4`
1. Dos fotogramas nuevos: M0 (encía inferior sin implantes, macro) y M3 (prótesis inferior puesta), editando K2.
2. 4 clips de **un solo movimiento**:
   - A: K1→M0, push-in
   - B: M0→K2, implantes con cámara fija
   - C: K2→M3, la prótesis baja desde arriba
   - D: M3→K3, alejarse con sorpresa
   - Y el final de la v1 (clip 4) tras un corte duro.
3. Velocidades: 1,5x / 1,25x / 1,25x / 1,4x (`scripts/edit_v2.sh`).
4. Sonido real de Epidemic. Tiempos sacados de **hojas de fotogramas numerados** (cuándo aterriza cada implante, cuándo encaja la prótesis). Cada efecto **normalizado por pico** a −3 dB × ganancia (`scripts/mix_v2.py`).

### 6.3 v3 (Seedance, 13,5 s): `antes-despues-ia/videos/v3_final_editado.mp4`
1. **Fotogramas clave coherentes**: F0 (frontal, ambas arcadas sin dientes), F1 (implantes arriba y abajo), F2 (ambas prótesis) con Seedream, más K1 de inicio y K4 de final.
2. **2 borradores Seedance 2.5 de 12 s a 480p** con el prompt de la sección 5.3.
   - Revisión de cada borrador:
     - hoja de contacto a 2 fps
     - detección de cortes (`scene>0.12`)
     - conteo de implantes con zoom
     - qué hace la mano
   - Elegido: **fA** (`2f2e08dc-…`): dos manos quitan el separador.
3. **Paso a 1080p** con `draft_job_id`. Sale idéntico al borrador: 1080×1920, 24 fps, 12,04 s, ~21 Mbps.
4. **Mapa de eventos** (tiempo del clip original) desde hojas de fotogramas con la marca de tiempo impresa (`analisis/eventos_v3_parte*.jpg`):

| Tiempo original | Evento |
|---|---|
| 0–2,5 | Push-in (curva S) |
| 3,3–3,9 | Aparecen los implantes superiores |
| 4,3–4,9 | Aparecen los implantes inferiores |
| 5,0–6,0 | **Momento muerto** |
| 6,0–6,6 | Entra la prótesis superior; encaja en ~6,58 |
| 6,6–7,25 | Prótesis inferior; encaja en ~7,27 |
| 7,3–8,3 | **Momento muerto** (macro quieta) |
| 8,4–9,2 | Pull-back + sorpresa |
| 9,2–10,8 | Las manos quitan el separador |
| 10,85 | Sonrisa |
| 11–12 | Quieto (se corta en 11,4) |

5. **Aceleración suave de los momentos muertos** (`scripts/retime.py`):
   - Zonas `[(5.05,5.95,2.2x),(7.45,8.3,2.0x)]`, con **rampas de coseno de 0,3 s** a cada lado (la velocidad sube y baja en curva S, sin saltos).
   - Se integra el tiempo de salida τ(s) = ∫ds/v(s).
   - El clip se interpola a 96 fps con `minterpolate=fps=96:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1`.
   - Para cada cuadro de salida a 30 fps se elige el cuadro de 96 fps más cercano con `select` + `setpts=N/30/TB`.
   - Se guarda `map.json` (tiempo original → tiempo editado).
   - Resultado: 10,1 s.
   - **Error que hubo que arreglar:** la primera versión unía cuadros con concat de PNG y `duration 1/30`, y producía un tirón cada 6 cuadros. Se cambió a `select`+`setpts` y la medición quedó sin anomalías.
6. **Cola y cierre** (`scripts/finish.sh`):
   - Último cuadro → **zoom de 1,00 a 1,05 con smoothstep** (3p²−2p³, curva S) durante 3,4 s.
   - Se renderiza a 4320×7680 y se reduce, para evitar el temblor típico de `zoompan`.
   - La marca de agua se desvanece y el cierre entra con fundido de 0,7 s en el segundo cuerpo + 0,35.
7. **Sonido** (`scripts/mix3.py`):
   - Los eventos se escriben en **tiempo original** y se trasladan solos al tiempo editado con `map.json`. Así el sonido no se desincroniza al acelerar.
   - Cada efecto se normaliza por pico.
   - Hay ambiente de fondo todo el video.
   - Lista de eventos:
     - whoosh grave en el push-in
     - whoosh al llegar al macro
     - motor + 6 clics por arcada
     - whoosh + clic + boom suave por cada prótesis
     - destello en los dientes
     - whoosh en el pull-back
     - destello en la sonrisa
     - boom + clic cuando entra el cierre
   - `amix normalize=0` + `alimiter 0.89`, AAC 256 kbps.
8. Verificación final:
   - movimiento por cuadro (sin tirones)
   - forma de onda debajo de la hoja de fotogramas, para comprobar que cada sonido cae en su acción (`analisis/v3_sincronia_audio.png`)

**Tarjetas de cierre** (`scripts/cards.py`, Pillow, 1080×1920):
- degradado oscuro abajo
- "implantes dentales" (DejaVuSans-Bold 100, comprimida al 80 % de ancho)
- "en un solo plano" (FreeSerif Italic 78)
- una línea roja
- "tus casos reales de antes y después pueden ser un video así" (itálica 40)
- `[ modelo IA · no es un resultado clínico ]` (JetBrains Mono 28)
- `■ DENTAL GROWTH · GENERADO CON IA · ANUNCIO CONCEPTUAL`
- Marca de agua: `■ DENTAL GROWTH · GENERADO CON IA` en y≈1795.

---

## 7. Qué salió mal y qué cambiaría

| Problema | Versión | Causa | Solución aplicada o recomendada |
|---|---|---|---|
| **Sonidos que no calzaban y sonaban falsos** | v1 | Sintéticos con código y colocados con tiempos "a ojo" | Sonidos reales (Epidemic) y **mapa de eventos cuadro a cuadro**. Al acelerar, mover el sonido con el mismo mapa de tiempo (`mix3.py`) |
| **Cortes visibles entre clips** | v1, v2 | 4 clips encadenados: la velocidad de la cámara no coincide en la unión, aunque el fotograma sea el mismo | **Un solo plano de 12–15 s con Seedance** y guion con tiempos en el prompt |
| **Momentos muertos / cosas lentas** | v1–v3 | La IA deja tramos quietos entre acciones | Medir el movimiento por cuadro (`tblend`+`signalstats`) y acelerar esos tramos con **rampas en S** (`retime.py`), nunca con aceleración constante |
| **Aceleración 2x constante que no se entendía** | v1 | Todo el procedimiento al doble | 1–1,5x en acciones y 2–2,4x solo en momentos muertos, con rampas |
| **Sonrisa repetida (dos revelaciones)** | v1 | El clip 3 ya terminaba sonriendo y el 4 repetía | Una sola revelación |
| **Separador flotando, prótesis entrando desde abajo** | v1, v2 | Hailuo improvisa con saltos grandes | Un movimiento por clip. En Seedance, **una mano enguantada** retira el separador |
| **5 o 6 implantes en lugar de 4** | v2 (instante), v3 (6 por arcada) | Los modelos de video no respetan números | Aceptado como All-on-6 (tratamiento real) y título genérico "implantes dentales". Para exigir 4: un tramo corto Hailuo/Seedance solo de implantes con fotograma final de 4 + revisar, o componer los implantes en postproducción |
| **ERROR CLÍNICO: implantes solo abajo y dientes de arriba que aparecen de la nada** | v3, ronda 1 | El paciente K1 no tiene dientes arriba ni abajo, pero los fotogramas de macro solo mostraban la arcada inferior | Vista **frontal con las dos arcadas** e implantes y prótesis arriba y abajo. **Lección: revisar la lógica clínica de toda la secuencia de fotogramas antes de animar** (costó 354 créditos) |
| **Congelado final ("momento muerto")** | v1 | `tpad` clonando el último cuadro | Cola con zoom suave en curva S (`finish.sh`) |
| **Tirón cada 6 cuadros** al acelerar | v3 (prueba) | Concat de PNG con duración 1/30 redondeada | `select` + `setpts=N/30/TB` |
| **Título que tocaba los bordes** | v1 | Fuente demasiado grande | Reducir a 100 pt y comprimir al 80 % |
| **Cara** | — | En las tres versiones la cara se mantuvo bastante estable gracias a editar siempre desde la misma imagen base y, en Seedance, dar inicio, final y referencias | Para clientes: crear personaje en Soul 2.0 ("Create character") desde varios ángulos |
| **Dientes** | v3 | Prótesis muy blancas y perfectas (tipo carilla), creíbles en móvil | Pedir "natural shade A1–A2, slight translucency at the edges, natural gum contour" para más realismo **[recomendación]** |
| **Calidad** | — | Seedance a 1080p "high bitrate" se ve bien. Hailuo a 768 se nota más blando | Para pacientes y anuncios: Seedance 1080p |

**Qué cambiaría en el próximo:**
1. Fotogramas clave en la web (gratis) con personaje de Soul 2.0.
2. **Revisión clínica de la secuencia de fotogramas** (lo ideal, con el odontólogo del cliente).
3. 2 borradores 480p de Seedance de 12–15 s.
4. Que el usuario apruebe un borrador.
5. 1080p.
6. Retime en S + cola + sonido por eventos.
7. Considerar 60 fps de salida si la plataforma lo admite **[verificar]**.

---

## 8. Reglas y cuidados para videos dentales

### 8.1 Paciente consistente
- Partir de **una única imagen base** y crear todos los fotogramas **editando** (Seedream con `image_references`), nunca generando de cero.
- Frases que funcionan: "Same exact photo, same framing, lips, retractor, beard … Everything else unchanged".
- En video: dar `start_image`, `end_image` y las referencias intermedias, y escribir "The same 55-year-old man … throughout".
- Mejor aún: crear el **personaje** en Soul 2.0 (web, "Create character") desde varios ángulos.

### 8.2 Credibilidad clínica (lo que un odontólogo nota)
- **Edad acorde al tratamiento:** All-on-4/6 es para personas sin dientes, casi siempre de más de 45–50 años. El usuario pidió un paciente de 22 años; se cambió a 55 y se le explicó. Para alguien de 22 años: carillas, alineadores o blanqueamiento.
- **Coherencia de arcadas:** si el paciente no tiene dientes arriba ni abajo, hay que tratar las dos arcadas. Si solo se trata una, la otra debe tener dientes desde el principio.
- **Número y posición de implantes:** All-on-4 = 4 por arcada (los posteriores inclinados). All-on-6 = 6. Que no cambie el número entre planos.
- **Orden real:** implantes → pilares (o multiunit) → prótesis fija atornillada.
- **Nada de sangre ni escenas "quirúrgicas" fuertes:** el reel de referencia tiene restricción de edad, probablemente por eso.
- **Validación:** el odontólogo del cliente revisa guion y fotogramas antes de animar.

### 8.3 Legal y Meta Ads
- **Nunca presentar un resultado de IA como resultado de la clínica.** Es publicidad engañosa. Resultados = casos reales con **consentimiento informado firmado** del paciente para uso publicitario (imagen y datos de salud).
- **Etiquetado de IA:** el AI Act europeo, art. 50, obliga desde el 2 de agosto de 2026 a etiquetar contenido realista generado con IA **[declarado por la web de la creadora; verificar el texto vigente]**. Usar:
  - la etiqueta "IA" de Instagram/Meta
  - texto en pantalla ("Generado con IA · recreación")
  - el aviso en el copy
- **Publicidad sanitaria por país [verificar]**:
  - España: normativa estatal y autonómica de publicidad sanitaria, y la del Colegio de Dentistas.
  - México: COFEPRIS (permisos de publicidad).
  - Colombia: INVIMA y los códigos del sector.
  - Revisar la norma del país de cada cliente.
- **Meta Ads [verificar en la política vigente de "Salud y apariencia personal"]**:
  - Las imágenes de "antes y después" de procedimientos estéticos o de salud, y las que sugieren resultados poco probables, suelen ser **rechazadas o restringidas** en anuncios pagados.
  - Lo orgánico tiene más margen.
  - Preparar siempre una **versión para anuncios** sin comparación lado a lado: proceso + resultado, sin "antes" explícito o con el "antes" breve y no gráfico.
  - El contenido médico gráfico (encía en macro, instrumental) puede reducir el alcance o restringir la edad.
- **Datos de salud:** el consentimiento debe cubrir el uso de imágenes del paciente en redes y anuncios (RGPD en España/UE).

---

## 9. Estructura recomendada del video

### 9.1 Anuncio conceptual "en un solo plano" (para vender la agencia o explicar un tratamiento), 14–17 s
| Tiempo | Imagen | Movimiento | Sonido | Texto en pantalla |
|---|---|---|---|---|
| 0,0–0,5 | **Gancho**: el "antes" extremo (sin dientes, con separador) u objeto que vuela a cámara | Empieza el push-in (ease-in) | Whoosh grave | Marca de agua `■ DENTAL GROWTH · GENERADO CON IA` |
| 0,5–2,0 | Entra a la boca, vista frontal de las dos arcadas | Push-in que frena suave | Whoosh al llegar | — |
| 2,0–5,0 | Procedimiento: implantes arriba y abajo, uno tras otro | Cámara fija | Motor + un clic por implante | (opcional) "1 día · dientes fijos" |
| 5,0–7,0 | Prótesis superior e inferior encajan | Fija | Whoosh + clic + boom suave por prótesis, destello en los dientes | — |
| 7,0–8,5 | Pull-back a la cara: sorpresa | Pull-back en S | Whoosh | — |
| 8,5–10,0 | Manos enguantadas quitan el separador → **sonrisa** | Leve | **Silencio** antes → destello en la sonrisa | — |
| 10,0–13,5 | Sonrisa final con zoom muy lento en S | Push-in 5 % | Boom grave cuando entra el título + clic | Título "implantes dentales / en un solo plano", línea roja, subtítulo, `[ modelo IA · no es un resultado clínico ]`, `■ DENTAL GROWTH · GENERADO CON IA · ANUNCIO CONCEPTUAL` |

Copy (venta de agencia):
- Primera línea, el CTA: "Clínicas: ¿quieren este video con sus casos reales? Escriban SONRISA".
- Qué es: "Implantes dentales en un solo plano: implantes, prótesis y una sonrisa nueva en 13 segundos".
- "¿Conoces a un dentista que lo necesite? Envíaselo".
- Aviso: "Anuncio conceptual. Video generado con IA: modelo de IA, no es un paciente real ni un resultado clínico".
- 3–5 hashtags.
- Comentario fijado en inglés.

### 9.2 Antes y después **real** de rehabilitación (para la clínica, captar pacientes), 15–20 s [recomendación]
| Tiempo | Qué | Cómo | Sonido | Texto |
|---|---|---|---|---|
| 0,0–1,0 | **Gancho**: foto o video real del "antes" (sonrisa del paciente), primer plano | Push-in lento | Whoosh | "Así llegó [Nombre], 58 años" o "No podía comer en público" |
| 1,0–2,0 | Push-in hacia la boca | Transición a la recreación | Whoosh | — |
| 2,0–7,0 | **Recreación con IA** del procedimiento (implantes → prótesis), comprimida | Un solo plano | Un sonido por acción | Etiqueta fija "Recreación con IA del procedimiento" |
| 7,0–8,0 | Transición oculta (mano/separador o flash) al **después real** | Match cut alineado por la boca | Silencio → boom | — |
| 8,0–12,0 | **Después real**: sonrisa del paciente (video corto si existe) | Push-in en S | Destello | "Dientes fijos en 24 h" (solo si es real en esa clínica) |
| 12,0–15,0 | Testimonio de 1 frase (subtitulado) o reacción | — | Voz del paciente (opcional) | Subtítulos |
| 15,0–18,0 | Cierre con CTA | — | Clic | "Agenda tu valoración · [Clínica] · WhatsApp" + "Caso real con consentimiento. Resultados individuales; varían según cada paciente" |

**Versión para Meta Ads:** quitar la comparación directa del antes y empezar en la recreación o en el resultado, con CTA a formulario o WhatsApp **[verificar la política]**.

---

## 10. Todo lo demás que aprendí

**Producción y flujo**
- **Primero borradores a 480p** (36–45 créditos) y **1080p solo del aprobado** (192–240). El paso a 1080p con `draft_job_id` mantiene **exactamente** el mismo movimiento y los mismos tiempos (comprobado comparando hojas de contacto), así que el mapa de eventos del borrador sirve para el final.
- **Guion con marcas de tiempo dentro del prompt** (0–1,5 s…, 3–6 s…): Seedance las sigue bastante bien, con ±0,5 s.
- **Curvas en S:** pedirlas en el prompt ("motion-control rig, ease-in ease-out S-curve") y reforzarlas en edición:
  - rampas de velocidad con coseno
  - zoom final con smoothstep
  - fundidos
- **Nunca** aceleración constante ni congelado de cuadro.
- **Medir antes de opinar:**
  - detección de cortes: `ffmpeg -vf "select='gt(scene,0.12)',metadata=print"`
  - energía de movimiento por medio segundo: `tblend=all_mode=difference,signalstats` → YAVG
  - hojas de contacto con la marca de tiempo impresa (`drawtext text='%{pts\:flt}'`)
  - forma de onda bajo la hoja, para ver la sincronía
- `zoompan` tiembla por el redondeo: renderizar a 4x y reducir.
- `minterpolate` a 96 fps + selección de cuadros da aceleraciones suaves. Revisar que no haya deformaciones en manos o caras.
- Seedance genera a **24 fps**. Se entregó a 30 fps (selección desde la interpolación).
- Sin marca de agua durante el cierre (el cierre ya la lleva). Si no, sale duplicada.
- La plantilla de cierre como **sistema de marca** fijo (igual que la creadora): misma tipografía en todos los videos.

**Sonido**
- Una acción = un sonido. Silencio antes de la revelación. Ambiente de fondo muy bajo para que los efectos no "floten".
- Normalizar cada efecto **por pico** antes de mezclar. Si no, unos clics se pierden y otros saturan.
- Si el video se acelera, **el audio no se acelera**: se recolocan los eventos con el mapa de tiempos.
- Epidemic vía Higgsfield: descargar de nuevo cada efecto **para cada video nuevo** (licencia por video) y los enlaces caducan en ~1 h.

**Costos y cuenta**
- Las generaciones gratis o ilimitadas solo funcionan en la **web** de Higgsfield. Por API todo cobra créditos.
- Antes de generar video, aprobar con el usuario guion + fotogramas clave. Es la misma práctica de la creadora: aprueba guion y un fotograma con el cliente.
- Cotizar siempre con `estimate_video_cost` antes de generar.

**Entorno**
- El trabajo se hizo en un **contenedor Linux en la nube** (Claude Code en la nube), no en la Mac del usuario.
- El usuario quiere trabajar en su Mac, en `~/Documents/Antes y Después IA Videos`. Para eso:
  1. Opción A: en Terminal, `cd ~/Documents/"Antes y Después IA Videos" && claude` (o `claude remote-control`).
  2. Opción B: en Claude Desktop, Settings → Claude Code → Remote Control → agregar la carpeta.
- En la Mac hacen falta `ffmpeg` (`brew install ffmpeg`), Python 3 y Pillow (`pip3 install pillow`) para los scripts.
- Instagram está bloqueado en la nube. Se usó Apify, que ahora mismo está desconectado en esta sesión.

**Negocio**
- El formato "en un solo plano" del nicho dental rinde entre 10 y 100 veces más que el resto en la cuenta de referencia, y atrae tanto a clínicas como a otros creadores.
- Precio de referencia: 350 € por video de 15–20 s (260–300 € en paquete).
- Series posibles para clientes:
  - implantes de arcada completa (50+)
  - carillas / diseño de sonrisa
  - alineadores
  - blanqueamiento
  - endodoncia explicada (sin sangre)
  - higiene con ultrasonido
