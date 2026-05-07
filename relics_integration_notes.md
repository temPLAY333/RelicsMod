# Notas técnicas: Integración de lógica de reliquias (ERN Save Editor)

## Estructuras y lógica clave

### 1. SourceDataHandler (source_data_handler.py)
- Singleton que carga y expone todos los datos de reliquias, efectos, nombres y pools desde CSV/XML.
- Métodos y propiedades:
  - `relics`: Diccionario de metadatos de reliquias.
  - `effects`: Diccionario de metadatos de efectos.
  - Métodos para obtener pools, nombres, y validar membresía de efectos en pools.
- Archivos de datos:
  - EquipParamAntique.csv (reliquias)
  - AttachEffectParam.csv (efectos)
  - AttachEffectTableParam.csv (pools de efectos)
  - XMLs de nombres (FMG)

### 2. RelicChecker (relic_checker.py)
- Clase central para validar la legalidad de reliquias y efectos.
- Reglas implementadas:
  - Rango de reliquias ilegales (`RELIC_GROUPS['illegal']`).
  - Efectos/curses deben pertenecer a pools válidos.
  - Efectos deep-only requieren curse.
  - No duplicar `compatibilityId` (conflict ID).
  - Orden de efectos por `overrideEffectId`.
- Métodos:
  - `check_invalidity(relic_id, effects, ...)` → Razón de ilegalidad.
  - `is_strict_invalid(...)` y helpers para reglas avanzadas.

### 3. ItemState (inventory_handler.py)
- Representa el estado de una reliquia en el guardado.
- Métodos para crear, parsear y modificar reliquias (normal/deep).
- Propiedades para acceder y modificar efectos/curses.
- Métodos para serializar/deserializar a bytes.

## Flujo de integración sugerido (fusion de reliquias)
1. Usar `SourceDataHandler` para cargar y listar todas las reliquias y efectos disponibles.
2. Agregar una opcion extra al menu del Mercado (Collector SignBoard).
3. Permitir seleccionar varias reliquias fuente del mismo color.
4. Construir un pool de efectos a partir de las reliquias seleccionadas.
5. Permitir elegir los efectos finales (y curses si aplica) solo desde ese pool.
6. Calcular el costo en runas segun cantidad de efectos, cantidad de reliquias fuente y si es DeepOfNight.
7. Validar la combinacion con `RelicChecker` antes de aplicar.
8. Aplicar cambios al guardado usando `ItemState`, consumir reliquias fuente y cobrar runas.
9. Guardar y recargar el save para reflejar los cambios en el juego.

## Reglas de fusion
- El color no es editable; solo se permite fusionar reliquias del mismo color y crear un resultado del mismo color.
- El tipo no es editable; solo se permite fusionar reliquias del mismo tipo (normal o DeepOfNight).
- Los efectos disponibles provienen solo de las reliquias fuente seleccionadas (1 a 3).
- Los curses no son editables; quedan ligados al efecto positivo elegido (efecto-curses como paquete).
- El costo en Murk es: 500 + suma(cantidad de efectos en cada fuente) * 500, y x3 si el tipo es DeepOfNight.
- El orden final se corrige automaticamente para cumplir `overrideEffectId`.
- La legalidad final se valida con `RelicChecker` (pools, conflictos, orden, deep-only).

## Candidatos para enganchar el Collector SignBoard
- En el mod NBoss Arena aparecen ediciones en [Nightreign Boss Arena-449-3-1-13-1777569631/Nightreign Boss Arena 3.1.13/mod/event/common_func.emevd.dcx.js](Nightreign%20Boss%20Arena-449-3-1-13-1777569631/Nightreign%20Boss%20Arena%203.1.13/mod/event/common_func.emevd.dcx.js) con flags de desbloqueo de tienda (ej. 12004401, 12004402, 12004404, 12004406).
- Archivos candidatos para modificar el menu del hub:
  - script/talk/m10_00_00_00.talkesdbnd.dcx
  - script/talk/m00_00_00_00.talkesdbnd.dcx
  - event/m10_00_00_00.emevd.dcx

## Notas adicionales
- Todos los IDs de efectos y reliquias son únicos y mapeados por los dataframes.
- Los pools determinan qué efectos/curses son válidos para cada slot.
- La logica de "DeepOfNight"/deep relics esta soportada por los metadatos y reglas de validacion.
- En textos de NPC, "Collector Signboard" aparece como ID 100130 (NpcName.fmg.xml del Save Editor).
- El Save Editor ya implementa toda la lógica de legalidad y manipulación, solo hay que reutilizarla.

---

# Referencias de código
- `relic_checker.py`: lógica de validación y reglas.
- `inventory_handler.py`: manipulación de reliquias en el save.
- `source_data_handler.py`: carga y acceso a datos de pools, efectos y reliquias.
