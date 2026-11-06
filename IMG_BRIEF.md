# Image translation brief (French -> English) for the OpenBookRadio guide
Root: /tmp/claude-0/-home-claude/c286c674-8a19-5d80-a5e6-63610786f621/scratchpad/
- French originals: imgs/ (NEVER modify). English output: imgs_en2/ with the SAME filename (overwrite the copy there).
- Generator scripts (French) are in diy/*.py and gen_*.py. Never edit them: copy each script you need into diy_en/ (create it), keep helper imports working (diy/sch.py is a helper: copy it too if imported, or add diy/ to sys.path), translate every visible text (titles, labels, annotations, legends, axis labels, tick labels that are words), use decimal points instead of decimal commas, and change the save path so the PNG lands in imgs_en2/ (absolute path). Some scripts produce several images; only the images listed for you matter, but producing their siblings is fine.
- Terms: "fiche" -> "sheet" (e.g. "voir fiche A31" -> "see sheet A31"), "clé SDR" -> "SDR dongle", "BLU" -> "SSB", "ROS" -> "SWR", "écoute" -> "listening", "émission" -> "transmit", "antenne" -> "antenna", "bobine" -> "coil", "batterie" -> "battery", "régulateur de charge" -> "charge controller", "bornes" -> "terminals", "sonde" -> "probe" (temperature) or "radiosonde", "secteur" -> "mains".
- English text may be longer: check every label still fits its box and nothing overlaps; adjust font size or box width slightly if needed.
- ALWAYS view each resulting PNG with the Read tool and fix problems before finishing.
- Final message: list of images done, anything not done (max 8 lines).
