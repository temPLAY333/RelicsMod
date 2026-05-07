# ERN.md

## Hallazgos sobre la estructura interna tras desempaquetar ERN (2024-06)

- **menu/**: Recursos visuales y layouts de la UI.
- **script/**: Scripts de diálogo y lógica de batalla.
- **event/**: Lógica de eventos, triggers, condiciones.
- **msg/**: Textos de menús, objetos y mensajes de la UI.
- **param/**: Parámetros del sistema, inventario, reliquias y stats.
- **action/script/**: Scripts .hks para lógica avanzada.

### Ejemplo de rutas y archivos:
	- menu/xxxxxx.tpf.dcx (texturas de menú)
	- script/talkesdbnd.dcx (diálogos)
	- event/common_func.emevd.dcx (eventos globales)
	- msg/engus/item.msgbnd.dcx (textos de objetos en inglés)
	- param/EquipParamGoods.param (parámetros de objetos)
	- action/script/modifier.hks (modificadores de lógica)


### Ejemplos concretos de rutas y archivos clave

- **menu/**
	- menu/71_maptile_m10.tpf.dcx (textura de menú de mapa)
	- menu/71_maptile_m05.tpf.dcx (textura de menú de mapa)
	- menu/71_maptile_m03.tpf.dcx (textura de menú de mapa)

- **script/**
	- script/talk/m60_00_00_00.talkesdbnd.dcx (diálogos de mapa)
	- script/aicommon.luabnd.dcx (lógica de IA común)
	- script/781000_logic.luabnd.dcx (lógica de batalla específica)

- **event/**
	- event/m60_45_39_50.emevd.dcx (evento de mapa)
	- event/common_func.emevd.dcx (eventos globales)
	- event/eventflag/openmap.eventflagalloclist.dcx (flags de evento de mapa)

- **msg/**
	- msg/common/menu.msgbnd.dcx (textos de menú comunes)
	- msg/engus/ngword.msgbnd.dcx (palabras prohibidas en inglés)
	- msg/engus/item.msgbnd.dcx (textos de objetos en inglés, si existe)

- **param/**
	- param/systemparam/systemparam.parambnd.dcx (parámetros globales del sistema)
	- param/drawparam/s60_44_0010.gparam.dcx (parámetros gráficos de mapa)

- **action/script/**
	- action/script/ (carpeta para scripts .hks, lógica avanzada)

---

### Recomendaciones de inspección

- Desempaquetar archivos .dcx, .bnd, .luabnd, .emevd, .msgbnd con Yabber para acceder a su contenido interno.
- Buscar archivos .xml o .txt dentro de param/ y systemparam/ para listas de objetos, parámetros, reliquias, inventario, etc.
- Buscar palabras clave: relic, passive, item, inventory, goods, equip, param, effect, id, name, description.
- Documentar cualquier archivo que contenga listas/tablas de objetos, efectos o parámetros.
- Usar MsgEditor para editar textos de menú y objetos en archivos .msgbnd.dcx.

_Actualizar con nuevos ejemplos y hallazgos a medida que se avance._

## Contexto del juego

Elden Ring Nightreign (ERN) es la carpeta del juego Base, junto con su DLC. Tambien tiene adentro suyo el mod Seamless-coop. Esa carpeta y ese ejecutable no forman parte de la carpeta base del juego.

## Funcionamiento y archivos relevantes

- **Carpeta base del juego:** `ELDEN RING NIGHTREIGN/`
- **Mod de ejemplo:** `MMV-ERNightreign/` (útil para aprender cómo se estructuran los mods)
- **Motor de mods:** `me3/` (contiene documentación y herramientas para modding)
- **Editor de reliquias:** `Elden-Ring-Nightreign-Save-Editor/` (referencia para manipulación de reliquias, pero no es un mod in-game)

### Archivos importantes dentro del juego

- `event/`, `script/`, `msg/`, `parts/`, `chr/`: Definen eventos, scripts, mensajes, partes del mapa y personajes.
- `mod/`: Carpeta donde se instalan los mods.
- `SeamlessCoop/`: Permite juego online modificado.

### ¿Qué define qué?

- **Objetos y reliquias:** Generalmente definidos en archivos de `event/`, `script/` y `msg/`.
- **Menús y UI:** Modificables mediante scripts y archivos de interfaz en `menu/` o `script/`.
- **Efectos y estados:** Definidos en archivos de `event/` y `script/`.

---

Consulta este archivo para entender la estructura y funcionamiento de ERN antes de modificar o crear nuevos mods.

---

## Mod destacado: Nightreign Boss Arena (NBoss Arena)

**Ubicación:** Nightreign Boss Arena-449-3-1-13-1777569631/

Este mod es especialmente relevante porque modifica de forma significativa una de las interfaces principales del juego. Analizar cómo funciona, qué archivos toca y cómo logra los cambios en la UI es clave para replicar o inspirar la creación de menús personalizados.

**Puntos a investigar:**
- ¿Qué archivos modifica para alterar la interfaz?
- ¿Qué tipo de cambios visuales y funcionales introduce?
- ¿Cómo se estructura el mod para lograr estos cambios?

Documentar y entender el funcionamiento de NBoss Arena es fundamental para avanzar en la creación de una interfaz de edición de reliquias dentro del juego.
