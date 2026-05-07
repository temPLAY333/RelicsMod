# Herramientas de Modding para Elden Ring/ERN

## Herramientas disponibles (carpeta tools)

- Varias herramientas de la comunidad (Yabber, DSMapStudio, UXM, MsgEditor, etc.)
- La mayoría son ejecutables con interfaz gráfica (GUI), no CLI.
- Actualmente no es posible automatizar su uso desde consola/CLI, por lo que requieren intervención manual.

## Notas importantes

- Si se encuentran versiones CLI o scripts alternativos, se recomienda agregarlos para facilitar la automatización.
- Documentar cualquier herramienta nueva agregada a la carpeta tools.

---

# Guía básica de uso de herramientas de modding

## 1. Yabber
- **Función:** Desempaquetar y empaquetar archivos .dcx, .bnd, .luabnd, .emevd, .msgbnd, etc.
- **Uso:**
  1. Arrastra el archivo sobre Yabber.exe para desempaquetar.
  2. Modifica los archivos extraídos.
  3. Arrastra la carpeta resultante sobre Yabber.exe para volver a empaquetar.

## 2. DSMapStudio
- **Función:** Edición avanzada de mapas, eventos y lógica.
- **Uso:**
  1. Abre DSMapStudio.exe.
  2. Selecciona la carpeta del juego y el mod a editar.
  3. Edita mapas, eventos, scripts y guarda los cambios.

## 3. UXM
- **Función:** Desempaquetar el juego base para acceder a archivos internos.
- **Uso:**
  1. Ejecuta UXM.exe.
  2. Selecciona la ruta del ejecutable del juego.
  3. Haz click en "Unpack" y luego en "Patch".

## 4. MsgEditor
- **Función:** Editar textos de menús, objetos y mensajes.
- **Uso:**
  1. Abre MsgEditor.exe.
  2. Carga el archivo .msgbnd.dcx a editar.
  3. Modifica los textos y guarda.

---

## Recomendaciones
- Haz siempre una copia de seguridad de los archivos originales antes de modificar.
- Consulta la documentación y foros de la comunidad para ejemplos y mejores prácticas.
- Si encuentras una versión CLI de alguna herramienta, documenta su uso para facilitar la automatización.

---

Actualiza este documento cada vez que agregues una nueva herramienta o descubras una forma de automatizar el proceso.

---

## Smithbox
- **Función:** Herramienta avanzada para edición y visualización de modelos 3D, animaciones y recursos de FromSoftware.
- **Uso:**
  1. Ejecuta Smithbox.exe.
  2. Abre archivos de modelos, animaciones o recursos del juego para visualizarlos o editarlos.
  3. Permite inspeccionar estructuras internas útiles para modding visual y de gameplay.

---

# Estado actual tras desempaquetar ERN con UXM

Al usar UXM para desempaquetar Elden Ring Nightreign (ERN), la estructura de archivos del juego ahora está fragmentada y accesible:
- Se pueden ver carpetas y archivos individuales de menú, scripts, eventos, mensajes, modelos, texturas, etc.
- Esto permite analizar y modificar partes específicas del juego sin depender de grandes archivos empaquetados.

## Próximos pasos y hallazgos
- Investigar la estructura de carpetas y archivos desempaquetados para identificar:
  - Dónde se definen los menús y la UI.
  - Cómo se organizan los scripts y eventos.
  - Qué archivos controlan la lógica de reliquias, inventario y moneda.
- Documentar ejemplos concretos de archivos relevantes y su función.

Este documento se irá ampliando con los hallazgos y ejemplos a medida que se exploren los archivos desempaquetados.

---

# Hallazgos sobre la estructura interna de ERN tras el desempaquetado

## Carpetas y ejemplos concretos de archivos clave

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

- **chr/** y **parts/**
  - chr/c0000.anibnd.dcx (modelo y animaciones de personaje)
  - parts/hd_m_1000.partsbnd.dcx (parte de armadura/casco)

- **action/script/**
  - action/script/ (carpeta para scripts .hks, lógica avanzada)

## Relevancia para modding
- La combinación de archivos en menu/, script/, event/, msg/ y param/ permite modificar la UI, lógica, inventario y reliquias.
- Los archivos .hks en action/script/ pueden ser clave para modificar comportamientos avanzados.

---

### Recomendaciones de inspección

- Desempaquetar archivos .dcx, .bnd, .luabnd, .emevd, .msgbnd con Yabber para acceder a su contenido interno.
- Buscar archivos .xml o .txt dentro de param/ y systemparam/ para listas de objetos, parámetros, reliquias, inventario, etc.
- Buscar palabras clave: relic, passive, item, inventory, goods, equip, param, effect, id, name, description.
- Documentar cualquier archivo que contenga listas/tablas de objetos, efectos o parámetros.
- Usar MsgEditor para editar textos de menú y objetos en archivos .msgbnd.dcx.

_Actualizar con nuevos ejemplos y hallazgos a medida que se avance._

## Próximos pasos
- Analizar archivos específicos de param/ para identificar parámetros de inventario y reliquias.
- Investigar cómo se relacionan los scripts de diálogo y eventos con la aparición de menús personalizados.
- Documentar ejemplos de archivos modificados por mods existentes (como NBoss Arena) para entender el flujo de cambios en la UI.

Este apartado se actualizará con ejemplos y rutas concretas a medida que se profundice en la exploración.

---

# Cómo inspeccionar archivos clave con Yabber

## Archivos .dcx, .bnd, .luabnd, .emevd, .msgbnd
- Arrastra el archivo sobre Yabber.exe para desempaquetar.
- Se creará una carpeta con el mismo nombre, que contendrá los archivos internos (por ejemplo, .xml, .txt, .bin, .luabnd, .emevd, etc.).
- Para archivos param, busca archivos .xml o .txt que contengan listas de objetos, parámetros o nombres relacionados con inventario, reliquias, items, goods, passive, relic, etc.
- Para archivos msgbnd, busca textos de objetos, menús y descripciones.
- Para archivos .hks, ábrelos con un editor de texto para buscar funciones, variables o comentarios relacionados con reliquias, inventario o moneda.

## Recomendaciones para identificar datos relevantes
- Usa la búsqueda de palabras clave como: relic, passive, item, inventory, goods, equip, param, effect, id, name, description.
- Documenta cualquier archivo o estructura que contenga listas o tablas de objetos, efectos o parámetros.
- Si encuentras archivos binarios sin formato legible, busca herramientas de la comunidad para convertirlos a .xml o .txt.

## Ejemplo de inspección
- Desempaqueta systemparam.parambnd.dcx y drawparam/*.gparam.dcx para buscar parámetros globales.
- Desempaqueta archivos .msgbnd.dcx de msg/common y msg/engus para buscar textos de menús y objetos.
- Desempaqueta archivos .emevd.dcx de event/ para buscar triggers de menús o edición de inventario.

_Actualiza este documento con cada hallazgo relevante o nueva técnica de inspección._