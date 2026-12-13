# GameVision AI

## **Identificación de las necesidades de información**

### **Finalidad del uso de los datos**

GameVision AI es un proyecto de analítica deportiva orientado a **facilitar la toma de decisiones de los profesionales del fútbol mediante el tratamiento, análisis e interpretación de datos deportivos,** estableciéndose como usuario objetivo principal del producto mínimo viable el analista de scouting.

El proyecto se centra en el **análisis descriptivo y comparativo del rendimiento individual de los futbolistas,** con el propósito de proporcionar información objetiva, contextualizada y comprensible que contribuya a los procesos de evaluación, identificación y comparación de jugadores.

Para ello, se pretende analizar las acciones realizadas por los futbolistas durante los partidos, identificando **patrones de comportamiento, fortalezas, debilidades y diferencias entre perfiles deportivos.**

Se utilizarán datos de eventos deportivos reales que permitan construir indicadores de rendimiento, teniendo en cuenta la posición deportiva, el tiempo de participación y el contexto del encuentro, con el objetivo de favorecer comparaciones coherentes y reducir los sesgos derivados de las diferencias en las condiciones de participación.

Asimismo, se contempla la incorporación progresiva de técnicas estadísticas, de aprendizaje automático e inteligencia artificial que permitan identificar patrones de rendimiento, agrupar jugadores con características similares, facilitar la búsqueda de perfiles deportivos y apoyar la interpretación de los resultados.

La aplicación concreta de estas técnicas estará condicionada por las características, la calidad y las posibilidades analíticas de los datos, así como por los objetivos de las distintas actividades del proyecto transversal.

De acuerdo con la delimitación del ámbito competitivo establecida en el apartado A.3, se utilizarán como punto de partida los datos de la **Primera División masculina de fútbol de España (LaLiga), correspondientes a la temporada 2015/2016**, disponibles en StatsBomb Open Data.

La cobertura competitiva de la temporada se encuentra respaldada documentalmente. No obstante, deberán verificarse de forma reproducible la cobertura efectiva, la integridad, la estructura, la calidad y la adecuación de los datos a las necesidades del proyecto.

La incorporación de fuentes adicionales estará condicionada a la comprobación de su necesidad, disponibilidad, calidad, cobertura, compatibilidad y condiciones de uso.

La delimitación definitiva del ámbito posicional, analítico y funcional del producto mínimo viable se realizará de manera progresiva, atendiendo a los resultados obtenidos durante las fases de adquisición, análisis exploratorio y tratamiento de los datos, así como durante las posteriores actividades del proyecto transversal.

La finalidad última del proyecto es **transformar los datos deportivos en información útil para el analista de scouting**, complementando su conocimiento y criterio técnico y contribuyendo a una toma de decisiones fundamentada en evidencias.

### **Clasificación de las necesidades de información**

#### Criterio de clasificación

A partir de la finalidad y el alcance general del proyecto y de las necesidades del usuario objetivo se han determinado las necesidades de información que permitirán abordar los procesos de análisis descriptivo y comparativo del rendimiento individual de los futbolistas.

Para su identificación y organización se ha adoptado un **criterio de clasificación funcional**, agrupando las necesidades de información **en función de su finalidad dentro del producto**, con independencia de la estructura técnica de las fuentes de datos disponibles.

Este enfoque permite establecer una **relación directa entre los objetivos del proyecto, las necesidades de información, las variables requeridas y los indicadores de rendimiento** que se desarrollarán posteriormente.

La clasificación tiene carácter general y preliminar. La identificación de una necesidad de información no implica necesariamente su incorporación al producto mínimo viable ni presupone la disponibilidad de los datos necesarios para satisfacerla.

Su incorporación efectiva estará condicionada por los resultados de la identificación de variables, la evaluación de las fuentes, el análisis exploratorio de los datos y la posterior delimitación del alcance del producto.

Se establecen cinco categorías principales:

| Código | Categoría | Finalidad |
| --- | --- | --- |
| C01 | Información de **identificación** | Identificar inequívocamente las entidades deportivas objeto de análisis. |
| C02 | Información de **contextualización deportiva** | Conocer las circunstancias en las que se produce el rendimiento individual. |
| C03 | Información sobre el **rendimiento deportivo** | Analizar las acciones realizadas por los jugadores y sus resultados. |
| C04 | Información sobre el **comportamiento deportivo** | Identificar patrones espaciales, temporales y situacionales de los futbolistas. |
| C05 | Información sobre **calidad, procedencia y gobernanza de los datos** | Evaluar la adecuación, fiabilidad, trazabilidad y condiciones de utilización de la información. |

A cada necesidad de información se le asigna un **identificador único**, con el propósito de facilitar su documentación, seguimiento y trazabilidad durante las distintas fases del proyecto.

#### **Información de identificación (C01)**

Esta categoría comprende la información necesaria para identificar de manera inequívoca las entidades deportivas que intervienen en el análisis y establecer relaciones entre ellas.

| ID | Necesidad de información | Descripción | Justificación |
| --- | --- | --- | --- |
| **NI-01** | Identificación de **jugadores** | Información que permita identificar y distinguir a los futbolistas objeto de análisis, así como conocer sus características deportivas relevantes. | El jugador constituye la unidad principal de análisis del proyecto. Su correcta identificación permite asociar las acciones deportivas a cada futbolista, construir perfiles individuales y evitar errores de atribución. |
| **NI-02** | Identificación de **equipos** | Información que permita identificar los equipos a los que pertenecen los jugadores durante los periodos analizados y los equipos contra los que compiten. | Permite contextualizar el rendimiento individual dentro de una estructura colectiva y analizar las posibles diferencias derivadas del entorno deportivo. |

#### Información de contextualización deportiva (C02)

Esta categoría comprende la información necesaria para interpretar el **rendimiento** de los futbolistas teniendo en cuenta las circunstancias competitivas y deportivas en las que desarrollan su actividad.

| ID | Necesidad de información | Descripción | Justificación |
| --- | --- | --- | --- |
| **NI-03** | **Contexto competitivo** | Información relativa a las **competiciones**, **temporadas** y **periodos** en los que participan los jugadores. | Permite delimitar el universo de análisis, establecer grupos de comparación y contextualizar los resultados obtenidos. |
| **NI-04** | **Contexto del encuentro** | Información relativa a los **partidos** en los que participan los futbolistas, incluyendo sus **características y resultados.** | Permite relacionar las acciones individuales con el encuentro en el que se producen y comprender las circunstancias generales del rendimiento. |
| **NI-05** | **Posición y función deportiva** | Información sobre las **posiciones ocupadas** y, cuando los datos lo permitan, las **funciones desempeñadas** por los jugadores durante los encuentros. | Permite establecer comparaciones entre perfiles deportivos semejantes y seleccionar indicadores adecuados a las responsabilidades de cada jugador. |
| **NI-06** | **Participación deportiva** | Información sobre el grado de participación de los futbolistas en los encuentros y durante el periodo analizado. | Permite contextualizar el volumen de acciones realizadas, normalizar los indicadores de rendimiento y establecer criterios mínimos de participación que favorezcan comparaciones más fiables. |

#### Información sobre el rendimiento deportivo (C03)

Esta categoría constituye el núcleo principal del análisis desarrollado en GameVision AI. Comprende la información relativa a las **acciones realizadas por los futbolistas y** a los **resultados** de dichas acciones, considerando las diferentes dimensiones del rendimiento individual.

| ID | Necesidad de información | Descripción | Justificación |
| --- | --- | --- | --- |
| **NI-07** | **Rendimiento ofensivo** | Información sobre las acciones relacionadas con la **generación de ocasiones,** la **finalización de jugadas** y la contribución a la producción ofensiva del equipo. | Permite evaluar la aportación ofensiva de los jugadores, identificar fortalezas y debilidades y comparar perfiles en función de su capacidad de generación y finalización de ocasiones. |
| **NI-08** | **Distribución y progresión del balón** | Información relativa a la **circulación, conservación, conducción y progresión del balón** mediante las acciones realizadas por los futbolistas. | Permite analizar la capacidad de los jugadores para participar en la construcción del juego, generar ventajas y facilitar el avance del equipo. |
| **NI-09** | **Rendimiento defensivo** | Información relativa a las acciones orientadas a **recuperar el balón,** **dificultar el avance del adversario** y **evitar situaciones de peligro.** | Permite evaluar la contribución defensiva individual y establecer comparaciones entre jugadores con responsabilidades defensivas similares. |
| **NI-10** | **Rendimiento específico de porteros** | Información relativa a las acciones propias de la posición de portero, incluyendo la **protección de la portería,** las **intervenciones defensivas** y la **participación en la distribución del balón.** | Permite contemplar una posición deportiva cuyas funciones y criterios de rendimiento presentan diferencias significativas respecto al resto de los jugadores. Su incorporación efectiva dependerá de la delimitación del alcance del producto mínimo viable. |

#### Información sobre el comportamiento deportivo (C04)

Esta categoría comprende la información necesaria para analizar los **patrones de comportamiento de los futbolistas**, considerando la **localización**, el **momento** y las **circunstancias** en las que se producen las acciones deportivas.

| ID | Necesidad de información | Descripción | Justificación |
| --- | --- | --- | --- |
| **NI-11** | **Comportamiento espacial** | Información relativa a la **localización de las acciones realizadas** por los futbolistas dentro del terreno de juego. | Permite identificar **zonas de intervención, patrones espaciales** y diferencias en la **utilización del espacio** entre jugadores. |
| **NI-12** | **Comportamiento temporal** | Información relativa al **momento y** a la **secuencia temporal** en que se producen las acciones deportivas. | Permite analizar la **distribución de las intervenciones** a lo largo de los encuentros, identificar patrones temporales y estudiar la **evolución del rendimiento**. |
| **NI-13** | **Contexto táctico y situacional** | Información relativa a las **circunstancias deportivas en las que se producen las acciones,** incluyendo, cuando los datos lo permitan, **situaciones de presión, fases del juego, posesión y estado del marcador.** | Permite interpretar las acciones considerando las condiciones en las que se realizan y distinguir **perfiles de comportamiento que podrían presentar resultados cuantitativos similares.** |

El análisis del comportamiento deportivo estará condicionado por la naturaleza y granularidad de los datos disponibles. Los datos de eventos permiten analizar las acciones registradas y su contexto, pero no necesariamente proporcionan información continua sobre los desplazamientos y posicionamientos de los futbolistas durante los encuentros.

#### Información sobre calidad, procedencia y gobernanza de los datos (C05)

Esta categoría tiene carácter transversal y comprende la información necesaria para **evaluar la adecuación de los datos a los objetivos del proyecto, garantizar su trazabilidad y determinar las condiciones bajo las cuales pueden ser utilizados.**

A diferencia de las categorías anteriores, no constituye una dimensión del rendimiento deportivo, sino un conjunto de necesidades relacionadas con la gestión y utilización responsable de la información.

| ID | Necesidad de información | Descripción | Justificación |
| --- | --- | --- | --- |
| **NI-14** | **Calidad y cobertura de los datos** | Información relativa a la i**ntegridad, completitud, consistencia, granularidad, cobertura temporal y representatividad** de los datos disponibles. | Permite determinar si los **datos** son **adecuados** para los objetivos del producto, identificar **limitaciones** y evitar conclusiones fundamentadas en información insuficiente o sesgada. |
| **NI-15** | **Procedencia y condiciones de uso** | Información relativa al **origen** de los datos, su **metodología de obtención, documentación, frecuencia de actualización, condiciones de acceso, licencias, requisitos de protección de datos y restricciones de utilización.** | Permite favorecer la **trazabilidad**, **reproducibilidad** y **utilización responsable** de la información, así como determinar la **adecuación de las condiciones de acceso y uso de los datos a los objetivos académicos y técnicos del proyecto transversal.** |

### **Identificación de las variables necesarias**

#### **Finalidad y metodología de identificación**

A partir de las necesidades de información identificadas, se procede a determinar las variables potencialmente necesarias para desarrollar los procesos de análisis descriptivo y comparativo del rendimiento individual de los futbolistas.

La identificación de las variables se fundamenta en:

- La **finalidad y el alcance general de GameVision AI.**
- Las **necesidades del analista de scouting** como usuario objetivo.
- Las **necesidades de información** previamente identificadas.
- La **naturaleza de los datos** de eventos deportivos.
- La **necesidad de contextualizar** y favorecer la **comparabilidad** del rendimiento individual.

Para la identificación de las variables se adopta un **enfoque conceptual y funcional**, atendiendo a la información que se necesita conocer, con independencia de la denominación técnica y de la estructura que presenten los datos en las fuentes de origen.

Este enfoque permite establecer una relación de trazabilidad entre las necesidades del usuario, las necesidades de información, las variables requeridas y los indicadores de rendimiento que podrán desarrollarse posteriormente.

La identificación de una variable no presupone su disponibilidad efectiva en las fuentes de datos ni implica necesariamente su incorporación al producto mínimo viable.

#### **Criterios de clasificación**

##### Clasificación según la forma de obtención

Atendiendo a la naturaleza de la información y al procedimiento previsto para su obtención, se establecen las siguientes clases:

| Código | Clase | Descripción |
| --- | --- | --- |
| VD | **Variable directa** | Variable cuya información puede encontrarse **registrada directamente en la fuente de origen.** |
| VC | Variable **calculada** | Variable cuya obtención **requiere operaciones de cálculo, transformación, agregación o combinación de datos.** |
| MD | **Metadato** | Información relativa a la **procedencia, estructura, características o condiciones de utilización de los datos.** |

