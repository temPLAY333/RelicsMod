# Documentación: Menú de fusion de reliquias (ERN)

## Descripción general
Este sistema permite fusionar reliquias dentro del juego Elden Ring Nightreign, reutilizando la logica y estructuras del Save Editor externo. El menu permite combinar efectos/curses de reliquias a cambio de runas, asegurando siempre la legalidad de las combinaciones.

## Archivos de referencia
- `relics_integration_notes.md`: Resumen técnico de estructuras, reglas y lógica clave.
- `relics_menu_implementation_plan.md`: Plan paso a paso para implementar el menú in-game.

## Resumen de integración
- **SourceDataHandler**: Carga y expone todos los datos de reliquias, efectos y pools.
- **RelicChecker**: Valida la legalidad de cualquier combinación de efectos/curses.
- **ItemState**: Permite crear, modificar y serializar reliquias en el save.

## Flujo de usuario
1. El jugador abre el menu de fusion desde el Mercado (Collector SignBoard).
2. Selecciona 1 a 3 reliquias fuente del mismo color y mismo tipo (normal o DeepOfNight).
3. Visualiza el pool de efectos disponible segun las reliquias seleccionadas.
4. Elige los efectos finales para la reliquia resultante; los curses quedan bloqueados al efecto.
5. El sistema ordena los efectos automaticamente y valida la combinacion y el costo en Murk.
6. Si es valida y el jugador confirma (pagando Murk), se actualiza el save.
7. El juego recarga el save y la reliquia fusionada esta disponible.

## Consideraciones
- Todas las reglas de legalidad y pools están centralizadas en la lógica del Save Editor.
- El sistema soporta reliquias normales y deep (DeepOfNight).
- El menu debe ser intuitivo y mostrar feedback inmediato sobre la validez de las combinaciones.
- El menu aparece en el hub, desbloqueado post-endgame (Collector SignBoard).

---

**Para detalles técnicos y ejemplos de código, consulta los otros archivos de documentación en esta carpeta.**
