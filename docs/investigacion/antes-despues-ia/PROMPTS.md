# Prompts exactos usados (todos, sin editar)

Extraídos automáticamente del historial de la sesión. Cada bloque: hora UTC, herramienta, modelo, parámetros, imágenes de entrada (rol → job id) y job(s) resultantes.

Leyenda de job IDs → archivo/fotograma: ver tabla al final.


## 1. generate_image · `soul_2` · 2026-12-09T00:08:22.578Z

**Parámetros:** `{"model": "soul_2", "aspect_ratio": "9:16", "count": 2}`


**Resultado:** `b7ce3db4-8dda-458b-95ce-36612291f0f8 + 6a9c1485-74ff-410b-bedd-08f8e1abc393 (count=2)`

```text
Photorealistic studio portrait of a 55-year-old Latino man with short salt-and-pepper hair and a trimmed grey beard, wearing a plain black t-shirt, sitting upright in a black leather dental chair whose headrest is visible behind his head. Pure black seamless background, single soft warm key light from the front-left, subtle rim light, premium clinical advertising look. Frontal, centered, head and upper chest in frame, calm neutral expression, mouth closed, looking straight into the camera. Sharp 85mm lens detail, natural skin texture, no text.
```


## 2. generate_image_batch · `seedream_5_5` · 2026-12-09T00:10:16.465Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image_references → `b7ce3db4-8dda-458b-95ce-36612291f0f8` (base0 (paciente base, ELEGIDA))


**Resultado:** `49a8290c-7c94-48c6-8f0a-8be12b108532`

```text
Edit this exact photo, keep the same man, face, hair, beard, black t-shirt, dental chair, black background, lighting and framing. Change only the mouth: he now wears a black plastic dental cheek retractor that holds his lips wide open, mouth wide open, and he has NO teeth at all: completely edentulous upper and lower jaws showing smooth healthy pink gums and the tongue. Clinical, realistic, not gory, no blood.
```


## 3. generate_image_batch · `seedream_5_5` · 2026-12-09T00:10:16.465Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image_references → `b7ce3db4-8dda-458b-95ce-36612291f0f8` (base0 (paciente base, ELEGIDA))


**Resultado:** `7c06fb9b-aff4-45a3-8e41-b934dbb3445c`

```text
Extreme macro close-up inside the mouth of this same man: his toothless lower jaw with smooth healthy pink gum, four shiny titanium dental implants with polished silver healing caps placed evenly along the arch (All-on-4), the tip of the tongue behind, the edge of a black plastic cheek retractor at the frame edges, grey beard hairs blurred at the bottom. Pure black background, soft warm studio light, glossy realistic tissue, shallow depth of field, premium dental advertising macro photography, no blood, vertical 9:16.
```


## 4. generate_image_batch · `seedream_5_5` · 2026-12-09T00:10:16.465Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image_references → `b7ce3db4-8dda-458b-95ce-36612291f0f8` (base0 (paciente base, ELEGIDA))


**Resultado:** `0c905058-1f92-44e7-8dc8-8a6b45358890`

```text
Edit this exact photo, keep the same man, face, hair, beard, black t-shirt, dental chair, black background, lighting and framing. Change only: he wears a black plastic dental cheek retractor holding his lips wide open, showing a complete brand-new set of natural-looking white teeth on both upper and lower jaws (full-arch fixed implant bridges, natural shade, realistic pink gum line), eyebrows raised and eyes wide open in happy surprise. Realistic, clinical, premium.
```


## 5. generate_image · `seedream_5_5` · 2026-12-09T00:11:02.566Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image_references → `b7ce3db4-8dda-458b-95ce-36612291f0f8` (base0 (paciente base, ELEGIDA))


**Resultado:** `47bf75bf-f2a3-433d-a866-827fa11cef9d`

```text
Edit this exact photo, keep the same man, face, hair, beard, black t-shirt, dental chair, black background, lighting and framing. Change only the expression: a broad, genuine, happy smile showing a perfect set of natural white teeth (upper and lower), slight crinkles at the eyes, looking straight into the camera. Realistic, premium dental advertising portrait.
```


## 6. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:11:47.200Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax-2.3", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); end_image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes)



**Resultado:** `RECHAZADO 422` — la variante `minimax-2.3` de Hailuo no acepta `end_image`; se repitió igual con variante `minimax`