La clasificación asignada tiene carácter preliminar y deberá contrastarse con la documentación técnica y la estructura real de las fuentes de datos.

#### **Identificación y documentación de las variables**

A cada variable o elemento de información se le asigna un **identificador único** mediante la nomenclatura **VAR-XXX**, con el propósito de facilitar su documentación, seguimiento y trazabilidad.

Para su identificación se consideran los siguientes **atributos**:

- **Identificador**: Código único asignado a la variable.
- **Nombre**: Denominación conceptual de la variable.
- **Descripción**: Definición de la información que representa.
- **Necesidad de información asociada:** Necesidad o conjunto de necesidades de información a las que contribuye.
- **Clase**: Clasificación preliminar según su forma de obtención.
- **Granularidad**: Nivel de detalle o unidad de observación al que corresponde la información.

#### **Variables de identificación (C01)**

Esta categoría comprende las variables necesarias para identificar inequívocamente a los **futbolistas y equipos** que intervienen en el análisis, así como para establecer las relaciones existentes entre las entidades deportivas.

##### **NI-01. Identificación de jugadores**

| ID | Variable | Descripción | Clase | Granularidad | Justificación |
| --- | --- | --- | --- | --- | --- |
| **VAR-001** | **Identificador del jugador** | Código único asociado al futbolista dentro de la fuente de datos. | VD | Jugador | Permite identificar inequívocamente a cada futbolista dentro de la fuente, relacionar sus registros y evitar errores de atribución derivados de nombres coincidentes o diferentes denominaciones. |
| **VAR-002** | **Nombre del jugador** | Nombre registrado del futbolista. | VD | Jugador | Facilita la identificación, búsqueda y consulta de los futbolistas por parte del analista de scouting, proporcionando una representación comprensible de la entidad analizada. |
| **VAR-003** | **Nombre deportivo** | Nombre habitual, abreviado o deportivo del futbolista. | VD | Jugador | Facilita la identificación y búsqueda de futbolistas conocidos mediante nombres habituales, abreviados o deportivos diferentes de su nombre completo. |
| **VAR-004** | **Fecha de nacimiento** | Fecha de nacimiento del jugador. | VD | Jugador | Permite calcular la edad del futbolista en una fecha de referencia del periodo competitivo analizado. Su utilización deberá limitarse a los casos en los que resulte necesaria para la finalidad del proyecto. |
| **VAR-005** | **Edad** | Edad del jugador en una fecha de referencia del periodo analizado. | VC | Jugador-periodo | Permite calcular la edad del futbolista en una fecha de referencia del periodo competitivo analizado. Su utilización deberá limitarse a los casos en los que resulte necesaria para la finalidad del proyecto. |
| **VAR-006** | **Nacionalidad** | Nacionalidad registrada del futbolista. | VD | Jugador | Proporciona información descriptiva complementaria para la identificación y consulta de los perfiles deportivos, sin constituir una medida del rendimiento individual. |
| **VAR-007** | **Dorsal** | Número de camiseta utilizado durante el encuentro. | VD | Jugador-partido | Facilita la identificación del futbolista dentro de un encuentro y permite realizar comprobaciones de correspondencia con la información de las alineaciones. |

##### **NI-02. Identificación de equipos**

| ID | Variable | Descripción | Clase | Granularidad | Justificación |
| --- | --- | --- | --- | --- | --- |
| **VAR-008** | **Identificador** del **equipo** | Código único asociado al equipo. | VD | Equipo | Permite identificar inequívocamente a los equipos y establecer relaciones con los jugadores, encuentros y eventos deportivos, evitando depender exclusivamente de denominaciones textuales. |
| **VAR-009** | **Nombre** del **equipo** | Denominación del equipo. | VD | Equipo | Facilita la identificación, consulta y representación de los equipos en los perfiles individuales y resultados comparativos. |
| **VAR-010** | **Identificador** del **equipo del jugador** | Código del equipo al que representa el futbolista durante el encuentro. | VD | Jugador-partido | Permite atribuir correctamente el rendimiento individual al equipo representado por el futbolista en cada encuentro, considerando posibles cambios de equipo durante el periodo analizado. |
| **VAR-011** | **Identificador** del **equipo adversario** | Código del equipo contrario al que se enfrenta el equipo analizado. | VC | Equipo-partido | Permite contextualizar las actuaciones individuales según el equipo contrario y analizar posibles diferencias de rendimiento frente a distintos adversarios. |

La vinculación entre jugadores y equipos deberá considerar su dimensión temporal, puesto que un futbolista puede representar a diferentes equipos durante una misma temporada.

#### **Variables de contextualización deportiva (C02)**

Esta categoría comprende las variables necesarias para interpretar el rendimiento individual considerando las circunstancias competitivas, deportivas y temporales en las que se produce.

##### **NI-03. Contexto competitivo**

| **ID** | **Variable** | Descripción | Clase | Granularidad | Justificación |
| --- | --- | --- | --- | --- | --- |
| **VAR-012** | **Identificador de competición** | Código único asociado a la competición. | VD | Competición | Permite relacionar los registros con la competición correspondiente y delimitar de manera inequívoca el universo competitivo objeto de análisis. |
| **VAR-013** | **Nombre de competición** | Denominación de la competición deportiva. | VD | Competición | Facilita la identificación y presentación del contexto competitivo al usuario, favoreciendo la comprensión de los resultados. |
| **VAR-014** | **País de la competición** | País al que pertenece la competición. | VD | Competición | Permite identificar el ámbito geográfico de los datos y comprobar su correspondencia con la delimitación establecida para el proyecto. |
| **VAR-015** | **Categoría competitiva** | Categoría deportiva a la que pertenece la competición. | VD | Competición | Permite contextualizar las características de la competición y evitar la integración o comparación indiscriminada de registros correspondientes a categorías deportivas no equivalentes. |
| **VAR-016** | **Identificador de temporada** | Código asociado a la temporada deportiva. | VD | Temporada | Permite relacionar los registros con el periodo competitivo correspondiente, facilitando su selección e integración. |
| **VAR-017** | **Nombre de temporada** | Denominación del periodo competitivo. | VD | Temporada | Facilita la identificación y representación comprensible del periodo competitivo al que corresponden los resultados analizados. |
| **VAR-018** | **Jornada** | Número de jornada en la que se disputa el encuentro. | VD | Partido | Permite ordenar los encuentros dentro del calendario competitivo, analizar la evolución del rendimiento y comprobar la representación de las jornadas previstas. |

##### NI-04. Contexto del encuentro

| **ID** | **Variable** | Descripción | Clase | Granularidad | Justificación |
| --- | --- | --- | --- | --- | --- |
| **VAR-019** | **Identificador del partido** | Código único asociado al encuentro. | VD | Partido | Permite identificar inequívocamente cada encuentro y relacionar sus datos generales con las alineaciones, jugadores y eventos deportivos correspondientes. |
| **VAR-020** | **Fecha del partido** | Fecha de celebración del encuentro. | VD | Partido | Permite ordenar cronológicamente las actuaciones de los futbolistas, delimitar periodos de análisis y estudiar la evolución temporal del rendimiento. |
| **VAR-021** | **Identificador del equipo local** | Código del equipo que participa como local. | VD | Partido | Permite identificar al equipo que participa como local y contextualizar las actuaciones individuales en función de dicha condición. |
| **VAR-022** | **Identificador del equipo visitante** | Código del equipo que participa como visitante. | VD | Partido | Permite identificar al equipo que participa como visitante y contextualizar las actuaciones individuales en función de dicha condición. |
| **VAR-023** | **Goles del equipo local** | Número de goles anotados por el equipo local. | VD | Partido | Permite conocer la producción goleadora del equipo local, determinar el resultado del encuentro y contextualizar el rendimiento individual dentro del resultado colectivo. |
| **VAR-024** | **Goles del equipo visitante** | Número de goles anotados por el equipo visitante. | VD | Partido | Permite conocer la producción goleadora del equipo visitante, determinar el resultado del encuentro y contextualizar el rendimiento individual dentro del resultado colectivo. |
| **VAR-025** | **Condición local o visitante** | Condición en la que participa el equipo analizado. | VC | Equipo-partido | Permite conocer la producción goleadora del equipo visitante, determinar el resultado del encuentro y contextualizar el rendimiento individual dentro del resultado colectivo. |
| **VAR-026** | **Resultado del encuentro** | Victoria, empate o derrota desde la perspectiva del equipo analizado. | VC | Equipo-partido | Permite contextualizar el rendimiento individual según el resultado colectivo obtenido, sin atribuir la victoria, el empate o la derrota exclusivamente a la actuación de un futbolista. |

##### NI-05. Posición y función deportiva

| **ID** | **Variable** | Descripción | Clase | Granularidad | Justificación |
| --- | --- | --- | --- | --- | --- |
| **VAR-027** | **Identificador de posición** | Código asociado a una posición deportiva. | VD | Posición | Permite identificar y relacionar las posiciones deportivas mediante códigos homogéneos, facilitando la organización y comparación de los registros. |
| **VAR-028** | **Nombre de posición** | Denominación de la posición deportiva. | VD | Posición | Facilita la interpretación y presentación de las posiciones deportivas ocupadas por los futbolistas. |
| **VAR-029** | **Posición inicial** | Posición ocupada por el jugador al comenzar su participación. | VD | Jugador-partido | Permite conocer la posición registrada al comienzo de la participación del futbolista y contextualizar inicialmente sus responsabilidades deportivas. |
| **VAR-030** | **Posición durante el evento** | Posición registrada para el jugador al realizar una acción. | VD | Evento | Permite contextualizar las acciones individuales según la posición registrada en el momento de su ejecución y analizar posibles diferencias de comportamiento posicional. |
| **VAR-031** | **Inicio del intervalo posicional** | Momento en que comienza a ocupar una determinada posición. | VD | Jugador-intervalo | Permite identificar el momento en el que el futbolista comienza a ocupar una determinada posición, facilitando el cálculo de su tiempo de participación en ella. |
| **VAR-032** | **Fin del intervalo posicional** | Momento en que deja de ocupar una determinada posición. | VD | Jugador-intervalo | Permite determinar el momento en el que el futbolista deja de ocupar una posición y calcular la duración del intervalo posicional correspondiente. |
| **VAR-033** | **Tiempo por posición** | Tiempo acumulado en cada posición deportiva. | VC | Jugador-posición-periodo | Permite cuantificar la participación del futbolista en diferentes posiciones, contextualizar sus acciones y normalizar potencialmente el rendimiento según el tiempo de participación posicional. |
| **VAR-034** | **Posición predominante** | Posición principal del jugador según un criterio documentado. | VC | Jugador-periodo | Permite establecer una clasificación posicional de referencia para cada futbolista mediante un criterio homogéneo y documentado, facilitando la formación de grupos comparables. |
| **VAR-035** | **Grupo posicional** | Agrupación de posiciones en familias deportivas. | VC | Posición | Permite agrupar posiciones deportivas con características funcionales semejantes y facilitar la comparación entre perfiles con responsabilidades potencialmente similares. |

La clasificación posicional definitiva se establecerá posteriormente, atendiendo a la información disponible y a las necesidades analíticas del proyecto.

##### NI-06. Participación deportiva

| **ID** | **Variable** | Descripción | Clase | Granularidad | Justificación |
| --- | --- | --- | --- | --- | --- |
| **VAR-036** | **Condición de titular** | Indica si el jugador forma parte de la alineación inicial. | VC | Jugador-partido | Permite diferenciar las actuaciones como titular y suplente, contextualizando las condiciones de participación y caracterizando el grado de intervención del futbolista. |
| **VAR-037** | **Momento de entrada** | Momento en el que comienza la participación del futbolista. | VD | Jugador-partido | Permite determinar el inicio de la participación efectiva del futbolista y constituye una referencia para el cálculo del tiempo disputado. |
| **VAR-038** | **Momento de salida** | Momento en el que finaliza la participación del futbolista. | VD | Jugador-partido | Permite determinar el final de la participación efectiva del futbolista y constituye una referencia para el cálculo del tiempo disputado. |
| **VAR-039** | **Motivo de finalización** | Circunstancia que determina el final de la participación. | VD | Jugador-partido | Permite interpretar las circunstancias que determinan el final de la participación, como sustituciones, expulsiones o finalización del encuentro, y comprobar la coherencia de los registros temporales. |
| **VAR-040** | **Duración del encuentro** | Duración registrada del partido, considerando sus periodos y el criterio temporal adoptado. | VC | Partido | Proporciona una referencia temporal para calcular y validar los tiempos de participación, atendiendo a las convenciones temporales adoptadas. |
| **VAR-041** | **Minutos disputados** | Tiempo de participación del futbolista durante el encuentro. | VC | Jugador-partido | Permite contextualizar el volumen de acciones realizadas durante un encuentro y normalizar los indicadores de rendimiento según el tiempo de participación. |
| **VAR-042** | **Partidos disputados** | Número de encuentros en los que participa efectivamente el jugador. | VC | Jugador-periodo | Permite conocer la frecuencia de participación del futbolista y establecer criterios mínimos de suficiencia de las observaciones para realizar comparaciones. |
| **VAR-043** | **Partidos como titular** | Número de encuentros iniciados como titular. | VC | Jugador-periodo | Permite caracterizar el grado de participación del futbolista como integrante de la alineación inicial y contextualizar su utilización deportiva durante el periodo analizado. |
| **VAR-044** | **Minutos acumulados** | Tiempo total de participación durante el periodo analizado. | VC | Jugador-periodo | Permite establecer criterios mínimos de participación y normalizar los indicadores agregados durante el periodo competitivo analizado, favoreciendo comparaciones entre futbolistas con diferentes tiempos de participación. |

