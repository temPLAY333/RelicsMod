# RelicsEdits.md

## Resumen de hallazgos sobre archivos relevantes (2024-06)

- **menu/**: Recursos visuales de la UI (texturas, layouts).
- **script/**: Scripts de diálogo y lógica de batalla, potencial para menús interactivos.
- **event/**: Lógica de eventos, triggers, condiciones para activar menús y cambios de reliquias.
- **msg/**: Textos de menús, objetos y mensajes de la UI.
- **param/**: Parámetros del sistema, inventario, reliquias y stats.
- **action/script/**: Scripts .hks para lógica avanzada y modificadores.

### Siguiente objetivo
- Identificar archivos param/ específicos que controlan inventario y reliquias.
- Analizar cómo los eventos y scripts disparan menús personalizados.

_Mantener este resumen actualizado con cada hallazgo relevante._

---

## Cómo inspeccionar archivos para encontrar datos de reliquias/inventario

- **Archivos .hks (action/script/):** Ábrelos con un editor de texto. Busca funciones, variables o comentarios con palabras clave como relic, passive, item, inventory, goods, effect, id, name.
- **Archivos .luabnd/.emevd (script/, event/):** Desempaqueta con Yabber. Busca scripts o eventos que mencionen edición de inventario, menús personalizados o triggers relacionados con reliquias.
- **Archivos .msgbnd (msg/):** Desempaqueta con Yabber o MsgEditor. Busca textos de menús, objetos y descripciones de reliquias.
- **Archivos param (systemparam.parambnd.dcx, drawparam/*.gparam.dcx):** Desempaqueta con Yabber. Busca archivos .xml/.txt internos con listas de objetos, parámetros o efectos.

### Palabras clave útiles para buscar
relic, passive, item, inventory, goods, equip, param, effect, id, name, description

_Documenta aquí cualquier archivo, estructura o técnica relevante que ayude a identificar y editar reliquias o inventario._

## Planes para la edición de reliquias dentro del juego

### Plan A: Mecánica e interfaz de edición completamente dentro del juego

- Objetivo: Crear tanto la mecánica como la interfaz de edición de reliquias directamente en la UI del juego.
- Implica modificar archivos internos del juego (menús, scripts, eventos) para permitir al jugador editar reliquias y gastar moneda sin salir del juego.
- Desafíos: No existen ejemplos previos de mods que agreguen menús personalizados en ERN. Requiere investigación sobre archivos de interfaz y herramientas de modding avanzadas.
- Ventaja: Experiencia 100% integrada e inmersiva.

### Plan B: Interfaz in-game que se comunica con un mod externo

- Objetivo: Crear una interfaz dentro del juego que, al usarse, se comunique con un programa/mod externo (como el Editor de Reliquias) para modificar el archivo de guardado.
- El jugador accede a la interfaz en el juego, realiza la edición, y el mod externo aplica los cambios en el guardado (reliquias y moneda).
- Inspiración: Seamless Coop, que logra comunicación entre el juego y programas externos.
- Desafíos: Requiere lograr la comunicación entre la UI interna y el editor externo, lo cual no está documentado para ERN.
- Ventaja: Permite edición avanzada sin modificar tanto la lógica interna del juego.

---

Ambos planes requieren que la interfaz de edición esté dentro del juego. A medida que se obtenga información relevante sobre cómo implementar cada enfoque, se documentará y expandirá aquí.

---

## Tipos de archivos relevantes para modding de UI y lógica en ERN

### 1. Archivos de menú (`menu/`)
- **Extensiones comunes:** `.tpf.dcx`, `.sblytbnd.dcx`
- **Propósito:** Definen texturas, layouts y bundles de menús. Son clave para modificar o agregar elementos visuales a la interfaz del juego.
- **Edición:** Se requiere desempaquetar y volver a empaquetar usando herramientas como Yabber o UXM.

### 2. Archivos de scripts (`script/`)
- **Extensiones comunes:** `.luabnd.dcx`
- **Propósito:** Contienen scripts de lógica, IA y batallas. Pueden controlar comportamientos de personajes, enemigos y posiblemente lógica de menús.
- **Edición:** Se editan con Yabber y editores de texto/Lua. Cambios avanzados pueden requerir ingeniería inversa.

### 3. Archivos de eventos (`event/`)
- **Extensiones comunes:** `.emevd.dcx`
- **Propósito:** Definen la lógica de eventos del juego, triggers, condiciones y acciones en mapas. Pueden usarse para disparar menús o acciones especiales.
- **Edición:** Se editan con Yabber, DSMapStudio o EMEVD Editor.

### 4. Archivos de mensajes (`msg/`)
- **Extensiones comunes:** `.msgbnd.dcx`
- **Propósito:** Almacenan textos de menús, descripciones de objetos, nombres de items, etc. Necesarios para agregar o modificar textos en la UI.
- **Edición:** Se editan con Yabber y editores de mensajes específicos (ej: MsgEditor).

---

## Herramientas recomendadas para modding de ERN/Elden Ring

- **Yabber:** Para desempaquetar y empaquetar archivos .dcx, .bnd, .luabnd, .emevd, .msgbnd, etc.
- **DSMapStudio:** Para editar mapas, eventos y lógica avanzada.
- **UXM:** Para desempaquetar el juego base y acceder a archivos internos.
- **EMEVD Editor:** Para editar archivos de eventos .emevd.
- **MsgEditor:** Para editar archivos de mensajes .msgbnd.
- **Otros:** Hex editors y editores de texto para cambios manuales.

---

Esta sección se irá ampliando con ejemplos y flujos de trabajo concretos a medida que se avance en la investigación y pruebas.
## ¿Qué son las reliquias?

Las reliquias son objetos que otorgan efectos pasivos a los personajes. Pueden encontrarse, equiparse y, en este proyecto, fusionarse mediante un menu in-game a cambio de runas.

## Reglas de fusion

- Solo se pueden fusionar reliquias que no sean exclusivas de personajes o jefes.
- No se pueden crear reliquias con efectos unicos reservados para reliquias de personajes o jefes.
- Las reliquias "ilegales" son aquellas que otorgan efectos unicos, imposibles de obtener legitimamente, o que contienen el mismo efecto repetido.
- El color no es editable; solo se permiten fuentes del mismo color y resultado del mismo color.
- El tipo no es editable; solo se permiten fuentes del mismo tipo (normal o DeepOfNight).
- Los curses no son editables; quedan ligados al efecto positivo (paquete efecto-curses).
- El orden final de efectos se corrige automaticamente para cumplir la legalidad.
- El menu debe validar que la reliquia resultante sea legal antes de aplicar cambios.

## Criterios para reliquias ilegales/no editables

- Efectos de estado únicos (solo disponibles en personajes o jefes).
- Reliquias que alteran el sistema de guardado o progresión de forma no prevista.
- Reliquias que otorgan ventajas injustas o rompen el juego online.
- Reliquias unicas compradas en "Small Jar Bazaar" o "Collector Signboard" (segun Save Editor).

## Ejemplo de flujo de fusion

1. El jugador abre el menu de fusion de reliquias dentro del juego.
2. Selecciona multiples reliquias fuente del mismo color.
3. El menu muestra los efectos disponibles segun las reliquias fuente.
4. El jugador paga runas para aplicar la fusion.
5. El sistema valida y aplica la fusion.

---

Este archivo debe actualizarse con ejemplos concretos de reliquias ilegales/no editables a medida que se identifiquen.