```text
Single continuous take, no cuts. The camera rapidly pushes in from the frontal shot straight into the man's open mouth held by a black cheek retractor, diving down to an extreme macro of his toothless lower gum. Shiny titanium dental implants descend from above one by one and screw smoothly into the pink gum, each becoming a polished silver healing cap. Pure black background, soft warm studio light, premium dental advertising, clean and clinical, no blood.
```


## 7. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:11:47.200Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax-2.3", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); end_image → `0c905058-1f92-44e7-8dc8-8a6b45358890` (K3 dientes nuevos + separador, sorprendido)



**Resultado:** `RECHAZADO 422` — la variante `minimax-2.3` de Hailuo no acepta `end_image`; se repitió igual con variante `minimax`

```text
Single continuous take, no cuts. From the macro of the implants the camera quickly pulls back out of the mouth to a frontal shot of the man's face. A complete white upper and lower fixed teeth bridge flies into frame and snaps precisely onto the implants inside his mouth held open by the black retractor. He raises his eyebrows and his eyes widen in happy surprise. Black background, soft warm studio light, premium dental ad, smooth motion.
```


## 8. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:11:47.200Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax-2.3", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `0c905058-1f92-44e7-8dc8-8a6b45358890` (K3 dientes nuevos + separador, sorprendido); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)



**Resultado:** `RECHAZADO 422` — la variante `minimax-2.3` de Hailuo no acepta `end_image`; se repitió igual con variante `minimax`

```text
Single continuous take, static camera. The black plastic cheek retractor pops out of the man's mouth and flies toward the camera out of frame. He relaxes his lips, pauses for a beat, then slowly breaks into a broad, genuine, happy smile showing his new natural white teeth, eyes crinkling. Black background, soft warm studio light, realistic emotion.
```


## 9. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:11:47.200Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax-2.3", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `b7ce3db4-8dda-458b-95ce-36612291f0f8` (base0 (paciente base, ELEGIDA)); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)



**Resultado:** `RECHAZADO 422` — la variante `minimax-2.3` de Hailuo no acepta `end_image`; se repitió igual con variante `minimax`

```text
Static portrait, very slow camera push-in. The man sits calmly with a neutral face and closed mouth looking into the camera, holds for two seconds, then gradually breaks into a broad confident smile revealing perfect natural white teeth. Black background, soft warm studio light, premium cinematic portrait.
```


## 10. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:12:05.068Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); end_image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes)


**Resultado:** `183569bc-7d90-46de-a74f-c91a6f937dc5`

```text
Single continuous take, no cuts. The camera rapidly pushes in from the frontal shot straight into the man's open mouth held by a black cheek retractor, diving down to an extreme macro of his toothless lower gum. Shiny titanium dental implants descend from above one by one and screw smoothly into the pink gum, each becoming a polished silver healing cap. Pure black background, soft warm studio light, premium dental advertising, clean and clinical, no blood.
```


## 11. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:12:05.068Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); end_image → `0c905058-1f92-44e7-8dc8-8a6b45358890` (K3 dientes nuevos + separador, sorprendido)


**Resultado:** `b7d3f28d-0949-4f2c-a2c4-0c912119135b`

```text
Single continuous take, no cuts. From the macro of the implants the camera quickly pulls back out of the mouth to a frontal shot of the man's face. A complete white upper and lower fixed teeth bridge flies into frame and snaps precisely onto the implants inside his mouth held open by the black retractor. He raises his eyebrows and his eyes widen in happy surprise. Black background, soft warm studio light, premium dental ad, smooth motion.
```


## 12. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:12:05.068Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `0c905058-1f92-44e7-8dc8-8a6b45358890` (K3 dientes nuevos + separador, sorprendido); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `880944b2-8f2b-4e02-84cb-0498854b9b7a`

```text
Single continuous take, static camera. The black plastic cheek retractor pops out of the man's mouth and flies toward the camera out of frame. He relaxes his lips, pauses for a beat, then slowly breaks into a broad, genuine, happy smile showing his new natural white teeth, eyes crinkling. Black background, soft warm studio light, realistic emotion.
```


## 13. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:12:05.068Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `b7ce3db4-8dda-458b-95ce-36612291f0f8` (base0 (paciente base, ELEGIDA)); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `9431fef0-53c7-42b1-9172-e1d52205e3cc`