Las variables de participación permitirán contextualizar el volumen de acciones realizadas y establecer posteriormente criterios de normalización y comparación del rendimiento individual.

#### **Variables sobre el rendimiento deportivo (C03)**

Esta categoría comprende las variables relacionadas con las **acciones realizadas por los futbolistas y los resultados** de dichas acciones.

##### **Variables comunes a los eventos deportivos**

Se identifican inicialmente las variables comunes que podrán utilizarse de manera transversal para satisfacer las necesidades de información NI-07 a NI-13.

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-045** | **Identificador del evento** | Código único asociado a la acción deportiva registrada. | VD | Permite identificar inequívocamente las acciones registradas, establecer relaciones entre eventos y detectar posibles duplicidades durante los procesos de validación. |
| **VAR-046** | **Tipo de evento** | Clasificación de la acción deportiva realizada. | VD | Permite distinguir las acciones deportivas según su naturaleza y constituye una referencia fundamental para su selección, clasificación y cuantificación. |
| **VAR-047** | **Subtipo de evento** | Clasificación específica dentro de un tipo de acción. | VD | Permite diferenciar modalidades específicas dentro de un mismo tipo de acción y enriquecer la caracterización del rendimiento individual. |
| **VAR-048** | **Resultado del evento** | Resultado de la acción, cuando proceda según su naturaleza. | VD | Permite conocer el desenlace de las acciones deportivas y construir indicadores de eficacia cuando la naturaleza del evento y las convenciones de la fuente lo permitan. |
| **VAR-049** | **Identificador del jugador ejecutor** | Código del futbolista al que se atribuye la acción, cuando corresponda. | VD | Permite atribuir correctamente las acciones deportivas al futbolista correspondiente y construir indicadores individuales de rendimiento. |
| **VAR-050** | **Identificador del equipo ejecutor** | Código del equipo al que se atribuye la acción. | VD | Permite atribuir las acciones al equipo correspondiente y contextualizar el rendimiento individual dentro de la actividad colectiva. |
| **VAR-051** | **Parte del cuerpo** | Parte del cuerpo utilizada para ejecutar la acción, cuando corresponda. | VD | Permite caracterizar las modalidades de ejecución de las acciones y analizar posibles diferencias técnicas entre futbolistas. |
| **VAR-052** | **Técnica de ejecución** | Técnica empleada durante la ejecución de la acción. | VD | Permite distinguir las características técnicas de las acciones realizadas y enriquecer la descripción de los perfiles deportivos. |

La granularidad de estas variables corresponde al evento deportivo.

Las variables comunes y las específicas de cada tipo de evento podrán compartir campos de origen o requerir procesos de transformación para obtener una representación homogénea.

##### NI-07. Rendimiento ofensivo

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-053** | **Tipo de disparo** | Clasificación del lanzamiento según sus características. | VD | Permite diferenciar los lanzamientos según sus características y analizar la producción y eficacia ofensiva en distintos contextos de finalización. |
| **VAR-054** | **Resultado del disparo** | Resultado registrado de la acción de lanzamiento. | VD | Permite conocer el desenlace de los lanzamientos y constituye la base para la construcción de indicadores relacionados con la finalización de ocasiones. |
| **VAR-055** | **Gol anotado** | Identificación de una acción de disparo que termina en gol. | VC | Permite cuantificar la producción goleadora derivada de los disparos y construir indicadores de anotación absolutos y normalizados. |
| **VAR-056** | **Goles esperados (xG)** | Probabilidad estimada de que un disparo termine en gol, según el modelo del proveedor. | VD | Permite contextualizar la calidad estimada de las ocasiones de lanzamiento y comparar la producción goleadora observada con la esperada según el modelo del proveedor. |
| **VAR-057** | **Disparo a portería** | Identificación de los disparos considerados a portería según un criterio documentado. | VC | Permite cuantificar los lanzamientos considerados a portería y construir indicadores de precisión mediante criterios homogéneos y documentados. |
| **VAR-058** | **Pase asociado a un disparo** | Identificación de pases que generan una ocasión de lanzamiento. | VD | Permite identificar la contribución del futbolista a la generación de ocasiones de lanzamiento, independientemente de que estas finalicen o no en gol. |
| **VAR-059** | **Asistencia de gol** | Identificación de una acción de pase que constituye una asistencia según la definición adoptada. | VD | Permite cuantificar la contribución directa del futbolista a la generación de goles mediante acciones de pase, atendiendo a la definición de asistencia adoptada. |
| **VAR-060** | **Identificador del evento asistido** | Código del disparo relacionado con una acción de asistencia, cuando exista. | VD | Permite relacionar el pase con el lanzamiento generado y analizar conjuntamente la creación y finalización de ocasiones. |

##### NI-08. Distribución y progresión del balón

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-061** | **Identificador del receptor** | Código del jugador destinatario del pase. | VD | Permite relacionar al ejecutor y destinatario de las acciones de pase y analizar las interacciones deportivas registradas entre futbolistas. |
| **VAR-062** | **Tipo de pase** | Clasificación de la acción de pase. | VD | Permite distinguir las modalidades de distribución del balón y caracterizar los patrones de participación del futbolista en la construcción del juego. |
| **VAR-063** | **Resultado del pase** | Resultado registrado de la acción de pase. | VD | Permite conocer el desenlace de las acciones de distribución y constituye una referencia para evaluar su eficacia. |
| **VAR-064** | **Pase completado** | Identificación de los pases completados según las convenciones de la fuente. | VC | Permite cuantificar los pases completados y construir indicadores de eficacia en la distribución del balón mediante criterios homogéneos. |
| **VAR-065** | **Longitud del pase** | Distancia del pase según el sistema de coordenadas y unidades de la fuente. | VD | Permite caracterizar las acciones de distribución según su distancia y diferenciar perfiles deportivos atendiendo a los patrones de pase registrados. |
| **VAR-066** | **Ángulo del pase** | Orientación angular de la trayectoria del pase. | VD | Permite analizar la orientación de las acciones de distribución y representar las tendencias direccionales del juego del futbolista. |
| **VAR-067** | **Altura del pase** | Clasificación de la altura de la trayectoria del balón. | VD | Permite caracterizar las modalidades de distribución del balón según la altura de su trayectoria. |
| **VAR-068** | **Centro** | Identificación de una acción de pase realizada como centro. | VD | Permite identificar y cuantificar la participación del futbolista en acciones de distribución mediante centros, contribuyendo a la caracterización de su perfil deportivo. |
| **VAR-069** | **Resultado del regate** | Resultado registrado de la acción de regate. | VD | Permite evaluar el desenlace de los intentos registrados de superar individualmente a un adversario y construir indicadores de eficacia en dichas acciones. |
| **VAR-070** | **Distancia de conducción** | Distancia entre las coordenadas iniciales y finales de una conducción. | VC | Permite cuantificar la distancia entre las posiciones inicial y final de una conducción, contribuyendo a caracterizar el desplazamiento del balón mediante acciones individuales. |
| **VAR-071** | **Progresión longitudinal** | Variación de la posición longitudinal del balón en dirección a la portería adversaria. | VC | Permite cuantificar el avance o retroceso longitudinal del balón respecto a la dirección del ataque y analizar la contribución del futbolista a la progresión del juego. |
| **VAR-072** | **Acción progresiva** | Identificación de una acción que cumple un criterio de progresión previamente definido. | VC | Permite identificar y contabilizar las acciones que favorecen la progresión del balón según un criterio previamente definido, facilitando la comparación entre futbolistas. |
| **VAR-073** | **Pérdida de balón atribuible** | Identificación de acciones que implican una pérdida atribuible al jugador según criterios documentados. | VC | Permite identificar las acciones que implican pérdidas de balón atribuibles al futbolista según reglas documentadas y analizar su contribución a la conservación de la posesión. |

##### NI-09. Rendimiento defensivo

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-074** | **Tipo de duelo** | Clasificación del enfrentamiento individual registrado. | VD | Permite distinguir las modalidades de enfrentamiento individual y caracterizar las acciones de disputa del balón registradas. |
| **VAR-075** | **Resultado del duelo** | Resultado de la disputa individual. | VD | Permite conocer el desenlace de los enfrentamientos individuales y constituye una referencia para evaluar su eficacia. |
| **VAR-076** | **Resultado de la interceptación** | Resultado registrado de la acción de interceptación. | VD | Permite conocer el desenlace de los enfrentamientos individuales y constituye una referencia para evaluar su eficacia. |
| **VAR-077** | **Resultado de la recuperación** | Resultado o condición registrada de la recuperación del balón. | VD | Permite evaluar el resultado o las condiciones registradas de las acciones de recuperación del balón, atendiendo a las convenciones de la fuente. |
| **VAR-078** | **Tipo de bloqueo** | Clasificación o características del bloqueo realizado, cuando estén disponibles. | VD | Permite diferenciar las características de las acciones de bloqueo y enriquecer la caracterización de la actividad defensiva del futbolista. |
| **VAR-079** | **Despeje aéreo** | Identificación de un despeje asociado a una acción aérea. | VD | Permite identificar y cuantificar la participación del futbolista en acciones defensivas de despeje asociadas al juego aéreo. |
| **VAR-080** | **Acción de presión** | Identificación de un evento de presión defensiva. | VC | Permite cuantificar las acciones de presión registradas y caracterizar la participación del futbolista en actividades defensivas de presión sobre el adversario. |
| **VAR-081** | **Falta cometida** | Identificación de una infracción atribuida al jugador. | VC | Permite cuantificar las infracciones atribuibles al futbolista y contextualizar su comportamiento deportivo y disciplinario. |
| **VAR-082** | **Sanción disciplinaria** | Tarjeta o sanción registrada durante el encuentro. | VD | Permite identificar las consecuencias disciplinarias de determinadas acciones y contextualizar posibles interrupciones o limitaciones de la participación deportiva. |
| **VAR-083** | **Duelo ganado** | Identificación de un duelo favorable según los resultados registrados. | VC | Permite cuantificar los enfrentamientos individuales con resultado favorable y construir indicadores de eficacia mediante criterios homogéneos. |

La identificación de las acciones de interceptación, recuperación, bloqueo y despeje podrá realizarse mediante la utilización de las variables comunes a los eventos deportivos.

##### NI-10. Rendimiento específico de porteros

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-084** | **Tipo de acción del portero** | Clasificación de la intervención realizada por el guardameta. | VD | Permite identificar y diferenciar las intervenciones específicas del guardameta y caracterizar su actividad deportiva. |
| **VAR-085** | **Resultado de la intervención** | Resultado registrado de la acción del portero. | VD | Permite conocer el desenlace de las acciones realizadas por el portero y constituye una referencia para evaluar su eficacia. |
| **VAR-086** | **Técnica del portero** | Técnica empleada durante la intervención. | VD | Permite caracterizar las modalidades técnicas de intervención del guardameta y analizar posibles diferencias entre perfiles deportivos. |
| **VAR-087** | **Parada realizada** | Identificación de intervenciones clasificadas como paradas según criterios documentados. | VC | Permite cuantificar las intervenciones clasificadas como paradas y construir indicadores específicos de rendimiento según criterios documentados. |
| **VAR-088** | **Disparo recibido** | Identificación de los disparos adversarios correspondientes al periodo de participación del portero. | VC | Permite contextualizar la exposición del portero a los lanzamientos adversarios y establecer, mediante la selección de los disparos aplicables, denominadores adecuados para los indicadores de eficacia. |
| **VAR-089** | **Gol recibido** | Identificación de los goles encajados durante su participación. | VC | Permite cuantificar los goles encajados durante la participación del guardameta, contextualizando su rendimiento sin atribuirle exclusivamente la responsabilidad del resultado defensivo colectivo. |
| **VAR-090** | **xG de los disparos recibidos** | Valor de goles esperados asociado a los disparos adversarios correspondientes. | VC | Permite contextualizar la calidad estimada de las ocasiones adversarias durante la participación del portero, considerando las características y limitaciones del modelo de goles esperados. |

Para el análisis de la distribución del balón realizada por los porteros podrán reutilizarse las variables identificadas en NI-08.

La incorporación efectiva de las variables específicas de porteros estará condicionada a la posterior delimitación del ámbito posicional del proyecto.

La granularidad de origen de las variables de rendimiento deportivo corresponde principalmente al evento, sin perjuicio de las relaciones y transformaciones necesarias para su obtención.

#### **Variables sobre el comportamiento deportivo (C04)**

Esta categoría comprende las variables necesarias para analizar los **patrones espaciales, temporales y situacionales asociados a las acciones realizadas por los futbolistas.**

