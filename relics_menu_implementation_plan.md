# Plan de implementación: Menú in-game de fusion de reliquias (ERN)

## Objetivo
Crear un menu dentro del juego que permita al jugador fusionar reliquias (pasivas) a cambio de runas, reutilizando la logica y estructuras del Save Editor.

## 1. Preparación y dependencias
- Integrar los módulos clave del Save Editor:
  - `SourceDataHandler` para cargar datos de reliquias/efectos.
  - `RelicChecker` para validar cambios.
  - `ItemState` para manipular el save.
- Asegurarse de tener acceso a los CSV/XML de datos y a la estructura del save.

## 2. UI/UX del menu
- Agregar la opcion "Fusionar Runas" en el Mercado (Collector SignBoard) como entrada extra.
- Listar todas las reliquias del jugador y permitir seleccionar 1 a 3 fuentes.
- Filtrar por color y tipo: todas las fuentes deben ser del mismo color y tipo (normal o DeepOfNight).
- Construir un pool de efectos a partir de las reliquias fuente seleccionadas.
- Permitir elegir los efectos finales desde ese pool; los curses quedan bloqueados.
- Ordenar automaticamente los efectos en el orden valido.
- Mostrar costo total en Murk antes de confirmar.
- Validar en tiempo real la legalidad de la combinacion elegida (feedback inmediato).

## 3. Logica de fusion y validacion
- Al fusionar reliquias:
  1. Reunir reliquias fuente y verificar mismo color y tipo.
  2. Obtener pools validos para cada slot desde `SourceDataHandler`.
  3. Construir pool de efectos solo con los efectos de las fuentes.
  4. Bloquear curses al efecto positivo seleccionado.
  5. Ordenar automaticamente los efectos a un orden valido.
  6. Validar la combinacion elegida con `RelicChecker.check_invalidity()`.
  7. Calcular costo (Murk): 500 + suma(effects_en_fuentes) * 500; x3 si el tipo es DeepOfNight.
  8. Si es valida, actualizar el objeto `ItemState` correspondiente.
  9. Consumir reliquias fuente y serializar el nuevo estado en el save.

## 4. Guardado y recarga
- Escribir los cambios en el save.
- Recargar el save en el juego para reflejar los cambios.

## 5. Consideraciones tecnicas
- Manejar correctamente los tipos de reliquia (normal/deep).
- Respetar las reglas de legalidad y pools para evitar reliquias ilegales.
- El color no es editable; solo fusionar del mismo color.
- El tipo no es editable; solo fusionar del mismo tipo.
- Los curses no son editables; quedan ligados al efecto positivo.
- Permitir revertir cambios antes de confirmar.
- Documentar todo el flujo y las reglas en el codigo y en la documentacion del mod.

## 6. Referencias
- Ver `relics_integration_notes.md` para detalles técnicos y estructuras.
- Ver código fuente del Save Editor para ejemplos de uso de cada clase.