```text
Static portrait, very slow camera push-in. The man sits calmly with a neutral face and closed mouth looking into the camera, holds for two seconds, then gradually breaks into a broad confident smile revealing perfect natural white teeth. Black background, soft warm studio light, premium cinematic portrait.
```


## 14. generate_image_batch · `seedream_5_5` · 2026-12-09T00:20:08.499Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes)


**Resultado:** `c5760615-6c2e-4ed8-8a1d-1ed2df531223`

```text
Same exact photo, same framing, lighting, lips, retractor, beard and tongue. Remove the four metal implants completely: the lower gum ridge is smooth, healthy pink, fully toothless and continuous, with no holes, no metal, no teeth. Everything else unchanged.
```


## 15. generate_image_batch · `seedream_5_5` · 2026-12-09T00:20:08.499Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes)


**Resultado:** `f2a7f97d-1ce6-40b3-807b-5232ad26d869`

```text
Same exact photo, same framing, lighting, lips, retractor, beard. A full-arch fixed lower dental prosthesis is now seated on the four implants: a complete row of natural white lower teeth with pink gum-colored base following the curve of the lower ridge, the implants hidden underneath. Realistic dental photography, everything else unchanged.
```


## 16. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:20:56.656Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); end_image → `c5760615-6c2e-4ed8-8a1d-1ed2df531223` (M0 macro encía inferior sin implantes)


**Resultado:** `54ab006e-ac3c-409f-95dc-2ac4037f0864`

```text
Smooth, steady camera push-in straight toward the open toothless mouth held by a black cheek retractor, ending in an extreme close-up of the smooth lower gum ridge. The man does not move. No new objects, no hands, clean continuous dolly-in.
```


## 17. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:20:56.656Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `c5760615-6c2e-4ed8-8a1d-1ed2df531223` (M0 macro encía inferior sin implantes); end_image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes)


**Resultado:** `a9a26ba9-d15f-45ec-8f89-2610926a9144`

```text
Locked-off static macro camera. One by one, four small titanium dental implants descend vertically from above and spin as they screw down into the lower gum ridge, left to right, each stopping flush with the gum. Nothing else moves. No hands, no tools.
```


## 18. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:20:56.656Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); end_image → `f2a7f97d-1ce6-40b3-807b-5232ad26d869` (M3 macro prótesis inferior puesta)


**Resultado:** `6cd0a099-dffd-4348-a4e2-900b4390970b`

```text
Locked-off static macro camera. A complete white lower dental bridge with pink gum base enters from the top of the frame, lowers straight down slowly and seats precisely onto the four implants with a firm click, covering them. Nothing else moves. No hands.
```


## 19. generate_video_batch · `minimax_hailuo` · 2026-12-09T00:20:56.656Z

**Parámetros:** `{"model": "minimax_hailuo", "variant": "minimax", "duration": 6, "resolution": "768"}`

**Entradas:** start_image → `f2a7f97d-1ce6-40b3-807b-5232ad26d869` (M3 macro prótesis inferior puesta); end_image → `0c905058-1f92-44e7-8dc8-8a6b45358890` (K3 dientes nuevos + separador, sorprendido)


**Resultado:** `14a6b97f-41d0-4f86-861f-5ee1ead5b41d`

```text
Smooth continuous camera pull-back from the extreme close-up of the new white teeth out to the man's whole face in the dental chair, still wearing the black cheek retractor. As the face is revealed his eyes widen in happy surprise. Steady dolly-out, no cuts.
```