##### **NI-11. Comportamiento espacial**

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-091** | **Coordenada inicial X** | **Posición longitudinal** de **origen** de la acción. | VD | Permite localizar longitudinalmente el origen de las acciones deportivas y analizar su distribución respecto a la dirección del juego. |
| **VAR-092** | **Coordenada inicial Y** | **Posición transversal** de **origen** de la acción. | VD | Permite localizar transversalmente el origen de las acciones deportivas e identificar patrones de intervención en diferentes zonas del terreno de juego. |
| **VAR-093** | **Coordenada final X** | **Posición longitudinal** de **destino** de la acción, cuando proceda. | VD | Permite determinar el destino longitudinal de las acciones, analizar la progresión del balón y representar espacialmente los desplazamientos registrados. |
| **VAR-094** | **Coordenada final Y** | **Posición transversa**l de **destino** de la acción, cuando proceda. | VD | Permite determinar el destino transversal de las acciones y analizar los patrones espaciales de distribución del balón. |
| **VAR-095** | **Coordenada final Z** | **Altura final de la acción**, cuando esté registrada. | VD | Permite analizar la altura final de determinadas acciones, especialmente lanzamientos, cuando dicha información se encuentre registrada y resulte aplicable. |
| **VAR-096** | **Zona de intervención** | Zona del terreno de juego en la que se produce la acción. | VC | Permite agrupar las acciones por áreas del terreno de juego y establecer comparaciones espaciales mediante criterios de zonificación homogéneos. |
| **VAR-097** | **Distancia a portería** | Distancia entre la localización de la acción y la portería de referencia. | VC | Permite contextualizar las acciones según su proximidad a la portería de referencia y caracterizar las zonas desde las que interviene el futbolista. |
| **VAR-098** | **Distancia de desplazamiento de la acción** | Distancia entre las coordenadas iniciales y finales de la acción. | VC | Permite cuantificar la distancia entre las posiciones inicial y final de una acción deportiva, contribuyendo a caracterizar su dimensión espacial sin representar necesariamente la trayectoria real recorrida. |

Las distancias calculadas deberán considerar las características, orientación y unidades del sistema de coordenadas utilizado por la fuente de datos.

##### NI-12. Comportamiento temporal

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-099** | **Periodo del partido** | Parte o periodo en el que se produce la acción. | VD | Permite contextualizar las acciones según la parte o periodo del encuentro en el que se producen y diferenciar patrones temporales de intervención. |
| **VAR-100** | **Minuto del evento** | Minuto registrado de ejecución de la acción. | VD | Permite localizar temporalmente las acciones deportivas y analizar su distribución a lo largo de los encuentros. |
| **VAR-101** | **Segundo del evento** | Segundo registrado de ejecución de la acción. | VD | Permite aumentar la precisión de la localización temporal de las acciones y enriquecer el análisis de secuencias deportivas. |
| **VAR-102** | **Marca temporal** | Referencia temporal precisa del evento. | VD | Permite reconstruir la secuencia temporal de los eventos con la precisión proporcionada por la fuente y comprobar la coherencia de las referencias temporales. |
| **VAR-103** | **Orden del evento** | Posición del evento dentro de la secuencia registrada. | VD | Permite conservar el orden registrado de las acciones y facilitar la reconstrucción y validación de secuencias deportivas. |
| **VAR-104** | **Duración del evento** | Tiempo de duración de la acción, cuando esté disponible. | VD | Permite analizar la dimensión temporal de determinadas acciones deportivas, cuando su naturaleza y las características del registro lo permitan. |
| **VAR-105** | **Intervalo temporal** | Agrupación de eventos en intervalos temporales definidos. | VC | Permite agrupar las acciones en periodos definidos y comparar la distribución temporal del rendimiento mediante criterios homogéneos. |
| **VAR-106** | **Tiempo transcurrido entre eventos** | Diferencia temporal entre dos eventos seleccionados. | VC | Permite analizar la separación temporal entre acciones seleccionadas y caracterizar determinadas secuencias de juego, atendiendo a las convenciones temporales de la fuente. |

##### NI-13. Contexto táctico y situacional

| **ID** | **Variable** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-107** | **Identificador de posesión** | Código asociado a la secuencia de posesión registrada. | VD | Permite relacionar, dentro de cada encuentro, las acciones pertenecientes a una misma secuencia de posesión y analizar su desarrollo. |
| **VAR-108** | **Equipo en posesión** | Código del equipo al que corresponde la posesión. | VD | Permite contextualizar las acciones según el equipo al que corresponde la posesión registrada y caracterizar las intervenciones en diferentes situaciones de juego. |
| **VAR-109** | **Patrón de juego** | Clasificación del contexto o patrón de juego registrado. | VD | Permite distinguir los contextos de juego en los que se producen las acciones deportivas y analizar posibles diferencias de comportamiento entre situaciones. |
| **VAR-110** | **Acción bajo presión** | Indicación de que la acción se ejecuta bajo presión adversaria. | VD | Permite contextualizar la ejecución de acciones en situaciones de presión adversaria y comparar patrones de rendimiento bajo diferentes condiciones de ejecución. |
| **VAR-111** | **Formación táctica** | **Sistema de juego registrado para el equipo en un momento determinado.** | VD | Permite contextualizar el rendimiento individual dentro del sistema de juego registrado para el equipo en un momento determinado. |
| **VAR-112** | **Marcador en el momento del evento** | Resultado parcial del encuentro cuando se produce la acción. | VC | Permite conocer el resultado parcial existente cuando se realiza una acción y analizar su asociación con el comportamiento deportivo. |
| **VAR-113** | **Estado del marcador** | Situación de ventaja, empate o desventaja del equipo analizado. | VC | Permite agrupar las acciones realizadas en situaciones de ventaja, empate o desventaja y comparar patrones de rendimiento en dichos contextos. |
| **VAR-114** | **Eventos relacionados** | Identificadores de otras acciones vinculadas al evento. | VD | Permite establecer vínculos entre acciones deportivas y reconstruir determinadas secuencias de juego mediante las relaciones registradas en la fuente. |

La granularidad de estas variables corresponde principalmente al evento deportivo, aunque determinadas variables pueden requerir información procedente de otros niveles de observación, como el equipo, el partido o la secuencia de posesión.

El análisis del comportamiento deportivo estará condicionado por la naturaleza de los datos disponibles. Los datos de eventos permiten analizar las acciones registradas y su contexto, pero no proporcionan necesariamente información continua sobre los desplazamientos y posicionamientos de los futbolistas ni sobre la totalidad de sus funciones tácticas.

#### **Elementos de información sobre calidad, procedencia y gobernanza de los datos (C05)**

Esta categoría tiene carácter transversal y comprende los elementos de información necesarios para evaluar la adecuación, fiabilidad, trazabilidad y condiciones de utilización de los datos.

A diferencia de las categorías anteriores, estos elementos no constituyen variables de rendimiento deportivo, sino **indicadores de control de calidad y metadatos relacionados con la gestión y utilización responsable de la información.**

##### **NI-14. Calidad y cobertura de los datos**

| **ID** | **Elemento de información** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-115** | **Número de registros** | Cantidad de observaciones disponibles en un conjunto de datos. | VC | Permite dimensionar los conjuntos de datos, comprobar su volumen efectivo y evaluar las variaciones producidas durante los procesos de limpieza y transformación. |
| **VAR-116** | **Número de valores ausentes** | Cantidad de valores no informados por variable. | VC | Permite identificar problemas de completitud y determinar qué variables requieren una revisión específica, diferenciando los valores ausentes de los campos no aplicables. |
| **VAR-117** | **Porcentaje de valores ausentes** | Proporción de valores ausentes respecto a las observaciones aplicables. | VC | Permite comparar el grado de completitud entre variables, considerando como referencia las observaciones a las que resulta aplicable cada una de ellas. |
| **VAR-118** | **Número de registros duplicados** | Cantidad de duplicidades según los criterios definidos. | VC | Permite identificar posibles duplicidades que podrían provocar una contabilización incorrecta de las observaciones y distorsionar los resultados del análisis. |
| **VAR-119** | **Número de valores inválidos** | Cantidad de valores que incumplen las reglas de validación. | VC | Permite identificar registros que incumplen las reglas de validación establecidas y evaluar problemas de consistencia o integridad. |
| **VAR-120** | **Cobertura de partidos** | Proporción de encuentros disponibles respecto al universo de referencia. | VC | Permite comprobar la representación efectiva de los encuentros disponibles respecto al universo competitivo seleccionado. |
| **VAR-121** | **Cobertura de equipos** | Proporción de equipos representados respecto al total de participantes. | VC | Permite comprobar la representación de los equipos participantes en la competición y detectar posibles ausencias. |
| **VAR-122** | **Cobertura de jornadas** | Proporción de jornadas representadas respecto al total previsto. | VC | Permite identificar jornadas ausentes y comprobar la continuidad de la información correspondiente al calendario competitivo. |
| **VAR-123** | **Cobertura temporal** | Periodo comprendido entre las fechas de los datos disponibles. | VC | Permite verificar que los datos corresponden al periodo competitivo seleccionado e identificar posibles limitaciones temporales. |
| **VAR-124** | **Cobertura de jugadores** | Grado de representación de los futbolistas respecto a una población de referencia verificable. | VC | Permite evaluar la representación de los futbolistas respecto a una población de referencia verificable e identificar posibles limitaciones en el universo de análisis. |
| **VAR-125** | **Granularidad de los datos** | Nivel de detalle de las observaciones disponibles. | MD | Permite determinar el nivel de detalle disponible y evaluar qué análisis pueden realizarse de manera adecuada a partir de las observaciones registradas. |
| **VAR-126** | **Limitaciones de calidad** | Problemas y restricciones identificados durante la evaluación. | MD | Permite documentar los problemas detectados durante la evaluación de los datos y contextualizar la fiabilidad y alcance de las conclusiones obtenidas. |

Estos elementos se utilizarán principalmente durante la evaluación de las fuentes, la adquisición, el análisis exploratorio y la validación de los datos.

##### NI-15. Procedencia y condiciones de uso

| **ID** | **Elemento de información** | Descripción | Clase | Justificación |
| --- | --- | --- | --- | --- |
| **VAR-127** | **Proveedor de datos** | Organización responsable de proporcionar la información. | MD | Permite identificar a la organización responsable de proporcionar la información y reconocer su procedencia. |
| **VAR-128** | **Identificador de fuente** | Código asignado a la fuente dentro del proyecto. | MD | Permite identificar y relacionar los conjuntos de datos con sus respectivas fuentes, garantizando su trazabilidad dentro del proyecto. |
| **VAR-129** | **URL de origen** | Dirección de acceso a la fuente. | MD | Permite localizar la fuente de información, consultar su contenido y facilitar la repetición del procedimiento de adquisición. |
| **VAR-130** | **Método de adquisición** | Procedimiento utilizado para obtener los datos. | MD | Permite documentar los procedimientos empleados para obtener los datos y favorecer su reproducción por otros miembros del equipo o evaluadores. |
| **VAR-131** | **Formato de origen** | Formato en el que se proporciona la información. | MD | Permite identificar las características técnicas de los archivos y seleccionar los procedimientos adecuados para su lectura, extracción y transformación. |
| **VAR-132** | **Fecha de extracción** | Fecha en la que se obtienen los datos. | MD | Permite identificar el momento en el que se obtuvieron los datos y contextualizar posibles modificaciones posteriores de la fuente. |
| **VAR-133** | **Versión de los datos** | Referencia que permite identificar la versión utilizada. | MD | Permite identificar el estado concreto del conjunto de datos utilizado y favorecer la reproducibilidad de los procedimientos y resultados. |
| **VAR-134** | **Fecha de actualización** | Fecha de la última modificación conocida de los datos. | MD | Permite conocer la última modificación disponible de la información e interpretar posibles diferencias entre versiones de los datos. |
| **VAR-135** | **Frecuencia de actualización** | Periodicidad de actualización declarada u observada. | MD | Permite conocer la periodicidad de mantenimiento de la fuente y evaluar las limitaciones relacionadas con la actualización de la información. |
| **VAR-136** | **Licencia o condiciones de uso** | Condiciones jurídicas aplicables a la utilización de los datos. | MD | Permite determinar si la utilización prevista de los datos resulta compatible con las condiciones jurídicas establecidas por el proveedor. |
| **VAR-137** | **Restricciones de utilización** | Limitaciones relativas al acceso, transformación, publicación o redistribución. | MD | Permite identificar las limitaciones aplicables al acceso, tratamiento, transformación, publicación y redistribución de la información. |
| **VAR-138** | **Requisitos de atribución** | Obligaciones de reconocimiento del proveedor. | MD | Permite identificar y cumplir las obligaciones de reconocimiento, referencia y atribución establecidas por el proveedor de los datos. |
| **VAR-139** | **Documentación técnica** | Referencia a la documentación de la estructura y significado de los datos. | MD | Permite interpretar correctamente el significado de los campos, valores, estructuras y convenciones utilizados en la fuente de datos. |
| **VAR-140** | **Metodología de obtención** | Procedimiento empleado por el proveedor para registrar la información. | MD | Permite comprender los procedimientos utilizados por el proveedor para registrar la información y evaluar posibles limitaciones o sesgos derivados de su obtención. |
| **VAR-141** | **Presencia de datos personales** | Identificación de información relativa a personas físicas. | MD | Permite identificar la existencia de información relativa a personas físicas y evaluar los requisitos aplicables en materia de protección de datos. |
| **VAR-142** | **Medidas de protección de datos** | Medidas previstas para garantizar una utilización responsable de la información. | MD | Permite documentar las medidas adoptadas para garantizar una utilización responsable de la información, incluyendo la minimización de datos y la limitación del acceso cuando proceda. |

Estos elementos se documentarán principalmente en el apartado C, correspondiente a la identificación y documentación de las fuentes, así como durante las posteriores fases de adquisición y tratamiento de los datos.

Su identificación no implica que deban incorporarse como columnas de los conjuntos de datos deportivos.

### **Relación entre las variables y sus aplicaciones analíticas potenciales**

La utilidad de las variables identificadas no se limita a su utilización individual. Determinadas necesidades de información requieren la combinación de variables procedentes de diferentes categorías y niveles de observación.