## 20. generate_video_batch · `seedance_2_5` · 2026-12-09T00:30:04.152Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft": true, "duration": 15, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `c5760615-6c2e-4ed8-8a1d-1ed2df531223` (M0 macro encía inferior sin implantes); image_references → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); image_references → `f2a7f97d-1ce6-40b3-807b-5232ad26d869` (M3 macro prótesis inferior puesta); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `5310faba-9635-4df5-b195-2306ad1a145f`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. 0-2s: he sits in the black dental chair, a black cheek retractor holds his toothless mouth open (start image); the camera begins a slow push-in. 2-4s: the camera glides into an extreme macro of his smooth toothless lower gum ridge, framed by his lips and the retractor (reference image 1). 4-7.5s: the camera holds steady. Exactly four titanium dental implants descend from above one at a time, each spinning as it screws into the gum and stops flush with a crisp metallic click, ending as in reference image 2. 7.5-10s: a complete white lower full-arch prosthetic bridge with a pink gum base floats down from the top of frame, softly decelerates and seats onto the four implants with a satisfying click (reference image 3). 10-12.5s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 12.5-15s: a gloved hand gently slides the retractor away out of frame and he breaks into a big, natural, confident smile showing perfect new teeth (end image). Audio: realistic foley only, tightly synchronized to the on-screen action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when the bridge seats, a soft shimmer on the smile. No music, no voice, no dialogue.
```


## 21. generate_video_batch · `seedance_2_5` · 2026-12-09T00:30:04.152Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft": true, "duration": 15, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `c5760615-6c2e-4ed8-8a1d-1ed2df531223` (M0 macro encía inferior sin implantes); image_references → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); image_references → `f2a7f97d-1ce6-40b3-807b-5232ad26d869` (M3 macro prótesis inferior puesta); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `91853e61-a081-43f5-a12b-90946467817c`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. 0-2s: he sits in the black dental chair, a black cheek retractor holds his toothless mouth open (start image); the camera begins a slow push-in. 2-4s: the camera glides into an extreme macro of his smooth toothless lower gum ridge, framed by his lips and the retractor (reference image 1). 4-7.5s: the camera holds steady. Exactly four titanium dental implants descend from above one at a time, each spinning as it screws into the gum and stops flush with a crisp metallic click, ending as in reference image 2. 7.5-10s: a complete white lower full-arch prosthetic bridge with a pink gum base floats down from the top of frame, softly decelerates and seats onto the four implants with a satisfying click (reference image 3). 10-12.5s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 12.5-15s: a gloved hand gently slides the retractor away out of frame and he breaks into a big, natural, confident smile showing perfect new teeth (end image). Audio: realistic foley only, tightly synchronized to the on-screen action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when the bridge seats, a soft shimmer on the smile. No music, no voice, no dialogue.
```


## 22. generate_video_batch · `seedance_2_5` · 2026-12-09T00:30:04.152Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft": true, "duration": 12, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `c5760615-6c2e-4ed8-8a1d-1ed2df531223` (M0 macro encía inferior sin implantes); image_references → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); image_references → `f2a7f97d-1ce6-40b3-807b-5232ad26d869` (M3 macro prótesis inferior puesta); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `6e96ef33-db1c-4f16-b4a5-c8a8931796b4`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. 0-1.5s: he sits in the black dental chair, a black cheek retractor holds his toothless mouth open (start image); the camera starts pushing in. 1.5-3s: the camera glides into an extreme macro of his smooth toothless lower gum ridge (reference image 1). 3-6s: the camera holds steady. Exactly four titanium dental implants drop in from above in quick succession, each spinning into the gum and stopping flush with a crisp metallic click, ending as in reference image 2. 6-8s: a complete white lower full-arch prosthetic bridge with a pink gum base glides down from the top of frame, softly decelerates and seats onto the implants with a satisfying click (reference image 3). 8-10s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 10-12s: a gloved hand gently slides the retractor out of frame and he breaks into a big natural smile showing perfect new teeth (end image). Audio: realistic foley only, tightly synchronized to the on-screen action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when the bridge seats, a soft shimmer on the smile. No music, no voice, no dialogue.
```


## 23. generate_video_batch · `seedance_2_5` · 2026-12-09T00:30:04.152Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft": true, "duration": 12, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `c5760615-6c2e-4ed8-8a1d-1ed2df531223` (M0 macro encía inferior sin implantes); image_references → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); image_references → `f2a7f97d-1ce6-40b3-807b-5232ad26d869` (M3 macro prótesis inferior puesta); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `dc94fe25-f47e-48e0-ab11-bb43c88076ef`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. 0-1.5s: he sits in the black dental chair, a black cheek retractor holds his toothless mouth open (start image); the camera starts pushing in. 1.5-3s: the camera glides into an extreme macro of his smooth toothless lower gum ridge (reference image 1). 3-6s: the camera holds steady. Exactly four titanium dental implants drop in from above in quick succession, each spinning into the gum and stopping flush with a crisp metallic click, ending as in reference image 2. 6-8s: a complete white lower full-arch prosthetic bridge with a pink gum base glides down from the top of frame, softly decelerates and seats onto the implants with a satisfying click (reference image 3). 8-10s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 10-12s: a gloved hand gently slides the retractor out of frame and he breaks into a big natural smile showing perfect new teeth (end image). Audio: realistic foley only, tightly synchronized to the on-screen action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when the bridge seats, a soft shimmer on the smile. No music, no voice, no dialogue.
```