Con el propósito de establecer una relación entre las variables justificadas y su posible utilización dentro del proyecto, se identifican las siguientes aplicaciones analíticas potenciales.

| Aplicación potencial | Principales variables relacionadas | Utilidad para el analista de scouting |
| --- | --- | --- |
| **Identificación y consulta de perfiles individuales** | VAR-001 a VAR-010, VAR-034 | Consultar las **características identificativas, deportivas y posicionales de los futbolistas.** |
| **Contextualización competitiva** | VAR-012 a VAR-026 | Interpretar el **rendimiento** considerando la competición, temporada y características de los encuentros. |
| **Comparación posicional** | VAR-027 a VAR-035 | Establecer grupos de comparación atendiendo a las posiciones y características deportivas de los futbolistas. |
| **Análisis de la participación deportiva** | VAR-036 a VAR-044 | Conocer el grado de participación de los futbolistas **durante el periodo analizado.** |
| **Normalización del rendimiento** | VAR-033, VAR-041, VAR-044 y variables de rendimiento aplicables | Comparar indicadores considerando las diferencias en el tiempo de participación. |
| **Análisis de la producción y finalización ofensiva** | VAR-045, VAR-046, VAR-049, VAR-053 a VAR-057 | Evaluar la producción ofensiva registrada y caracterizar las acciones de finalización. |
| **Análisis de la creación de ocasiones** | VAR-045, VAR-049, VAR-056, VAR-058 a VAR-060 | Evaluar la contribución del futbolista a la generación de ocasiones de lanzamiento. |
| **Análisis de la distribución del balón** | VAR-046, VAR-049, VAR-061 a VAR-068 | Caracterizar los **patrones de distribución** y **evaluar la eficacia de las acciones de pase.** |
| **Análisis de la progresión del balón** | VAR-046, VAR-049, VAR-070 a VAR-072, VAR-091 a VAR-094 | Evaluar la contribución del futbolista al avance del balón mediante acciones individuales. |
| **Análisis de la conservación del balón** | VAR-046, VAR-049, VAR-063, VAR-064, VAR-069, VAR-073 | Caracterizar la eficacia en acciones relacionadas con la distribución, regate y conservación del balón. |
| **Análisis del rendimiento defensivo** | VAR-046, VAR-049, VAR-074 a VAR-083 | Caracterizar la actividad defensiva registrada y evaluar el resultado de determinadas acciones. |
| **Análisis específico de porteros** | VAR-037, VAR-038, VAR-046, VAR-049, VAR-056, VAR-084 a VAR-090 | Evaluar las intervenciones específicas del guardameta y contextualizar su exposición a las ocasiones adversarias. |
| **Análisis espacial** | VAR-045, VAR-046, VAR-049, VAR-091 a VAR-098 | Identificar las **zonas de intervención** y los **patrones espaciales** de las acciones registradas. |
| **Análisis temporal** | VAR-018 a VAR-020, VAR-045, VAR-049, VAR-099 a VAR-106 | Estudiar la distribución temporal y **evolución de las acciones deportivas.** |
| **Análisis táctico y situacional** | VAR-019, VAR-045, VAR-049, VAR-107 a VAR-114 | **Contextualizar las acciones individuales según las circunstancias de juego registradas.** |
| **Evaluación de la calidad y cobertura** | VAR-115 a VAR-126 | Conocer la **fiabilidad, representatividad y limitaciones de la información utilizada.** |
| **Trazabilidad y utilización responsable** | VAR-127 a VAR-142 | Conocer la **procedencia de los datos**, favorecer la **reproducibilidad** y garantizar una **utilización compatible con las condiciones aplicables.** |

Las relaciones establecidas tienen carácter ilustrativo y no exhaustivo. La realización efectiva de estas aplicaciones requerirá considerar las variables de identificación, contextualización y participación que resulten necesarias en cada caso.

Su identificación no constituye una selección definitiva de los indicadores, funcionalidades o técnicas analíticas que se incorporarán al producto mínimo viable.

## Identificación y documentación de las fuentes de datos

### Finalidad

La identificación y documentación de las fuentes de datos tiene como finalidad determinar la **disponibilidad, accesibilidad, adecuación técnica y condiciones de utilización de la información necesaria** para el desarrollo de GameVision AI.

Este proceso **permitirá contrastar las necesidades de información y las variables identificadas con los datos efectivamente disponibles, identificar posibles limitaciones y fundamentar las decisiones relativas a la adquisición, tratamiento y utilización de la información.**

### Registro de fuentes de datos

**Fuente**: StatsBomb Open Data

**Proveedor**: Hudl StatsBomb

**Conjunto de datos seleccionado:** LaLiga 2015/2016

**Estado del acceso:** Acceso público confirmado

**Estado de selección:** Fuente principal seleccionada, pendiente de validación técnica completa

## **Fuente de datos StatsBomb Open Data**

### **Origen y acceso**

#### **A. Identificación del proveedor y procedencia de los datos**

La fuente de datos seleccionada para el desarrollo de GameVision AI es **StatsBomb Open Data**, una iniciativa de publicación de datos futbolísticos desarrollada por StatsBomb, actualmente integrada en Hudl, empresa especializada en tecnología, datos y analítica deportiva.

Hudl StatsBomb es el proveedor de la información deportiva y el responsable de su publicación. GitHub actúa como plataforma de alojamiento y distribución de los archivos.

La fuente tiene carácter externo y secundario, puesto que el equipo de GameVision AI utilizará información previamente recopilada y publicada por una organización ajena al proyecto.

#### **B. Localización y acceso a la fuente**

| Atributo | Información |
| --- | --- |
| Denominación | StatsBomb Open Data |
| Proveedor | Hudl StatsBomb |
| Plataforma de alojamiento | GitHub |
| Repositorio oficial | [Hudl Open Data](https://github.com/hudl/open-data?utm_source=chatgpt.com) |
| Referencia original | [StatsBomb Open Data](https://github.com/statsbomb/open-data?utm_source=chatgpt.com) |
| Documentación técnica | [Directorio de documentación](https://github.com/hudl/open-data/tree/master/doc?utm_source=chatgpt.com) |
| Rama de referencia | `master` |
| Directorio de datos | `data/` |
| Protocolo de acceso | HTTPS |
| Accesibilidad técnica | Pública |
| Fecha de consulta documental | 11/12/2026 |

#### **C. Método de obtención**

El método de obtención previsto consiste en la **descarga selectiva de los archivos JSON publicados en el repositorio StatsBomb Open Data mediante peticiones HTTPS**.

Aunque los archivos publicados proceden de exportaciones de StatsBomb Data API, GameVision AI no accederá directamente a la API comercial del proveedor, sino a los **archivos disponibles en su repositorio público.**

Se contemplan dos procedimientos de adquisición:

| Procedimiento | Finalidad |
| --- | --- |
| **Descarga manual** | Obtención de una **muestra real inicial para comprobar la accesibilidad y estructura de los datos.** |
| **Descarga automatizada mediante Python** | Adquisición reproducible de los archivos correspondientes a la **competición y temporada seleccionadas.** |

La descarga automatizada permitirá seleccionar exclusivamente los archivos correspondientes a LaLiga 2015/2016, conservar los datos originales y registrar las posibles incidencias durante el proceso de adquisición.

#### **D. Formato de origen**

Los datos se distribuyen mediante **archivos en formato JSON (*JavaScript Object Notation*),** organizados en diferentes directorios según la naturaleza de la información.

| Característica | Descripción |
| --- | --- |
| Formato | JSON |
| Extensión | `.json` |
| Naturaleza | Textual |
| Estructura | Semiestructurada |
| Organización interna | Objetos, pares clave-valor, listas y estructuras anidadas. |
| Organización externa | Archivos y directorios diferenciados según el componente de información. |
| Codificación | UTF-8, pendiente de comprobación durante la adquisición. |

#### **E. Procedimiento de acceso y adquisición**

##### **E.1. Acceso al repositorio oficial**

Acceder al [repositorio StatsBomb Open Data](https://github.com/hudl/open-data?utm_source=chatgpt.com) y localizar los siguientes elementos:

- `README.md`: descripción general de la fuente.
- `LICENSE.pdf`: condiciones de utilización.
- `data/`: directorio de datos.
- `doc/`: documentación técnica.

##### **E.2. Identificación de la competición y temporada**

Consultar el archivo [competitions.json](https://github.com/hudl/open-data/blob/master/data/competitions.json?utm_source=chatgpt.com) y localizar el registro correspondiente al ámbito competitivo seleccionado.

| Parámetro | Valor |
| --- | --- |
| País | España |
| Competición | LaLiga |
| Temporada | 2015/2016 |
| `competition_id` | 11 |
| `season_id` | 27 |

##### **E.3. Obtención del listado de partidos**

Acceder al archivo [data/matches/11/27.json](https://github.com/hudl/open-data/blob/master/data/matches/11/27.json?utm_source=chatgpt.com).

Extraer los identificadores de los encuentros mediante el campo `match_id`, que permitirá localizar los correspondientes archivos de alineaciones y eventos deportivos.

##### **E.4. Obtención de los archivos de alineaciones**

Localizar los archivos correspondientes a los partidos seleccionados en el [directorio de alineaciones](https://github.com/hudl/open-data/tree/master/data/lineups?utm_source=chatgpt.com).

La estructura de las rutas de acceso es la siguiente:

`data/lineups/{match_id}.json`

##### **E.5. Obtención de los archivos de eventos deportivos**

Localizar los archivos correspondientes a los partidos seleccionados en el [directorio de eventos](https://github.com/hudl/open-data/tree/master/data/events?utm_source=chatgpt.com).

La estructura de las rutas de acceso es la siguiente:

`data/events/{match_id}.json`

##### **E.6. Descarga y almacenamiento de los archivos**

Para la descarga manual se utilizará la opción de visualización del contenido original (*Raw*) o de descarga disponible en GitHub.

Para la descarga automatizada mediante Python se utilizarán las direcciones correspondientes al contenido original de los archivos, siguiendo la siguiente estructura:

`https://raw.githubusercontent.com/hudl/open-data/{referencia}/data/{ruta_archivo}`

La referencia corresponderá preferentemente al hash del commit seleccionado, con el objetivo de garantizar la reproducibilidad del procedimiento.

Los archivos obtenidos se conservarán en su formato original, sin modificaciones, en la capa Bronze del proyecto, respetando las condiciones de utilización establecidas por el proveedor.

##### **E.7. Registro y comprobación de la adquisición**

Durante la adquisición se registrará la siguiente información:

- URL de procedencia.
- Fecha y hora de descarga.
- Hash del commit de referencia.
- Identificación y ubicación de los archivos obtenidos.
- Resultado de las operaciones de descarga.
- Incidencias detectadas.

Asimismo, se comprobará que los archivos descargados existen, no están vacíos, contienen JSON válido y se corresponden con los identificadores de los encuentros seleccionados.

#### **F. Requisitos de acceso**

##### **F.1. Requisitos técnicos**

| Requisito | Finalidad |
| --- | --- |
| Conexión a internet | Consulta del repositorio y descarga de los archivos. |
| Navegador web | Consulta documental y descarga manual. |
| Espacio de almacenamiento | Conservación de los archivos originales. |
| Python | Ejecución del procedimiento automatizado de adquisición. |
| Biblioteca HTTP de Python | Realización de las peticiones de descarga. |
| Biblioteca `json` | Lectura y validación de los archivos JSON. |

##### **F.2. Requisitos de autenticación**

| Requisito | Necesidad |
| --- | --- |
| Cuenta de GitHub | No requerida para la descarga directa de archivos públicos. |
| Credenciales de StatsBomb | No requeridas para el mecanismo seleccionado. |
| Clave de API | No requerida. |
| Token de acceso de GitHub | No requerido para la descarga directa prevista. |
| Suscripción comercial a StatsBomb Data API | No requerida para el acceso técnico al repositorio público. |

### **Condiciones de uso**

#### **A. Identificación de la licencia y condiciones aplicables**

La utilización de los datos publicados en StatsBomb Open Data se encuentra regulada por el acuerdo denominado *StatsBomb Public Data User Agreement*, establecido por StatsBomb Services Ltd, cuya última actualización está fechada el 8 de septiembre de 2023.

Este acuerdo regula las condiciones de acceso y utilización de los datos, los derechos de propiedad intelectual, las restricciones aplicables y las responsabilidades de las partes.

| Atributo | Información |
| --- | --- |
| Identificador de la fuente | FUE-001 |
| Denominación de la fuente | StatsBomb Open Data |
| Titular de los datos según el acuerdo | StatsBomb Services Ltd |
| Denominación de la licencia | StatsBomb Public Data User Agreement |
| Naturaleza jurídica | Acuerdo de utilización de datos sujeto a condiciones específicas |
| Fecha de actualización | 8 de septiembre de 2023 |
| Coste de acceso | Gratuito |
| Finalidad autorizada | Investigación y análisis de datos futbolísticos |
| Explotación comercial | Prohibida |
| Propiedad intelectual | Los datos son propiedad de StatsBomb, según el acuerdo |
| Legislación aplicable | Legislación de Inglaterra y Gales |
| Jurisdicción competente | Tribunales ingleses |
| Fecha de revisión documental | 12 de diciembre de 2026 |
| Evidencia documental | [LICENSE.pdf — StatsBomb Public Data User Agreement](https://github.com/hudl/open-data/blob/master/LICENSE.pdf?utm_source=chatgpt.com) |

El carácter público y gratuito del repositorio no implica que los datos sean de dominio público ni que puedan modificarse, reproducirse, redistribuirse o explotarse libremente. Su utilización queda condicionada al cumplimiento de las disposiciones establecidas en el acuerdo.

**Fundamento documental:** preámbulo y cláusulas 1, 7 y 9.

#### **B. Adecuación de las condiciones de uso a GameVision AI**

##### **Utilización prevista de los datos**

La cláusula 1.1 del acuerdo **autoriza la utilización de los datos con fines de investigación, análisis y comprensión compartida de la información futbolística.**

GameVision AI se desarrolla en el marco de un proyecto académico, correspondiente al Trabajo Fin de Máster de Data Science e Inteligencia Artificial, cuya finalidad consiste en el análisis descriptivo y comparativo del rendimiento individual de los futbolistas.

Por tanto, la finalidad general del proyecto resulta **compatible con los usos de investigación y análisis contemplados expresamente por el proveedor.**

No obstante, esta autorización no implica que todas las operaciones técnicas necesarias para el desarrollo del proyecto estén permitidas, especialmente aquellas relacionadas con la modificación, transformación, reproducción y distribución de los datos.

**Fundamento documental:** preámbulo y cláusulas 1.1 y 1.2.

##### **Transformación de los datos**

La cláusula 1.2.1 del acuerdo establece restricciones expresas sobre la edición, distorsión, distribución y reproducción de los datos.

Asimismo, la cláusula 7, relativa a los derechos de propiedad intelectual, restringe la modificación, traducción, transferencia, distribución y explotación de los datos, contemplando el consentimiento previo, expreso y escrito de StatsBomb para las operaciones no autorizadas expresamente.

Estas disposiciones afectan directamente a determinadas operaciones previstas en GameVision AI:

- **Limpieza y depuración de los datos.**
- **Corrección de valores erróneos o inconsistentes.**
- **Normalización de formatos y estructuras.**
- **Transformación de archivos JSON en estructuras tabulares.**
- **Integración de diferentes componentes de información.**
- **Construcción de conjuntos de datos derivados.**
- **Preparación de datos para modelos de aprendizaje automático.**

El acuerdo no distingue expresamente entre la modificación de los archivos originales y la transformación de copias de trabajo con fines exclusivamente académicos y analíticos.

En consecuencia, aunque la finalidad de investigación está autorizada, **no puede confirmarse inequívocamente que todas las operaciones de limpieza y transformación previstas estén amparadas por el acuerdo**.

La conservación de los archivos originales sin modificaciones no elimina esta incertidumbre.

**Se solicitará una aclaración o autorización expresa y escrita al proveedor respecto a las operaciones de transformación necesarias para el desarrollo del proyecto.**

**Fundamento documental:** cláusulas 1.2.1 y 7.

##### **Redistribución de los datos**

La cláusula 1.2.1 **prohíbe expresamente la distribución, reproducción, venta o entrega de los datos a terceros.**

Por tanto, GameVision AI no redistribuirá los archivos originales obtenidos de StatsBomb Open Data mediante el repositorio de GitHub ni mediante otros mecanismos de intercambio de información, **salvo autorización expresa del proveedor.**

Respecto a los conjuntos de datos transformados, el acuerdo tampoco contempla una autorización específica para su redistribución.

En consecuencia, los conjuntos de datos derivados que reproduzcan o incorporen información protegida de StatsBomb no se compartirán sin la correspondiente autorización.

Como alternativa, el repositorio del proyecto contendrá los enlaces a la fuente original, el código propio y las instrucciones necesarias para reproducir los procedimientos autorizados de adquisición y tratamiento de los datos.

Cada integrante del equipo obtendrá los datos directamente desde la fuente oficial, respetando las condiciones de utilización establecidas por el proveedor.

**Fundamento documental:** cláusulas 1.2.1 y 7.

##### **Publicación de muestras de datos**

El acuerdo no establece una excepción específica que autorice la reproducción o publicación de muestras de los datos originales con fines académicos.

Por tanto, **no se publicarán fragmentos de archivos JSON, registros individuales, tablas que reproduzcan los datos originales ni muestras de conjuntos transformados que incorporen información protegida, salvo autorización expresa del proveedor.**

Para satisfacer el requisito de Evolve relativo a la obtención de una muestra real, se contemplan las siguientes medidas:

- Obtener la muestra directamente desde el repositorio oficial.
- Documentar su procedencia y procedimiento de adquisición.
- Facilitar enlaces directos a los archivos originales.
- Proporcionar instrucciones reproducibles de acceso.
- Acordar con el tutor un procedimiento de revisión compatible con las condiciones de utilización.

Adicionalmente, podrán utilizarse **muestras sintéticas de elaboración propia,** que no reproduzcan datos protegidos, para ilustrar la estructura de la información y el funcionamiento del código.

Estas muestras sintéticas tendrán una finalidad exclusivamente ilustrativa y no sustituirán la muestra real exigida por Evolve.

**Fundamento documental:** cláusulas 1.2.1 y 7.

##### **Publicación de análisis y resultados**

El preámbulo del acuerdo **permite expresamente compartir públicamente los análisis y conclusiones obtenidos mediante la utilización de los datos.**

Asimismo, la cláusula 1.4 establece la obligación de incorporar el **logotipo de StatsBomb en las publicaciones de análisis elaborados a partir de sus datos.**

Por tanto, GameVision AI podrá publicar informes, indicadores, visualizaciones y conclusiones de carácter analítico, siempre que:

- Su elaboración respete las condiciones del acuerdo.
- No constituyan una redistribución de los datos originales.
- No tengan una finalidad de explotación comercial.
- No contengan información difamatoria o perjudicial contraria al acuerdo.
- Incorporen el reconocimiento correspondiente a StatsBomb.
- Respeten la normativa aplicable en materia de protección de datos personales.

**Fundamento documental:** preámbulo y cláusulas 1.2 y 1.4.

##### **Utilización de técnicas de aprendizaje automático**

El acuerdo **no regula expresamente la utilización de los datos para el entrenamiento, validación y evaluación de modelos de aprendizaje automático**.

Aunque estas actividades podrían encuadrarse dentro de la finalidad general de investigación y análisis, su ejecución puede requerir operaciones de reproducción, modificación y transformación sujetas a las restricciones del acuerdo.

Por tanto, la utilización de los datos para el desarrollo de modelos de aprendizaje automático, así como la eventual publicación de dichos modelos, queda **pendiente de aclaración por parte del proveedor**.

#### **C. Obligaciones derivadas de la utilización de los datos**

##### **Registro de los usuarios**

El preámbulo y la cláusula 2.2 del acuerdo solicitan que **los usuarios registren su interés en los datos antes de acceder al servicio, proporcionando su nombre y dirección de correo electrónico.**

Los integrantes del equipo de GameVision AI deberán atender esta solicitud de registro y comprobar la disponibilidad del mecanismo indicado por el proveedor.

**Referencia de registro:** [StatsBomb Resource Centre](https://www.statsbomb.com/resource-centre?utm_source=chatgpt.com)

**Fundamento documental:** preámbulo y cláusula 2.2.

##### **Atribución y reconocimiento de la fuente**

De conformidad con la cláusula 1.4, las publicaciones de análisis elaborados a partir de los datos deberán incorporar el **logotipo oficial de StatsBomb.**

Adicionalmente, **GameVision AI incorporará la siguiente referencia textual para garantizar la identificación y trazabilidad de la fuente:**

> Fuente de datos: StatsBomb Open Data (Hudl StatsBomb). LaLiga, temporada 2015/2016.
> 
> 
> [https://github.com/hudl/open-data](https://github.com/hudl/open-data?utm_source=chatgpt.com)
> 

La referencia textual complementará, pero no sustituirá, la obligación de incorporar el logotipo oficial del proveedor.

**Fundamento documental:** cláusula 1.4.

##### **Respeto de los derechos de propiedad intelectual**

La cláusula 7 establece que los datos proporcionados mediante el servicio son propiedad de StatsBomb.

La utilización de los datos en GameVision AI **no implica la adquisición de su titularidad ni la obtención de derechos de explotación distintos de los expresamente contemplados en el acuerdo o autorizados posteriormente por escrito.**

**Fundamento documental:** cláusula 7.

##### **Política de publicación de información en el repositorio del proyecto**

Con el objetivo de garantizar el cumplimiento de las condiciones de utilización de StatsBomb Open Data, se propone adoptar la siguiente política de publicación y distribución de información en el repositorio de GameVision AI.

| Elemento | Política de publicación |
| --- | --- |
| Enlaces a la fuente original | Publicable |
| Referencias documentales | Publicable |
| Instrucciones de acceso y adquisición | Publicable |
| Código propio de adquisición | Publicable |
| Código propio de limpieza y transformación | Publicable si no incorpora datos protegidos. Su ejecución sobre los datos queda condicionada a la autorización correspondiente. |
| Código propio de análisis estadístico | Publicable si no incorpora datos protegidos. |
| Código propio de visualización | Publicable si no incorpora datos protegidos. |
| Archivos originales — Bronze | No publicar sin autorización. |
| Archivos transformados — Silver | No publicar sin autorización cuando incorporen datos protegidos. |
| Conjuntos de datos integrados — Gold | No publicar sin autorización cuando incorporen datos protegidos. |
| Muestras de registros reales | No publicar sin autorización. |
| Muestras sintéticas de elaboración propia | Publicable si no reproducen datos protegidos. |
| Indicadores estadísticos | Publicable bajo las condiciones aplicables a los resultados analíticos. |
| Visualizaciones analíticas | Publicable bajo las condiciones aplicables a los resultados analíticos. |
| Conclusiones de investigación | Publicable con la correspondiente atribución. |
| Modelos de aprendizaje automático entrenados | Pendiente de aclaración. |
| Credenciales e información personal de registro | No publicar. |

Los archivos cuya redistribución no esté autorizada se mantendrán fuera del repositorio compartido. Se utilizarán mecanismos de exclusión del sistema de control de versiones, como el archivo `.gitignore`, para evitar su incorporación accidental.

### **Protección y privacidad**

#### **Marco normativo y contractual aplicable**

La utilización de los datos procedentes de StatsBomb Open Data en GameVision AI deberá respetar tanto la normativa aplicable en materia de protección de datos personales como las condiciones contractuales establecidas por el proveedor.

- Tratamiento y protección de datos personales: https://eur-lex.europa.eu/eli/reg/2016/679/
- Protección de datos personales en el ámbito español: https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673
- Condiciones de utilización, reproducción, modificación y distribución de los datos: https://github.com/hudl/open-data/blob/master/LICENSE.pdf?utm
- Política de privacidad del proveedor, referenciada en el acuerdo de utilización: https://www.hudl.com/privacy

La disponibilidad pública de los datos no excluye la aplicación de la normativa sobre protección de datos personales ni elimina las restricciones contractuales relativas a su utilización y distribución.

El carácter académico y no comercial de GameVision AI tampoco constituye, por sí mismo, una exención del cumplimiento de dichas obligaciones.

#### **Identificación y clasificación de la información**

##### **Criterios de clasificación**

A efectos de protección y privacidad, la información utilizada en GameVision AI se clasificará en las siguientes categorías:

| Categoría | Descripción |
| --- | --- |
| **Datos personales** | **Información relativa a una persona física identificada o identificable**, conforme al artículo 4.1 del RGPD. |
| **Categorías especiales de datos personales** | Información contemplada en el artículo 9 del RGPD, como datos relativos a la **salud, origen racial o étnico, opiniones políticas o datos biométricos dirigidos a identificar de manera unívoca a una persona.** |
| **Datos confidenciales** | Información sometida a **obligaciones de confidencialidad o cuyo acceso o divulgación se encuentre restringido.** |
| **Datos sujetos a restricciones contractuales** | Información cuya utilización, transformación o distribución está limitada por las condiciones establecidas **por su titular o proveedor.** |
| **Datos no personales** | Información que **no permite identificar directa o indirectamente a una persona física.** |

Estas categorías no son necesariamente excluyentes. Un mismo dato puede tener carácter personal y encontrarse, simultáneamente, sujeto a restricciones contractuales de utilización.

##### **Información personal**

StatsBomb Open Data contiene **información relativa a personas físicas identificadas o identificables**, principalmente **futbolistas, entrenadores y árbitros.**

La presencia de datos personales se ha comprobado mediante la consulta directa de los archivos originales correspondientes a LaLiga 2015/2016, utilizando como muestra real el encuentro disputado entre el Real Madrid y el Sporting de Gijón el 17 de enero de 2016, identificado mediante `match_id = 3825739`.

La comprobación documental se ha realizado el 12 de diciembre de 2026.

De conformidad con el artículo 4.1 del Reglamento General de Protección de Datos, la información relativa a la identidad, participación, rendimiento y comportamiento deportivo de los futbolistas constituye información personal cuando se encuentra vinculada a personas físicas identificadas o identificables, aunque corresponda a su actividad profesional y sea públicamente accesible.

La inspección de la muestra ha permitido identificar las siguientes categorías de datos personales:

| Tipo de información | Campos o información identificada | Clasificación |
| --- | --- | --- |
| Identificación directa | `player_name`, `player_nickname`, `player.name` | **Datos personales identificativos.** |
| Identificación indirecta | `player_id`, `player.id`, `jersey_number` | **Datos personales identificativos indirectos.** |
| Características personales | País asociado al futbolista mediante el campo `country`. | **Datos personales.** |
| Información profesional | Equipo, posición deportiva, intervalos de participación e información disciplinaria deportiva. | **Datos personales de carácter profesional.** |
| Rendimiento deportivo | Pases, disparos, goles, recuperaciones, duelos, interceptaciones e indicadores de rendimiento proporcionados por StatsBomb. | **Datos personales relativos al rendimiento profesional.** |
| Comportamiento espacial | Coordenadas de las acciones y posiciones de los futbolistas en determinados eventos deportivos. | **Datos personales relativos al comportamiento deportivo.** |
| Comportamiento temporal | Periodo, minuto, segundo, marca temporal y duración de las acciones vinculadas al futbolista. | **Datos personales relativos al comportamiento deportivo.** |
| Comportamiento táctico y situacional | Posición, participación en acciones colectivas, patrones de juego y acciones bajo presión. | **Datos personales relativos al comportamiento deportivo cuando se vinculan al jugador.** |
| Información relativa a la salud | Eventos de interrupción por lesión y motivos de sustitución relacionados con lesiones. | **Información potencialmente perteneciente a categorías especiales de datos personales.** |
| Información personal de entrenadores | Identificadores, nombres, nombres deportivos, fechas de nacimiento y países asociados. | **Datos personales identificativos y características personales.** |
| Información personal de árbitros | Identificadores, nombres y países asociados. | **Datos personales identificativos y características personales.** |
| Información derivada de futura elaboración | Indicadores agregados, perfiles de rendimiento, clasificaciones y agrupaciones de futbolistas. | **Datos personales derivados cuando permitan identificar directa o indirectamente al futbolista.** |

Se ha confirmado la presencia de información personal de **entrenadores y árbitros** que **no** resulta **necesaria** para la finalidad inicial de GameVision AI.

En aplicación del principio de minimización de datos, se propone **excluir** esta información de los futuros conjuntos de trabajo, así como los campos y valores que puedan revelar **información relativa a la salud de los futbolistas**.

La comprobación realizada acredita la presencia efectiva de datos personales en la muestra examinada.

##### **Información sensible y categorías especiales de datos personales**

El objetivo de GameVision AI **no requiere el tratamiento de categorías especiales de datos personales** contempladas en el artículo 9 del RGPD.

En particular, quedan fuera del alcance del proyecto:

- Información médica y diagnósticos clínicos.
- Datos genéticos.
- Datos biométricos destinados a identificar de manera unívoca a una persona.
- Información sobre origen racial o étnico.
- Opiniones políticas.
- Convicciones religiosas o filosóficas.
- Afiliación sindical.
- Información relativa a la vida sexual u orientación sexual.

La comprobación de los archivos originales de StatsBomb Open Data ha permitido confirmar la presencia de información relacionada con lesiones en los registros de alineaciones y eventos deportivos correspondientes a LaLiga 2015/2016.

Parte de esta información puede constituir una categoría especial de datos personales conforme al artículo 9 del RGPD cuando se vincula a futbolistas identificados o identificables.

**Dado que GameVision AI no requiere información relativa a la salud para alcanzar sus objetivos, se establece como criterio de diseño su exclusión de los conjuntos analíticos, modelos, indicadores y funcionalidades del producto.**

La implementación de estas medidas permitirá reducir los riesgos asociados al tratamiento de información sensible, preservando las variables deportivas necesarias para el análisis descriptivo y comparativo del rendimiento individual.

##### **Información confidencial y datos sujetos a restricciones contractuales**

Los archivos publicados en StatsBomb Open Data son técnicamente accesibles a través de un repositorio público. Por ello, no se consideran confidenciales por el mero hecho de pertenecer al proveedor.

Sin embargo, están sujetos a restricciones contractuales de utilización, modificación, reproducción y distribución, establecidas en las cláusulas 1.2.1 y 7 del *StatsBomb Public Data User Agreement.*

En consecuencia, se distinguirá entre la accesibilidad pública de la información y la autorización para compartirla o reutilizarla.

Asimismo, tendrán carácter privado o de acceso restringido los siguientes elementos generados durante el desarrollo del proyecto:

| Información | Tratamiento previsto |
| --- | --- |
| Credenciales de acceso a servicios tecnológicos | Acceso restringido. |
| Tokens de autenticación y claves de API | Almacenamiento seguro y exclusión del repositorio. |
| Datos personales de los integrantes del equipo | Tratamiento limitado a las necesidades de gestión del proyecto. |
| Información de registro en StatsBomb | Acceso individual y exclusión del repositorio. |
| Comunicaciones privadas con el proveedor | Acceso restringido a las personas autorizadas. |
| Archivos sujetos a restricciones de redistribución | Almacenamiento local y exclusión del repositorio compartido. |

##### **Licitud y principios del tratamiento de datos personales**

**Finalidad del tratamiento**

El tratamiento de datos personales en GameVision AI tendrá como finalidad exclusiva el desarrollo de un proyecto académico orientado al análisis descriptivo y comparativo del rendimiento individual de los futbolistas.

**Los datos no se utilizarán para finalidades incompatibles con el alcance definido, como la evaluación médica, psicológica o económica de los jugadores, la elaboración de perfiles discriminatorios o la adopción automatizada de decisiones de contratación deportiva.**

**Principios aplicables al tratamiento**

GameVision AI adoptará los principios establecidos en el artículo 5 del RGPD.

| Principio | Aplicación en GameVision AI |
| --- | --- |
| Licitud, lealtad y transparencia |  |
| Limitación de la finalidad | Utilizar los datos **exclusivamente para los objetivos académicos** definidos. |
| Minimización de datos | Seleccionar **únicamente** las variables **necesarias para el análisis.** |
| Exactitud | **Evaluar la calidad de la información y evitar conclusiones fundamentadas en datos incorrectos.** |
| Limitación del plazo de conservación | Conservar los datos durante el **periodo necesario para el desarrollo, evaluación y revisión del proyecto.** |
| Integridad y confidencialidad | Adoptar **medidas técnicas y organizativas que eviten accesos, pérdidas o divulgaciones no autorizadas.** |
| Responsabilidad proactiva | **Documentar** las **decisiones** y **medidas adoptadas** para garantizar el cumplimiento de los principios anteriores. |

##### **Identificación de las personas autorizadas y control de acceso**

El acceso a la información utilizada en GameVision AI se limitará a las **personas que necesiten intervenir en el desarrollo, supervisión y evaluación del proyecto, respetando las condiciones contractuales del proveedor.**

Los **integrantes del equipo, el tutor y los evaluadore**s no adquirirán automáticamente derechos de acceso o redistribución por su participación en el proyecto académico.

Cuando sea necesario consultar los archivos originales, se facilitarán los enlaces e instrucciones para su obtención directa desde StatsBomb Open Data, evitando la transferencia de archivos entre usuarios cuando no esté autorizada.

##### **Medidas de minimización y protección de datos**

**Selección de las variables necesarias**

En aplicación del principio de minimización de datos, establecido en el artículo 5.1.c del RGPD, GameVision AI seleccionará únicamente las variables adecuadas, pertinentes y necesarias para alcanzar los objetivos del proyecto.

- **Identificador del jugador**: Conservar en los procesos internos cuando resulte necesario.
- **Nombre del jugador**: Conservar de forma separada cuando resulte viable.
- **Nombre deportivo**: Conservar únicamente cuando aporte utilidad adicional.
- **Fecha de nacimiento:** Excluir, salvo necesidad justificada.
- **Edad:** Incorporar únicamente si resulta relevante y está disponible legítimamente.
- **Nacionalidad**: Excluir del análisis inicial, salvo justificación específica.
- **Dorsal**: Conservar únicamente si resulta necesario para la identificación o contextualización.
- **Equipo**: Conservar.
- **Posición** deportiva: Conservar.
- **Tiempo de participación:** Conservar.
- **Eventos deportivos**: Seleccionar los necesarios.
- **Coordenadas de las acciones deportivas**: Conservar cuando resulten necesarias.
- **Información relativa a lesiones o salud:** Excluir.
- **Información personal ajena al rendimiento deportivo:** Excluir.

**Seudonimización de los datos:**

De conformidad con los artículos 4.5, 25 y 32 del RGPD, se contempla la aplicación de técnicas de seudonimización cuando resulten adecuadas **para reducir los riesgos asociados al tratamiento de datos personales.**

En GameVision AI se propone separar, cuando resulte técnicamente viable, la información identificativa de los futbolistas de los datos utilizados en los procesos de análisis estadístico y aprendizaje automático.

**Anonimización y agregación de resultados**

Cuando la identificación individual de los futbolistas no resulte necesaria, se priorizará la utilización de resultados agregados.

Podrán utilizarse distribuciones estadísticas, medias, medianas, percentiles, agrupaciones posicionales y otras representaciones que permitan comunicar los resultados sin identificar innecesariamente a personas concretas.

No obstante, la agregación no garantiza automáticamente la anonimización. Deberá evaluarse si la combinación de variables, la existencia de grupos reducidos o la disponibilidad de información externa permite identificar indirectamente a los futbolistas.

La identificación individual podrá mantenerse en las funcionalidades de consulta y comparación de jugadores cuando resulte necesaria para la finalidad del producto, exista una base jurídica válida y se respeten las condiciones de utilización de la fuente.

#### **Política de publicación y almacenamiento en GitHub**

El repositorio de GameVision AI podrá contener información de elaboración propia que **no** reproduzca **datos protegidos ni incumpla las condiciones contractuales** del proveedor o la **normativa de protección de datos personales.**

| Elemento | Condiciones de publicación |
| --- | --- |
| **Documentación académica y técnica** | **No** deberá incorporar **información personal innecesaria ni datos cuya reproducción esté restringida.** |
| **Referencias y enlaces a StatsBomb Open Data** | Deberán **identificar** correctamente la procedencia de la información. |
| **Código Python y SQL de elaboración propia** | **No** deberá contener **datos protegidos, credenciales ni información privada.** |
| **Instrucciones de adquisición** | Deberán permitir **acceder directamente a la fuente oficial.** |
| **Scripts de limpieza y transformación** | **Podrán compartirse sin incorporar datos protegido**s.  |
| **Muestras sintéticas** | Deberán ser de **elaboración propia y no reproducir datos protegidos.** |
| **Esquemas y modelos de datos** | **No** deberán incorporar **registros personales reales cuya publicación no esté autorizada.** |
| **Resultados estadísticos** | Deberán **respetar** las **condiciones de utilización, atribución y protección de datos.** |
| **Visualizaciones** | Deberán limitarse a información cuya publicación esté **autorizada**. |
| Archivo `.env.example` | Contendrá exclusivamente **nombres de variables y valores ficticios.** |
| Archivo `.gitignore` | Contendrá las **reglas de exclusión de archivos y directorios restringidos.** |
| **Notebooks de Jupyter** | Deberán revisarse para **eliminar** salidas que reproduzcan **datos restringidos o información personal innecesaria.** |

#### **G.2. Información que deberá mantenerse fuera del repositorio**

| Elemento | Motivo de exclusión |
| --- | --- |
| **Muestras reales de registros** | Restricciones de reproducción y publicación. |
| **Tablas de correspondencia entre identificadores e identidades** | Riesgo de identificación o reidentificación. |
| **Bases de datos locales que incorporen datos protegidos** | Restricciones de redistribución y protección de datos. |
| **Archivos `.env` con valores reales** | Posible exposición de credenciales. |
| **Claves de API** | Riesgo de acceso no autorizado a servicios. |
| **Tokens de autenticación** | Riesgo de suplantación o acceso indebido. |
| **Contraseñas y claves privadas** | Información de seguridad restringida. |
| **Datos personales de registro de los usuarios** | Protección de la privacidad de los integrantes del equipo. |
| **Registros de ejecución con información personal o credenciales** | Riesgo de divulgación accidental. |
| **Copias de seguridad que incorporen información restringida** | Riesgo de reproducción y distribución no autorizadas. |

#### **G.3. Configuración preventiva del repositorio**

Se propone incorporar al archivo `.gitignore` reglas de exclusión adaptadas a la estructura definitiva del proyecto.

El archivo `.gitignore` no elimina archivos previamente incorporados al historial de Git ni impide la publicación de información sensible incluida dentro de archivos permitidos. Por tanto, se complementará con revisiones del contenido antes de cada publicación.

En caso de exposición accidental de credenciales, se procederá a su revocación o sustitución y a la revisión del historial del repositorio.

### Frecuencia y cobertura

#### **Frecuencia de generación de los datos**

Los datos deportivos se generan durante la celebración de cada encuentro, cada vez que se produce una acción registrada por StatsBomb, como un pase, disparo, duelo o recuperación.

Por tanto, su frecuencia de generación es **por evento deportivo, a intervalos irregulares**, y no cada segundo, minuto u hora.

La información relativa a los partidos y las alineaciones se organiza por encuentro, mientras que la información relativa a las competiciones se organiza por temporada.

Según StatsBomb, la temporada seleccionada contiene más de 3.400 eventos por partido, distribuidos entre los 380 encuentros de la competición.

#### **Frecuencia de publicación y actualización de la fuente**

La frecuencia de publicación de StatsBomb Open Data es **irregular y no está sujeta a un calendario fijo**. El proveedor publica conjuntos de datos correspondientes a determinadas competiciones, temporadas o selecciones de partidos.

En concreto, los datos de la temporada completa de **LaLiga 2015/2016** fueron **publicados el 28 de junio de 2023.**

La frecuencia de actualización tampoco presenta una periodicidad garantizada. **El proveedor puede incorporar nuevos datos o modificar los existentes, sin establecer un compromiso de actualización diario, semanal, mensual o anual.**

#### **Periodo disponible y cobertura**

El conjunto de datos seleccionado para GameVision AI presenta la siguiente cobertura:

| Atributo | Cobertura |
| --- | --- |
| **Periodo disponible seleccionado** | **Del 21/08/2015 al 15/05/2016.** |
| **Cobertura temporal** | Una **temporada completa.** |
| Cobertura **geográfica** | **España**. |
| **Competición** | **Primera División española masculina.** |
| **Equipos** | **20**. |
| **Jornadas** | **38**. |
| **Partidos** | **380**. |
| **Cobertura competitiva documentada** | **100 %.** |
| Población objetivo | Futbolistas que participaron efectivamente en la competición durante la temporada seleccionada. |
| Número de futbolistas únicos | Pendiente de cuantificación mediante Python. |
| Volumen estimado de eventos | Superior a 1.292.000. |

#### **Retraso entre el acontecimiento deportivo y su disponibilidad**

La temporada 2015/2016 finalizó el 15 de mayo de 2016, mientras que StatsBomb anunció la publicación del conjunto completo de datos el 28 de junio de 2023.

Por tanto, el retraso entre la finalización de la temporada y la publicación anunciada del conjunto completo fue de **7 años, 1 mes y 13 días**.

#### **Adecuación de la frecuencia y cobertura al uso del producto**

La frecuencia de generación, publicación y actualización de StatsBomb Open Data resulta **adecuada para el alcance académico de GameVision AI,** dado que el producto está orientado al análisis histórico, descriptivo y comparativo del rendimiento individual de los futbolistas y no requiere información en tiempo real.

La disponibilidad de una temporada completa de una misma competición proporciona un contexto competitivo común para la construcción de indicadores, la comparación de futbolistas y la identificación de patrones de rendimiento.

Sin embargo, la antigüedad de los datos y la ausencia de una periodicidad garantizada de actualización limitan su utilización para evaluar el rendimiento actual de los futbolistas o apoyar decisiones de scouting vinculadas al mercado de fichajes vigente.

En consecuencia, **la frecuencia y cobertura de la fuente se consideran adecuadas para la finalidad académica definida**.

## **Granularidad y variables**

### **Granularidad de los datos**

StatsBomb Open Data proporciona **información en formato JSON,** organizada en **cuatro componentes que presentan diferentes niveles de granularidad.**

| Componente | Archivo | ¿Qué representa cada registro? |
| --- | --- | --- |
| Competiciones y temporadas | `competitions.json` | Una **competición en una temporada determinada.** |
| Partidos | `matches/11/27.json` | Un **partido de fútbol**. |
| Alineaciones | `lineups/{match_id}.json` | La información de la alineación de un equipo en un partido, que contiene **registros anidados de futbolistas y sus intervalos posicionales.** |
| Eventos deportivos | `events/{match_id}.json` | Un **evento registrado durante un partido, como un pase, disparo, duelo o recuperación.** |

El archivo de alineaciones contiene, a su vez, tres niveles de granularidad:

| Nivel | Unidad de registro |
| --- | --- |
| **Equipo** | Un equipo en un partido. |
| **Futbolista** | Un futbolista incluido en la alineación de un equipo en un partido. |
| **Intervalo posicional** | Un intervalo durante el cual un futbolista ocupa una determinada posición deportiva. |

La **granularidad principal** de los datos deportivos es el **evento individual**, mientras que la **unidad principal de análisis de GameVision AI** es el **futbolista**.

Por tanto, **será necesario agregar los eventos deportivos para obtener indicadores de rendimiento por futbolista, partido y temporada.**

### **Campos que permiten identificar los registros**

| Registro | Campos identificativos | Tipo de dato |
| --- | --- | --- |
| Competición-temporada | `competition_id` + `season_id` | Enteros |
| Partido | `match_id` | Entero |
| Equipo en un partido | `match_id` + `team_id` | Enteros |
| Futbolista en un partido y equipo | `match_id` + `team_id` + `player_id` | Enteros |
| Intervalo posicional | `match_id` + `team_id` + `player_id` + `from_period` + `from` | Enteros y texto |
| Evento deportivo | `id` | Cadena de texto  |

### **Variables principales, tipos de datos y unidades**

#### **Competiciones y temporadas**

| Campo | Variable | Tipo de dato original | Unidad o formato |
| --- | --- | --- | --- |
| `competition_id` | Identificador de competición | Entero | Código |
| `competition_name` | Nombre de competición | Texto | Categoría nominal |
| `country_name` | País | Texto | Categoría nominal |
| `competition_gender` | Categoría masculina o femenina | Texto | Categoría nominal |
| `competition_youth` | Competición juvenil | Booleano | Verdadero/falso |
| `competition_international` | Competición internacional | Booleano | Verdadero/falso |
| `season_id` | Identificador de temporada | Entero | Código |
| `season_name` | Temporada | Texto | AAAA/AAAA |
| `match_updated` | Fecha de actualización registrada | Texto | Fecha y hora |

**Evidencia:** https://raw.githubusercontent.com/hudl/open-data/master/data/competitions.json

#### **Partidos**

| Campo | Variable | Tipo de dato original | Unidad o formato |
| --- | --- | --- | --- |
| `match_id` | Identificador del partido | Entero | Código |
| `competition.competition_id` | Identificador de competición | Entero | Código |
| `season.season_id` | Identificador de temporada | Entero | Código |
| `match_date` | Fecha del partido | Texto | AAAA-MM-DD |
| `kick_off` | Hora de inicio | Texto | HH:MM:SS.mmm |
| `match_week` | Jornada | Entero | Número de jornada |
| `home_team.home_team_id` | Identificador del equipo local | Entero | Código |
| `away_team.away_team_id` | Identificador del equipo visitante | Entero | Código |
| `home_team.home_team_name` | Nombre del equipo local | Texto | Categoría nominal |
| `away_team.away_team_name` | Nombre del equipo visitante | Texto | Categoría nominal |
| `home_score` | Goles del equipo local | Entero | Goles |
| `away_score` | Goles del equipo visitante | Entero | Goles |
| `last_updated` | Fecha de actualización registrada | Texto | Fecha y hora |

**Evidencia:** https://raw.githubusercontent.com/hudl/open-data/master/data/matches/11/27.json

#### **Alineaciones**

| Campo | Variable | Tipo de dato original | Unidad o formato |
| --- | --- | --- | --- |
| `team_id` | Identificador del equipo | Entero | Código |
| `team_name` | Nombre del equipo | Texto | Categoría nominal |
| `lineup[].player_id` | Identificador del futbolista | Entero | Código |
| `lineup[].player_name` | Nombre del futbolista | Texto | Texto identificativo |
| `lineup[].player_nickname` | Nombre deportivo | Texto o nulo | Texto identificativo |
| `lineup[].jersey_number` | Dorsal | Entero | Código |
| `lineup[].country.name` | País asociado al futbolista | Texto | Categoría nominal |
| `lineup[].positions[].position_id` | Identificador de posición | Entero | Código |
| `lineup[].positions[].position` | Posición deportiva | Texto | Categoría nominal |
| `lineup[].positions[].from` | Inicio del intervalo posicional | Texto | MM:SS |
| `lineup[].positions[].to` | Fin del intervalo posicional | Texto o nulo | MM:SS |
| `lineup[].positions[].from_period` | Periodo de inicio | Entero | Número de periodo |
| `lineup[].positions[].to_period` | Periodo de finalización | Entero o nulo | Número de periodo |
| `lineup[].positions[].start_reason` | Motivo de inicio del intervalo | Texto | Categoría nominal |
| `lineup[].positions[].end_reason` | Motivo de finalización del intervalo | Texto | Categoría nominal |
| `lineup[].cards` | Información disciplinaria | Lista de objetos | Registros de tarjetas |

**Evidencia:** https://raw.githubusercontent.com/hudl/open-data/master/data/lineups/3825739.json

#### **Eventos deportivos**

| Campo | Variable | Tipo de dato original | Unidad o formato |
| --- | --- | --- | --- |
| `id` | Identificador del evento | Texto | UUID |
| `index` | Orden del evento | Entero | Número secuencial |
| `type.id` | Identificador del tipo de evento | Entero | Código |
| `type.name` | Tipo de evento | Texto | Categoría nominal |
| `player.id` | Identificador del futbolista | Entero | Código |
| `player.name` | Nombre del futbolista | Texto | Texto identificativo |
| `team.id` | Identificador del equipo | Entero | Código |
| `position.id` | Identificador de posición | Entero | Código |
| `position.name` | Posición deportiva | Texto | Categoría nominal |
| `period` | Periodo del partido | Entero | Número de periodo |
| `minute` | Minuto del evento | Entero | Minutos |
| `second` | Segundo del evento | Entero | Segundos |
| `timestamp` | Marca temporal dentro del periodo | Texto | HH:MM:SS.mmm |
| `duration` | Duración del evento | Decimal | Segundos |
| `location` | Coordenadas iniciales del evento | Lista de números | Coordenadas X, Y |
| `possession` | Identificador de posesión | Entero | Código dentro del partido |
| `possession_team.id` | Identificador del equipo en posesión | Entero | Código |
| `play_pattern.name` | Patrón de juego | Texto | Categoría nominal |
| `under_pressure` | Acción bajo presión | Booleano | Verdadero/falso |
| `pass.recipient.id` | Identificador del receptor del pase | Entero | Código |
| `pass.length` | Longitud del pase | Decimal | Yardas |
| `pass.angle` | Ángulo del pase | Decimal | Radianes |
| `pass.height.name` | Altura del pase | Texto | Categoría ordinal |
| `pass.outcome.name` | Resultado del pase | Texto | Categoría nominal |
| `pass.end_location` | Coordenadas finales del pase | Lista de números | Coordenadas X, Y |
| `shot.statsbomb_xg` | Probabilidad estimada de gol | Decimal | Probabilidad entre 0 y 1 |
| `shot.outcome.name` | Resultado del disparo | Texto | Categoría nominal |
| `shot.end_location` | Coordenadas finales del disparo | Lista de números | Coordenadas X, Y y, cuando proceda, Z |
| `shot.type.name` | Tipo de disparo | Texto | Categoría nominal |
| `shot.technique.name` | Técnica del disparo | Texto | Categoría nominal |
| `shot.body_part.name` | Parte del cuerpo utilizada | Texto | Categoría nominal |
| `tactics.formation` | Formación táctica | Entero | Código de formación |
| `related_events` | Identificadores de eventos relacionados | Lista de textos | UUID |

**Evidencias:** [raw.githubusercontent.com/hudl/open-data/master/data/events/3825739.json](https://raw.githubusercontent.com/hudl/open-data/master/data/events/3825739.json) y *StatsBomb Open Events Structure and Data Specification*.

#### **Consideraciones sobre los tipos y unidades de las variables**

- **Variables identificativas:** los identificadores numéricos tienen carácter nominal, aunque se almacenen como números enteros.
- **Variables cuantitativas discretas:** goles, minutos, segundos y otros recuentos.
- **Variables cuantitativas continuas:** duración, longitud, ángulo, coordenadas y probabilidad estimada de gol.
- **Variables cualitativas nominales:** nombres, posiciones, tipos de eventos y resultados de las acciones.
- **Variables cualitativas ordinales:** altura del pase.
- **Variables booleanas:** indicadores que expresan la presencia o ausencia de una característica.
- **Variables temporales:** fechas, horas y marcas temporales, almacenadas originalmente como cadenas de texto.
- **Variables semiestructuradas:** listas y objetos anidados que contienen información adicional.

Las coordenadas espaciales utilizan el sistema de referencia de StatsBomb de **120 × 80 unidades**, por lo que **no deben interpretarse directamente como dimensiones reales del terreno de juego en metros.**

### **Compatibilidad de los niveles de granularidad y periodos**

GameVision AI **utiliza inicialmente una única fuente, StatsBomb Open Data**, compuesta por cuatro conjuntos de información relacionados.

**Aunque** estos componentes **presentan diferentes niveles de granularidad, disponen de identificadores comunes que permiten plantear su integración.**

| Componentes relacionados | Campos de relación | Cardinalidad prevista |
| --- | --- | --- |
| Competiciones y temporadas – Partidos | `competition_id` + `season_id` | 1:N |
| Partidos – Alineaciones por equipo | `match_id` | 1:N |
| Alineaciones por equipo – Futbolistas | `match_id` + `team_id` | 1:N |
| Futbolistas en alineaciones – Intervalos posicionales | `match_id` + `team_id` + `player_id` | 1:N |
| Partidos – Eventos deportivos | `match_id` | 1:N |
| Futbolistas en alineaciones – Eventos asociados al jugador | `match_id` + `team_id` + `player_id` | 1:N |

Respecto a la compatibilidad temporal, todos los componentes seleccionados deberán corresponder al mismo ámbito competitivo:

| Atributo | Valor |
| --- | --- |
| País | España |
| Competición | LaLiga |
| `competition_id` | 11 |
| Temporada | 2015/2016 |
| `season_id` | 27 |
| Periodo | Agosto de 2015 – mayo de 2016 |

La consulta de los archivos originales correspondientes al partido `3825739` permite comprobar la correspondencia de los identificadores de partido, equipos y futbolistas entre los diferentes componentes.

Por tanto, **los componentes presentan niveles de granularidad y periodos compatibles para su integración**, siempre que se respeten sus respectivas unidades de registro y se validen las relaciones para evitar duplicidades y errores de agregación.

No se contempla inicialmente la combinación con fuentes externas adicionales.