## 24. generate_video · `seedance_2_5` · 2026-12-09T00:32:39.852Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft_job_id": "6e96ef33-db1c-4f16-b4a5-c8a8931796b4", "resolution": "1080p", "bitrate_mode": "high", "duration": 12, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `c5760615-6c2e-4ed8-8a1d-1ed2df531223` (M0 macro encía inferior sin implantes); image_references → `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` (K2 macro arcada inferior con 4 implantes); image_references → `f2a7f97d-1ce6-40b3-807b-5232ad26d869` (M3 macro prótesis inferior puesta); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `78c38541-959e-4ff2-9bd5-76e9cc0c04aa`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. 0-1.5s: he sits in the black dental chair, a black cheek retractor holds his toothless mouth open (start image); the camera starts pushing in. 1.5-3s: the camera glides into an extreme macro of his smooth toothless lower gum ridge (reference image 1). 3-6s: the camera holds steady. Exactly four titanium dental implants drop in from above in quick succession, each spinning into the gum and stopping flush with a crisp metallic click, ending as in reference image 2. 6-8s: a complete white lower full-arch prosthetic bridge with a pink gum base glides down from the top of frame, softly decelerates and seats onto the implants with a satisfying click (reference image 3). 8-10s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 10-12s: a gloved hand gently slides the retractor out of frame and he breaks into a big natural smile showing perfect new teeth (end image). Audio: realistic foley only, tightly synchronized to the on-screen action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when the bridge seats, a soft shimmer on the smile. No music, no voice, no dialogue.
```


## 25. generate_image_batch · `seedream_5_5` · 2026-12-09T00:35:24.116Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image_references → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio))


**Resultado:** `6210f38c-a62c-41fc-992e-955eb38d2acc`

```text
Extreme frontal macro close-up of this same man's wide-open mouth held by the same black cheek retractor, camera straight in front at mouth height, the mouth fills most of the vertical frame. He is completely toothless in BOTH arches: the upper gum ridge and the lower gum ridge are smooth, healthy pink and continuous, with no teeth, no holes, no metal. Tongue visible, gray stubble beard around the lips, dark background, soft clinical studio light, realistic dental photography, sharp focus.
```


## 26. generate_image_batch · `seedream_5_5` · 2026-12-09T00:36:15.320Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image_references → `6210f38c-a62c-41fc-992e-955eb38d2acc` (F0 frontal macro, ambas arcadas sin dientes)


**Resultado:** `c0ac8f3f-304e-43ce-b4ad-24ad58295267`

```text
Same exact photo, same framing, lips, retractor, beard, tongue and light. Now exactly four short titanium dental implant abutments are fixed in the upper gum ridge pointing down, and exactly four in the lower gum ridge pointing up, evenly spaced and symmetric, gums healthy pink, still no teeth. Everything else unchanged.
```


## 27. generate_image_batch · `seedream_5_5` · 2026-12-09T00:36:15.320Z

**Parámetros:** `{"model": "seedream_5_5", "aspect_ratio": "9:16"}`

**Entradas:** image_references → `6210f38c-a62c-41fc-992e-955eb38d2acc` (F0 frontal macro, ambas arcadas sin dientes)


**Resultado:** `44f3d12c-6d5d-47cd-bda1-bfaaa64ec74b`

```text
Same exact photo, same framing, lips, retractor, beard and light. Now he has two complete full-arch fixed dental prostheses: a full row of natural bright white upper teeth and a full row of natural white lower teeth with realistic pink gum bases, teeth slightly apart, perfect healthy smile inside the retractor. Everything else unchanged.
```


## 28. generate_video_batch · `seedance_2_5` · 2026-12-09T00:37:10.465Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft": true, "duration": 12, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `6210f38c-a62c-41fc-992e-955eb38d2acc` (F0 frontal macro, ambas arcadas sin dientes); image_references → `c0ac8f3f-304e-43ce-b4ad-24ad58295267` (F1 frontal, implantes arriba y abajo); image_references → `44f3d12c-6d5d-47cd-bda1-bfaaa64ec74b` (F2 frontal, ambas prótesis puestas); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `2f2e08dc-8259-49fc-83f4-193c2db840f7`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. He has NO teeth at all in either jaw until the prostheses are placed. 0-1.5s: he sits in the black dental chair, a black cheek retractor holds his completely toothless mouth open (start image); the camera starts pushing in. 1.5-3s: the camera glides straight in to a frontal extreme close-up of the open mouth showing both the upper and the lower toothless gum ridges (reference image 1). 3-6s: the camera holds steady. Four titanium implants spin up into the upper gum and four spin down into the lower gum in quick succession, each stopping flush with a crisp metallic click, ending exactly as in reference image 2 (four upper, four lower). 6-8s: the complete upper full-arch bridge glides in and seats onto the upper implants, then the complete lower bridge seats onto the lower implants, each with a satisfying click, ending as in reference image 3. 8-10s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 10-12s: a gloved hand gently slides the retractor out of frame and he breaks into a big natural smile showing perfect new upper and lower teeth (end image). Audio: realistic foley only, synchronized to the action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when each bridge seats, a soft shimmer on the smile. No music, no voice.
```


## 29. generate_video_batch · `seedance_2_5` · 2026-12-09T00:37:10.465Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft": true, "duration": 12, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `6210f38c-a62c-41fc-992e-955eb38d2acc` (F0 frontal macro, ambas arcadas sin dientes); image_references → `c0ac8f3f-304e-43ce-b4ad-24ad58295267` (F1 frontal, implantes arriba y abajo); image_references → `44f3d12c-6d5d-47cd-bda1-bfaaa64ec74b` (F2 frontal, ambas prótesis puestas); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `f7aff8c1-2c41-4e1b-a11d-34a9cbeefa30`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. He has NO teeth at all in either jaw until the prostheses are placed. 0-1.5s: he sits in the black dental chair, a black cheek retractor holds his completely toothless mouth open (start image); the camera starts pushing in. 1.5-3s: the camera glides straight in to a frontal extreme close-up of the open mouth showing both the upper and the lower toothless gum ridges (reference image 1). 3-6s: the camera holds steady. Four titanium implants spin up into the upper gum and four spin down into the lower gum in quick succession, each stopping flush with a crisp metallic click, ending exactly as in reference image 2 (four upper, four lower). 6-8s: the complete upper full-arch bridge glides in and seats onto the upper implants, then the complete lower bridge seats onto the lower implants, each with a satisfying click, ending as in reference image 3. 8-10s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 10-12s: a gloved hand gently slides the retractor out of frame and he breaks into a big natural smile showing perfect new upper and lower teeth (end image). Audio: realistic foley only, synchronized to the action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when each bridge seats, a soft shimmer on the smile. No music, no voice.
```


## 30. generate_video · `seedance_2_5` · 2026-12-09T00:39:13.967Z

**Parámetros:** `{"model": "seedance_2_5", "mode": "omni_reference", "draft_job_id": "2f2e08dc-8259-49fc-83f4-193c2db840f7", "resolution": "1080p", "bitrate_mode": "high", "duration": 12, "aspect_ratio": "9:16", "generate_audio": true, "use_unlim": false}`

**Entradas:** start_image → `49a8290c-7c94-48c6-8f0a-8be12b108532` (K1 sin dientes + separador (plano medio)); image_references → `6210f38c-a62c-41fc-992e-955eb38d2acc` (F0 frontal macro, ambas arcadas sin dientes); image_references → `c0ac8f3f-304e-43ce-b4ad-24ad58295267` (F1 frontal, implantes arriba y abajo); image_references → `44f3d12c-6d5d-47cd-bda1-bfaaa64ec74b` (F2 frontal, ambas prótesis puestas); end_image → `47bf75bf-f2a3-433d-a866-827fa11cef9d` (K4 sonrisa final sin separador)


**Resultado:** `1618fcc9-3a8e-4513-9df5-4d1474631c92`

```text
One continuous single take, absolutely no cuts, vertical 9:16, photorealistic high-end dental commercial, dark charcoal studio background, soft cinematic key light. The camera rides a motion-control rig: every move starts slowly, accelerates smoothly and decelerates gently into its end position (ease-in ease-out S-curve), silky fluid motion, no jitter, no jumps, no dead pauses. The same 55-year-old man with salt-and-pepper hair and beard throughout. He has NO teeth at all in either jaw until the prostheses are placed. 0-1.5s: he sits in the black dental chair, a black cheek retractor holds his completely toothless mouth open (start image); the camera starts pushing in. 1.5-3s: the camera glides straight in to a frontal extreme close-up of the open mouth showing both the upper and the lower toothless gum ridges (reference image 1). 3-6s: the camera holds steady. Four titanium implants spin up into the upper gum and four spin down into the lower gum in quick succession, each stopping flush with a crisp metallic click, ending exactly as in reference image 2 (four upper, four lower). 6-8s: the complete upper full-arch bridge glides in and seats onto the upper implants, then the complete lower bridge seats onto the lower implants, each with a satisfying click, ending as in reference image 3. 8-10s: in one continuous move the camera pulls back to reveal his whole face; his eyes widen in happy surprise. 10-12s: a gloved hand gently slides the retractor out of frame and he breaks into a big natural smile showing perfect new upper and lower teeth (end image). Audio: realistic foley only, synchronized to the action: quiet clinic room tone, an airy whoosh on each camera move, a small electric driver whirr and a metallic click for each implant, a solid click when each bridge seats, a soft shimmer on the smile. No music, no voice.
```


## Tabla de job IDs

| Job ID | Qué es |
|---|---|
| `b7ce3db4-8dda-458b-95ce-36612291f0f8` | base0 (paciente base, ELEGIDA) |
| `6a9c1485-74ff-410b-bedd-08f8e1abc393` | base1 (descartada) |
| `49a8290c-7c94-48c6-8f0a-8be12b108532` | K1 sin dientes + separador (plano medio) |
| `7c06fb9b-aff4-45a3-8e41-b934dbb3445c` | K2 macro arcada inferior con 4 implantes |
| `0c905058-1f92-44e7-8dc8-8a6b45358890` | K3 dientes nuevos + separador, sorprendido |
| `47bf75bf-f2a3-433d-a866-827fa11cef9d` | K4 sonrisa final sin separador |
| `c5760615-6c2e-4ed8-8a1d-1ed2df531223` | M0 macro encía inferior sin implantes |
| `f2a7f97d-1ce6-40b3-807b-5232ad26d869` | M3 macro prótesis inferior puesta |
| `6210f38c-a62c-41fc-992e-955eb38d2acc` | F0 frontal macro, ambas arcadas sin dientes |
| `c0ac8f3f-304e-43ce-b4ad-24ad58295267` | F1 frontal, implantes arriba y abajo |
| `44f3d12c-6d5d-47cd-bda1-bfaaa64ec74b` | F2 frontal, ambas prótesis puestas |
| `183569bc-7d90-46de-a74f-c91a6f937dc5` | v1 clip1 |
| `b7d3f28d-0949-4f2c-a2c4-0c912119135b` | v1 clip2 |
| `880944b2-8f2b-4e02-84cb-0498854b9b7a` | v1 clip3 |
| `9431fef0-53c7-42b1-9172-e1d52205e3cc` | v1 clip4 (también usado en v2 como final) |
| `54ab006e-ac3c-409f-95dc-2ac4037f0864` | v2 clip A |
| `a9a26ba9-d15f-45ec-8f89-2610926a9144` | v2 clip B |
| `6cd0a099-dffd-4348-a4e2-900b4390970b` | v2 clip C |
| `14a6b97f-41d0-4f86-861f-5ee1ead5b41d` | v2 clip D |
| `5310faba-9635-4df5-b195-2306ad1a145f` | Seedance borrador d0 (15s, solo arcada inferior) |
| `91853e61-a081-43f5-a12b-90946467817c` | Seedance borrador d1 (15s) |
| `6e96ef33-db1c-4f16-b4a5-c8a8931796b4` | Seedance borrador d2 (12s, elegido en 1a ronda) |
| `dc94fe25-f47e-48e0-ab11-bb43c88076ef` | Seedance borrador d3 (12s, tenía un corte) |
| `78c38541-959e-4ff2-9bd5-76e9cc0c04aa` | Seedance 1080p de d2 (DESCARTADO: error clínico arcada superior) |
| `2f2e08dc-8259-49fc-83f4-193c2db840f7` | Seedance borrador fA ambas arcadas (ELEGIDO) |
| `f7aff8c1-2c41-4e1b-a11d-34a9cbeefa30` | Seedance borrador fB ambas arcadas |
| `1618fcc9-3a8e-4513-9df5-4d1474631c92` | Seedance 1080p FINAL (base del v3) |