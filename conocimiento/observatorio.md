# Observatorio Económico y Social de Nariño

Documento de referencia del Observatorio Económico y Social de Nariño, Plataforma Territorial de Inteligencia Económica y Simulación de Políticas. Reúne lo que muestra la página, cómo se usa, de dónde salen los datos, qué métodos usa cada pestaña y las cifras principales. Las cifras de este documento corresponden a la copia oficial de datos del 27/10/2026 y a la configuración por defecto de cada pestaña, con todo Nariño seleccionado. Si la persona cambia filtros u opciones en la página, los resultados que ve pueden ser distintos.

## Qué es el observatorio
Gobernanza basada en evidencia · Departamento de Nariño Observatorio Económico y Social de Nariño Plataforma Territorial de Inteligencia Económica y Simulación de Políticas «Del dato al territorio: evidencia para cerrar brechas entre la capital, la cordillera, la frontera sur y el litoral pacífico.» Explore nueve dimensiones del desarrollo con cifras oficiales, compare municipios, identifique patrones espaciales y simule decisiones fiscales.
Fuentes y cobertura que destaca la portada. DANE · DNP · MinDefensa · Policía · UNODC · SIMCI · MinEducación · MinSalud · MGN-DANE · Cobertura 2005–2025 · Copias oficiales del 27/10/2026.
Cada vez que se abre, la página intenta consultar en vivo las series publicadas en datos.gov.co (homicidios, secuestros, violencia intrafamiliar, coca y educación). Si el servidor no responde, usa la copia oficial verificada del 27/10/2026. Por eso la página puede mostrar cifras más recientes que las de este documento, y la barra superior indica cuántas fuentes se actualizaron en vivo ese día.

Ficha técnica y créditos de autoría

**Ficha técnica**

- Producto. Observatorio Económico y Social de Nariño – Plataforma Territorial de Inteligencia Económica y Simulación de Políticas (v2.0 auditada)

- Cobertura. Departamento de Nariño: 13 subregiones, 64 municipios · 2005–2025 según disponibilidad oficial de cada serie

- Dimensiones. Equidad · Mercado laboral · Precios · Seguridad · Economías ilícitas · Cuentas económicas · Finanzas públicas · CTeI · Desarrollo social

- Métodos. EDA; Moran I, Geary C y LISA con contigüidad real; K-Means, Ward y DBSCAN; PCA; MCO, Ridge, Lasso, ElasticNet, SVR y Random Forest; ADF, Johansen, VAR/VECM, IRF y FEVD; ARIMA/ETS; panel de efectos fijos; XAI

- Cartografía. Marco Geoestadístico Nacional (MGN 2018, DANE), unión por código DIVIPOLA de 5 dígitos

- Tecnología. Python · pandas · statsmodels · scikit-learn · PySAL · Plotly · Streamlit · Gemini (asistente Galeras)

**Autoría**

Estudiantes del Seminario de Investigación

- Autores. Nataly Viteri, Francisco Javier Lagos, Camilo Linares

- Programa. Economía

- Facultad. Facultad de Ciencias Económicas y Administrativas

- Universidad. Universidad de Nariño

- Docente. Julio Riascos

- Seminario. Investigación Regional

- Lugar y año. San Juan de Pasto, 2026

El observatorio fue creado por estudiantes del programa de Economía de la Universidad de Nariño. Sus autores son Nataly Viteri, Francisco Javier Lagos, Camilo Linares. Lo desarrollaron en el Seminario de Investigación Regional con el docente Julio Riascos, en San Juan de Pasto, 2026. Está dirigido a personas sin mucho conocimiento técnico, por eso cada módulo trae un recuadro en lenguaje claro y deja los métodos formales en el desplegable de Detalles técnicos.

## Cómo usar el observatorio
La página trae una guía de seis pasos para pasar de la consulta a la decisión pública.

- Paso 1. **Elija su territorio**. En el Panel de control seleccione subregiones; la lista de municipios se ajusta en cascada. (dónde se hace Panel de control)
- Paso 2. **Defina el periodo**. Ajuste los años. Si un indicador no tiene dato en ese año, la app usa el más cercano y lo avisa. (dónde se hace Panel de control)
- Paso 3. **Compare y ubique**. En Comparar verá quién está mejor y peor, y en Mapas si los problemas se concentran en una misma zona. (dónde se hace Comparar · Mapas)
- Paso 4. **Descubra patrones**. Parecidos agrupa territorios con situaciones similares y el Ranking resume muchos indicadores en un solo puntaje. (dónde se hace Parecidos · Ranking)
- Paso 5. **Simule decisiones**. Mueva los controles fiscales y compare el escenario con la línea base hasta 2030, con bandas de incertidumbre. (dónde se hace Simulador)
- Paso 6. **Lea el diagnóstico**. Cada módulo trae un recuadro en lenguaje claro y un botón de Detalles técnicos con los métodos y pruebas formales. (dónde se hace Todas)

**Pantalla de bienvenida.** Al abrir la página aparece una portada con el escudo y el mapa de Nariño. Se cierra con el botón Ingresar al observatorio.

**Panel de control territorial.** Está arriba de las pestañas y tiene cuatro partes.
- Subregiones. Lista para marcar una o varias de las 13 subregiones. Si no se marca ninguna se muestra todo Nariño.
- Municipios. Lista para marcar uno o varios municipios. Solo muestra los municipios de las subregiones elegidas. Si no se marca ninguno se usan todos los de esas subregiones.
- Periodo. Barra para elegir el año inicial y el año final, entre 2005 y 2025.
- Botones Aplicar filtros y Restablecer. Los cambios del panel solo se aplican al pulsar Aplicar filtros. Mientras no se pulse, el recuadro de estado dice Cambios sin aplicar. Restablecer vuelve a todo Nariño y a todo el periodo.

Al aplicar filtros se actualizan el perfil del territorio en Inicio y todas las pestañas que usan municipios. Además, la vista del ranking en Comparar pasa a Selección actual, y el territorio del Simulador, del pronóstico en Econometría y del Diagnóstico se ajusta a la selección.

**Pestañas.** El observatorio tiene 11 pestañas. Inicio, Comparar, Mapas, Parecidos, Ranking, ¿Qué influye?, Econometría, Machine learning, Simulador, Diagnóstico e Investigación. Cada una calcula sus resultados al abrirla y se actualiza sola al cambiar sus opciones. En Econometría y Machine learning hay que pulsar el botón Ejecutar después de elegir el modelo y las variables.

**Detalles técnicos.** Cada pestaña tiene un desplegable llamado Detalles técnicos con las pruebas estadísticas, tablas de coeficientes y la explicación de los métodos.

**Descargar datos.** Al final de cada pestaña hay un desplegable llamado Descargar datos de esta pestaña (Excel o CSV). Se marcan las tablas que se quieren, se elige el formato y se pulsa Preparar descarga. Luego aparece el botón Archivo listo, haga clic para descargarlo. En Excel cada tabla va en una hoja y se agrega una hoja de información con los filtros y las fuentes. En CSV, si se eligen varias tablas, se entregan en un archivo .zip. Siempre se pueden descargar además tres tablas generales, que son el panel municipal con todos los indicadores, los indicadores del censo 2018 por municipio y las series departamentales de Nariño. Las descargas usan los filtros aplicados en el panel.

**Informe en PDF.** Cada pestaña, menos Investigación, tiene un desplegable llamado Informe en PDF de esta pestaña. Se eligen las secciones y se pulsa Generar informe. El informe trae portada con el territorio, el periodo y la fecha, y puede incluir resumen ejecutivo, contexto económico y social de nariño, perfil del territorio seleccionado, análisis de esta pestaña, notas metodológicas y calidad de datos, fuentes y referencias. Cada cifra va con su año y su fuente oficial.

**Asistente virtual Galeras.** Es el chat que aparece en la burbuja Asistente virtual, abajo a la derecha. Responde preguntas sobre el observatorio y sobre la investigación de informalidad de jóvenes graduados en Pasto, a partir de documentos de referencia como este. Usa búsqueda híbrida (BM25 y embeddings combinados con RRF) y el modelo Gemini de Google.

## Pestañas del observatorio

### Pestaña Inicio
Muestra el pulso general de Nariño. Tiene seis tarjetas con indicadores clave, el perfil del territorio elegido en el panel, el gráfico del PIB real y su crecimiento anual, la estructura productiva por ramas, el pulso social (pobreza multidimensional, pobreza monetaria y Gini, y tasa de homicidios), un recuadro de ciencia, tecnología e innovación, la guía de uso, la tabla de trazabilidad de fuentes, la bitácora de auditoría de datos y la ficha técnica con los créditos.

**Tarjetas de indicadores clave de Inicio**

- **Tamaño de la economía (PIB)**. $ 15,0 billones (Nariño · 2025 (dato preliminar)). Valor de todo lo que produce Nariño en un año. Se mide con precios de 2015 para quitar el efecto de la inflación. Cambio ▲ 2,7 % frente a 2024.
- **Desempleo**. 9,3 % (Pasto y su área metropolitana · 2025). De cada 100 personas que buscan trabajo, cuántas no lo consiguen. Cambio ▼ 1,7 puntos frente a 2024.
- **Pobreza multidimensional (IPM)**. 13,2 % (Nariño · 2025). Porcentaje de personas con varias carencias a la vez en educación, salud, trabajo, vivienda o servicios. Cambio ▼ 4,9 puntos frente a 2024.
- **Cultivos de coca**. 74.548 ha (Nariño · 2024). Hectáreas sembradas con coca que detecta el monitoreo satelital de Naciones Unidas (SIMCI). Cambio ▲ 14,7 % frente a 2023.
- **Homicidios**. 17,4 (Nariño · 2025). Homicidios por cada 100.000 habitantes. Así se puede comparar sin importar el tamaño de la población. Cambio ▼ 16,9 % frente a 2024.
- **Pobreza por ingresos**. 33,4 % (Nariño · 2025 · desigualdad (Gini) 0,486). Personas cuyo ingreso no alcanza para los gastos básicos. El Gini va de 0 (igualdad total) a 1 (máxima desigualdad). Cambio ▼ 5,8 puntos frente a 2024.

**Perfil del territorio.** 📍 **Perfil del territorio seleccionado.** Las tarjetas y gráficos de esta pestaña describen a todo el departamento. Elija una subregión o uno o varios municipios en el **Panel de control territorial** y pulse **«Aplicar filtros»** para ver aquí su ficha comparada con la mediana de Nariño; el resto de pestañas también lo destacará.

**Ciencia, tecnología e innovación**

**🔬 Ciencia, tecnología e innovación (CTeI)**

Nariño ocupa posiciones intermedias-bajas en el **Índice Departamental de Competitividad**. La inversión pública en proyectos de CTeI reportada en MapaInversiones (DNP) es baja y muy irregular entre años: concentra picos en 2013, 2019 y 2021 (gráfico).

| IDC | Puntaje (0-10) | Puesto |
| --- | --- | --- |
| 2023 | 4,57 | 19 de 33 |
| 2024 | 3,78 | 21 de 33 |
| 2025 | — | 20 de 33 |

Fuente: Consejo Privado de Competitividad y U. del Rosario, informes IDC 2024 y 2025 (2023 según el recálculo publicado en 2024). Puntajes entre ediciones no son estrictamente comparables por cambios metodológicos.

### Pestaña Comparar
Pregunta que responde: ¿Cómo está cada municipio frente a los demás? Compare los 64 municipios con cifras oficiales. Vea quién está mejor y peor, cuánto se separan las subregiones y las zonas, cómo han cambiado con los años y qué municipios se salen de lo común.

**Controles de la pestaña Comparar.** Indicador (lista de indicadores municipales, por defecto tasa de homicidios), Año de corte (por defecto 2024) y Vista del ranking (25 más críticos, 25 mejores o Selección actual).

**Qué muestra la pestaña Comparar.** Ranking de municipios, diferencias entre subregiones (cajas), comparación por zonas, evolución en el tiempo y casos fuera de lo común. En Detalles técnicos trae estadística descriptiva, prueba de normalidad de Shapiro-Wilk, Kruskal-Wallis, ANOVA y correlación de Spearman, y un botón para descargar los datos filtrados en CSV.

**Resultados de la pestaña Comparar con la configuración por defecto**

**🧭 Diagnóstico para la decisión pública**

En **2024** la mediana municipal de **tasa de homicidios** en Nariño fue **17,6** (por 100.000 hab.).

- Situación más crítica: **Policarpa** (Cordillera) con 222,1; más favorable: **Albán** (Río Mayo) con 0,0.
- Entre subregiones, **Cordillera** presenta el peor promedio y **Sabana** el mejor: brecha de **15,1 veces**.
- Por zonas, **Cordillera** tiene la situación más difícil (98,4) y **Capital** la más favorable (7,9).
- Entre 2005 y 2025 la mediana pasó de 30,4 a 12,1: **mejora**.
- **4** municipios con valores atípicos requieren revisión focalizada.

● Copia oficial guardada el 27/10/2026 · MinDefensa · datos.gov.co m8fd-ahd9

Detección de valores atípicos (2024)

Umbrales de Tukey: -29,4 a 67,9 · Z con media 25,2 y desviación 33,9

| Municipio | Subregión | Tasa de homicidios | Z-score | Criterio |
| --- | --- | --- | --- | --- |
| Policarpa | Cordillera | 222,1 | 5,81 | IQR alto · |Z|>2,5 |
| Cumbitara | Cordillera | 117,7 | 2,73 | IQR alto · |Z|>2,5 |
| Taminango | Cordillera | 103,3 | 2,30 | IQR alto |
| Ricaurte | Pie de Monte Costero | 75,5 | 1,48 | IQR alto |

**Detalles técnicos de la pestaña Comparar con la configuración por defecto**

**Estadística descriptiva por subregión (2024)**

| Subregión | n | Media | Mediana | Desv. est. | Mín. | Máx. | CV (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Abades | 3 | 19,61 | 18,00 | 20,45 | 0,000 | 40,81 | 104,33 |
| Centro | 6 | 8,020 | 7,412 | 5,632 | 0,000 | 17,28 | 70,22 |
| Cordillera | 5 | 103,01 | 103,27 | 76,54 | 31,08 | 222,11 | 74,30 |
| Exprovincia de Obando | 13 | 16,19 | 13,02 | 14,28 | 0,000 | 38,72 | 88,22 |
| Guambuyaco | 4 | 31,67 | 25,54 | 21,99 | 12,77 | 62,81 | 69,43 |
| Juanambú | 5 | 21,60 | 23,96 | 14,82 | 0,000 | 37,38 | 68,63 |
| Occidente | 4 | 23,53 | 20,94 | 11,07 | 13,18 | 39,05 | 47,05 |
| Pacífico Sur | 2 | 10,65 | 10,65 | 15,06 | 0,000 | 21,30 | 141,42 |
| Pie de Monte Costero | 2 | 54,52 | 54,52 | 29,61 | 33,58 | 75,45 | 54,31 |
| Río Mayo | 7 | 14,03 | 11,76 | 13,59 | 0,000 | 32,45 | 96,89 |
| Sabana | 5 | 6,828 | 8,618 | 6,459 | 0,000 | 12,76 | 94,59 |
| Sanquianga | 5 | 29,27 | 26,79 | 19,49 | 0,000 | 51,03 | 66,59 |
| Telembí | 3 | 14,51 | 8,047 | 11,97 | 7,151 | 28,33 | 82,54 |

**Pruebas formales**

| Prueba | Estadístico | p-valor | Conclusión (α = 5 %) |
| --- | --- | --- | --- |
| Shapiro-Wilk (normalidad) | 0,631 | 0,0000 | No normal |
| Jarque-Bera (normalidad) | 905,286 | 0,0000 | No normal |
| Kruskal-Wallis (subregiones) | 25,449 | 0,0128 | Subregiones difieren |
| ANOVA F (medias por subregión) | 4,855 | 0,0000 | Medias difieren |

Asimetría: 3,637 · Curtosis (exceso): 16,928 · Gini territorial del indicador: 0,556 · CV global: 134,4 % · Observaciones imputadas en el corte: 0.

### Pestaña Mapas
Pregunta que responde: ¿Dónde se concentran los problemas? Mapas con los límites oficiales de cada municipio. Muestran si los municipios vecinos tienen situaciones parecidas y señalan las zonas calientes, donde el problema se agrupa, y las zonas frías, donde la situación es mejor.

**Controles de la pestaña Mapas.** Indicador (por defecto pobreza multidimensional IPM), Año (2024), Matriz de pesos espaciales W (Contigüidad Queen, Contigüidad Rook, K vecinos más cercanos o Distancia inversa) y k vecinos para la opción KNN (de 2 a 8, por defecto 4).

**Qué muestra la pestaña Mapas.** Mapa coroplético por municipio con límites oficiales MGN-DANE, mapa de clústeres LISA (Alto-Alto son zonas calientes, Bajo-Bajo zonas frías, Alto-Bajo y Bajo-Alto casos atípicos), mapa de significancia del Moran local, diagrama de dispersión de Moran y evolución del I de Moran en el tiempo cuando el indicador es anual.

**Resultados de la pestaña Mapas con la configuración por defecto**

**🗺️ El indicador se concentra geográficamente**

El I de Moran es **0,573** y significativo (p = 0,001): municipios con valores parecidos de **pobreza multidimensional (IPM)** tienden a ser vecinos. Las causas trascienden los límites municipales: conviene un enfoque **subregional**.

- **Focos críticos**: Barbacoas, El Charco, La Tola, Magüí, Mosquera, Olaya Herrera, Francisco Pizarro, Roberto Payán, Tumaco.
- **Núcleos de buen desempeño**: Aldana, Ancuya, Consacá, Contadero, Córdoba, Ipiales, Linares, Pupiales.
- Matriz de vecindad: **Contigüidad Queen (fronteras MGN)** sobre límites oficiales MGN-DANE.

● Copia oficial guardada el 27/10/2026 · DANE · IPM municipal CNPV 2018

ℹ️ Pobreza multidimensional (IPM) es un corte oficial único (2018); el año seleccionado no aplica.

**Detalles técnicos de la pestaña Mapas con la configuración por defecto**

**Autocorrelación espacial global**

| Estadístico | Valor |
| --- | --- |
| I de Moran global | 0.5725 |
| Pendiente OLS de Wz sobre z (verificación) | 0.5725 |
| E[I] = −1/(n−1) | -0.0158 |
| Var(I) bajo normalidad | 0.0060 |
| z (normalidad) | 7.5765 |
| p-valor (normalidad) | 3.5473e-14 |
| z (permutaciones) | 7.5169 |
| p-valor pseudo (999 permutaciones) | 0.001 |
| C de Geary | 0.4692 |
| p-valor Geary | 0.001 |
| Vecinos promedio | 5.125 |
| Mín. / máx. vecinos | 1 / 8 |
| Municipios en clúster LISA (α = 5 %) | 20 |
| Siguen significativos con corrección FDR | 10 |

Motor: PySAL/esda 4.15.1. W estandarizada por filas; la pendiente del diagrama coincide con el I de Moran por construcción. Contigüidad calculada sobre los polígonos MGN (fronteras compartidas reales). Los LISA se evalúan municipio por municipio al 5 %; al hacer 64 pruebas algunos pueden salir significativos por azar, por eso se informa también cuántos sobreviven a la corrección FDR.

**LISA significativos**

| Municipio | Subregión | I local | p (pseudo) | Clúster |
| --- | --- | --- | --- | --- |
| Magüí | Telembí | 3,128 | 0,0010 | Alto-Alto |
| Mosquera | Sanquianga | 2,236 | 0,0010 | Alto-Alto |
| Olaya Herrera | Sanquianga | 3,623 | 0,0010 | Alto-Alto |
| La Tola | Sanquianga | 3,535 | 0,0010 | Alto-Alto |
| Roberto Payán | Telembí | 3,462 | 0,0010 | Alto-Alto |
| Cuaspud | Exprovincia de Obando | -0,379 | 0,0030 | Alto-Bajo |
| La Florida | Centro | -0,750 | 0,0030 | Alto-Bajo |
| El Charco | Sanquianga | 2,016 | 0,0030 | Alto-Alto |
| Tumaco | Pacífico Sur | 0,826 | 0,0030 | Alto-Alto |
| Pupiales | Exprovincia de Obando | 0,678 | 0,0070 | Bajo-Bajo |
| Córdoba | Exprovincia de Obando | 0,276 | 0,0090 | Bajo-Bajo |
| Barbacoas | Telembí | 1,710 | 0,0120 | Alto-Alto |
| Francisco Pizarro | Pacífico Sur | 2,016 | 0,0120 | Alto-Alto |
| Ipiales | Exprovincia de Obando | 0,822 | 0,0190 | Bajo-Bajo |
| Consacá | Occidente | 0,394 | 0,0270 | Bajo-Bajo |
| Cumbitara | Cordillera | -0,331 | 0,0290 | Bajo-Alto |
| Contadero | Exprovincia de Obando | 0,081 | 0,0320 | Bajo-Bajo |
| Linares | Occidente | 0,483 | 0,0380 | Bajo-Bajo |
| Aldana | Exprovincia de Obando | 0,731 | 0,0410 | Bajo-Bajo |
| Ancuya | Occidente | 0,920 | 0,0410 | Bajo-Bajo |

### Pestaña Parecidos
Pregunta que responde: ¿Qué municipios se parecen entre sí? Agrupa los municipios que viven situaciones parecidas, para que cada grupo pueda recibir políticas pensadas para él.

**Controles de la pestaña Parecidos.** Variables de agrupación (varias), Algoritmo (K-Means, Jerárquico Ward o DBSCAN), Número de tipologías k (2 a 8, por defecto 4), ε de DBSCAN (0,8 a 4,0, por defecto 2,4) y la casilla Log en variables asimétricas.

**Qué muestra la pestaña Parecidos.** Mapa de los grupos en el plano de componentes principales, mapa de tipologías, gráfico de calidad (silueta), perfil de cada grupo y tabla con los municipios de cada tipología. En Detalles técnicos trae Silhouette, Calinski-Harabasz, Davies-Bouldin y dendrograma.

**Resultados de la pestaña Parecidos con la configuración por defecto**

**🧩 Tipologías para focalizar la política pública**

Con **K-Means** los 64 municipios se agrupan en **4** tipologías con estructura **razonable** (Silhouette = 0,285). El algoritmo con mejor separación es **K-Means**.

- La tipología más numerosa es **T1: ↓ coca sobre el área municipal, ↓ tasa de homicidios** (40 municipios).
- Los perfiles permiten diseñar **paquetes de política diferenciados**.
- Variables anuales promediadas en 2005–2025 y cortes censales 2018; 9 variables (log en las asimétricas).

| Tipología | N.º municipios | Municipios |
| --- | --- | --- |
| T1: ↓ coca sobre el área municipal, ↓ tasa de homicidios | 40 | Albán, Aldana, Ancuya, Arboleda, Belén, Buesaco, Colón, Consacá, Contadero, Córdoba, Cuaspud, Cumbal, El Peñol, El Tablón de Gómez, El Tambo, Funes, Guachucal, Guaitarilla, Gualmatán, Iles, La Cruz, La Florida, La Llanada, La Unión, Los Andes, Mallama, Nariño, Ospina, Potosí, Providencia, Pupiales, Sandoná, San Bernardo, San Lorenzo, San Pablo, San Pedro de Cartago, Sapuyes, Taminango, Tangua, Yacuanquer |
| T2: ↑ coca sobre el área municipal, ↑ tasa de homicidios | 7 | Cumbitara, El Rosario, Leiva, Linares, Policarpa, Samaniego, Tumaco |
| T3: ↓ dependencia de transferencias, ↑ generación de recursos propios | 6 | Pasto, Chachagüí, Imués, Ipiales, Puerres, Túquerres |
| T4: ↑ sin acceso a fuente de agua mejorada, ↑ pobreza multidimensional | 11 | Barbacoas, El Charco, La Tola, Magüí, Mosquera, Olaya Herrera, Francisco Pizarro, Ricaurte, Roberto Payán, Santa Bárbara, Santacruz |

**Detalles técnicos de la pestaña Parecidos con la configuración por defecto**

**Comparación de algoritmos**

| Algoritmo | Clústeres | Ruido | Silhouette ↑ | Calinski-Harabasz ↑ | Davies-Bouldin ↓ |
| --- | --- | --- | --- | --- | --- |
| K-Means | 4 | 0 | 0,285 | 21,6 | 1,169 |
| Jerárquico (Ward) | 4 | 0 | 0,277 | 21,2 | 1,220 |
| DBSCAN | 2 | 6 | 0,184 | 4,3 | 1,134 |

Variables estandarizadas. Transformaciones: Tasa de homicidios: log(1+x), Coca sobre el área municipal: log(1+x). K-Means con 25 inicializaciones; Ward; DBSCAN con ε = 2.4 y mínimo 3 vecinos.

### Pestaña Ranking
Pregunta que responde: ¿Qué municipios tienen mayor desarrollo? Resume varios indicadores en un solo puntaje de 0 a 100 para ordenar los municipios según su nivel de desarrollo.

**Controles de la pestaña Ranking.** Variables del índice (varias, por defecto privaciones del censo, valor agregado per cápita, cobertura educativa y otros).

**Qué muestra la pestaña Ranking.** Índice sintético de desarrollo de 0 a 100 construido con componentes principales (PCA). Muestra el gráfico de sedimentación, las cargas de cada variable, el mapa del puntaje, el biplot y el ranking completo de los 64 municipios. En Detalles técnicos trae criterio de Kaiser, prueba KMO y prueba de Bartlett.

**Resultados de la pestaña Ranking con la configuración por defecto**

**📉 Un solo número para comparar el desarrollo municipal**

El análisis resume **10 indicadores** en **3 componente(s)** que conservan el **69,2 %** de la información. El primer componente se asocia sobre todo a: sin acceso a fuente de agua mejorada, inadecuada eliminación de excretas, trabajo informal (privación IPM).

- Mayor desarrollo relativo: **Pasto, Ipiales, Chachagüí**.
- Menor desarrollo relativo: **Magüí, Olaya Herrera, Roberto Payán**.
- Subregión más rezagada: **Telembí** (6,0/100); más avanzada: **Centro** (62,2/100).
- Adecuación muestral: KMO = 0,723 (aceptable); Bartlett p < 0,001.

**Detalles técnicos de la pestaña Ranking con la configuración por defecto**

**Autovalores**

| Componente | Autovalor | % varianza | % acumulado |
| --- | --- | --- | --- |
| CP1 | 4,034 | 39,71 | 39,71 |
| CP2 | 1,811 | 17,83 | 57,53 |
| CP3 | 1,182 | 11,63 | 69,17 |
| CP4 | 0,786 | 7,74 | 76,91 |
| CP5 | 0,666 | 6,55 | 83,46 |
| CP6 | 0,583 | 5,74 | 89,20 |
| CP7 | 0,477 | 4,70 | 93,90 |
| CP8 | 0,276 | 2,71 | 96,61 |
| CP9 | 0,247 | 2,44 | 99,05 |
| CP10 | 0,097 | 0,95 | 100,00 |

**Cargas factoriales**

| Variable | CP1 | CP2 | CP3 | CP4 | CP5 |
| --- | --- | --- | --- | --- | --- |
| Bajo logro educativo | 0,485 | 0,421 | 0,654 | -0,003 | -0,052 |
| Sin acceso a fuente de agua mejorada | 0,856 | 0,021 | -0,356 | 0,011 | -0,286 |
| Inadecuada eliminación de excretas | 0,785 | -0,015 | -0,481 | -0,107 | -0,261 |
| Trabajo informal (privación IPM) | 0,775 | 0,277 | 0,183 | -0,218 | -0,015 |
| Valor agregado per cápita (real) | 0,663 | 0,102 | -0,207 | -0,029 | 0,658 |
| Cobertura neta en educación | 0,551 | 0,371 | -0,161 | 0,622 | 0,124 |
| Deserción escolar intraanual | 0,433 | -0,523 | 0,421 | 0,478 | -0,129 |
| Tasa de homicidios | 0,530 | -0,669 | 0,217 | -0,234 | 0,199 |
| Coca sobre el área municipal | 0,709 | -0,504 | 0,087 | -0,121 | -0,056 |
| Índice de Desempeño Fiscal | 0,367 | 0,658 | 0,249 | -0,206 | -0,073 |

**Peso de cada variable en el índice**

| Variable | Peso en el índice (%) |
| --- | --- |
| Sin acceso a fuente de agua mejorada | 12,2 |
| Inadecuada eliminación de excretas | 12,1 |
| Bajo logro educativo | 12,0 |
| Tasa de homicidios | 11,0 |
| Coca sobre el área municipal | 10,9 |
| Trabajo informal (privación IPM) | 10,1 |
| Deserción escolar intraanual | 9,1 |
| Índice de Desempeño Fiscal | 9,0 |
| Valor agregado per cápita (real) | 7,0 |
| Cobertura neta en educación | 6,6 |

**Pruebas de adecuación**

Bartlett: χ² = 291,11, gl = 45, p = 0,00000 · KMO = 0,723. Variables orientadas (alto = mejor). Cada variable pesa según el cuadrado de su carga en los componentes con autovalor > 1, ponderado por la varianza que explica cada componente (OCDE, Handbook on Constructing Composite Indicators, 2008). Los pesos no son negativos y suman 100 %, de modo que mejorar cualquier indicador nunca reduce el índice. El resultado se reescala de 0 a 100. Faltantes puntuales se completan con la mediana departamental antes de estandarizar.

### Pestaña ¿Qué influye?
Pregunta que responde: ¿Qué factores se relacionan con cada indicador? Muestra qué factores van de la mano con un indicador, por ejemplo qué se relaciona con más pobreza, y qué tan bien se puede anticipar el indicador con esos factores.

**Controles de la pestaña ¿Qué influye?.** Variable a explicar (por defecto IPM), Factores explicativos (varios) y Modelo a graficar (Mejor modelo, MCO, Ridge, Lasso, ElasticNet, SVR o Random Forest).

**Qué muestra la pestaña ¿Qué influye?.** Compara seis modelos (MCO robusto, Ridge, Lasso, ElasticNet, SVR y Random Forest) con validación, muestra observado frente a predicho, importancia de los factores, residuos y gráfico Q-Q. En Detalles técnicos trae Breusch-Pagan, RESET de Ramsey y VIF.

**Resultados de la pestaña ¿Qué influye? con la configuración por defecto**

**🤖 ¿Qué factores explican el indicador?**

Se compararon seis modelos para explicar **pobreza multidimensional (IPM)** con 8 factores y 64 municipios (corte transversal). El mejor desempeño **fuera de muestra** es de **ElasticNet** (R² = 0,452).

Asociaciones estadísticamente robustas (MCO con errores robustos HC3):

- **Cobertura neta en educación**: reduce pobreza multidimensional (IPM) (-0,381 por unidad; p = 0,000).
- **Tasa de homicidios**: reduce pobreza multidimensional (IPM) (-0,134 por unidad; p = 0,015).
- **Coca sobre el área municipal**: aumenta pobreza multidimensional (IPM) (+10,354 por unidad; p = 0,017).

Lectura causal sujeta a exogeneidad; la vista técnica reporta diagnósticos de especificación. ● Copia oficial guardada el 27/10/2026 · DANE · IPM municipal CNPV 2018

| Modelo | RMSE | MAE | R² fuera de muestra | R² CV (media) | R² CV (desv.) |
| --- | --- | --- | --- | --- | --- |
| ElasticNet | 11,923 | 9,175 | 0,452 | 0,383 | 0,158 |
| Ridge (L2) | 12,300 | 9,198 | 0,416 | 0,344 | 0,202 |
| Lasso (L1) | 12,602 | 9,674 | 0,387 | 0,303 | 0,234 |
| MCO | 12,872 | 9,402 | 0,361 | 0,278 | 0,350 |
| Random Forest | 13,953 | 11,096 | 0,249 | 0,105 | 0,369 |
| SVR (RBF) | 14,151 | 11,330 | 0,228 | 0,144 | 0,227 |

**Detalles técnicos de la pestaña ¿Qué influye? con la configuración por defecto**

**Desempeño predictivo fuera de muestra**

| Modelo | RMSE | MAE | R² fuera de muestra | R² CV (media) | R² CV (desv.) |
| --- | --- | --- | --- | --- | --- |
| ElasticNet | 11,923 | 9,175 | 0,452 | 0,383 | 0,158 |
| Ridge (L2) | 12,300 | 9,198 | 0,416 | 0,344 | 0,202 |
| Lasso (L1) | 12,602 | 9,674 | 0,387 | 0,303 | 0,234 |
| MCO | 12,872 | 9,402 | 0,361 | 0,278 | 0,350 |
| Random Forest | 13,953 | 11,096 | 0,249 | 0,105 | 0,369 |
| SVR (RBF) | 14,151 | 11,330 | 0,228 | 0,144 | 0,227 |

**MCO con errores estándar robustos HC3**

| Variable | β | EE | t | p-valor | IC 95 % inf. | IC 95 % sup. | Sig. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Constante | 104,2264 | 49,5718 | 2,103 | 0,0355 | 7,0674 | 201,3855 | \*\* |
| Valor agregado per cápita (real) | -0,9783 | 0,8248 | -1,186 | 0,2356 | -2,5949 | 0,6383 |  |
| Cobertura neta en educación | -0,3815 | 0,0997 | -3,826 | 0,0001 | -0,5769 | -0,1860 | \*\*\* |
| Deserción escolar intraanual | 3,7547 | 2,8868 | 1,301 | 0,1934 | -1,9034 | 9,4127 |  |
| Tasa de homicidios | -0,1336 | 0,0552 | -2,422 | 0,0155 | -0,2418 | -0,0255 | \*\* |
| Coca sobre el área municipal | 10,3541 | 4,3428 | 2,384 | 0,0171 | 1,8424 | 18,8659 | \*\* |
| Dependencia de transferencias | 0,2135 | 0,4386 | 0,487 | 0,6265 | -0,6462 | 1,0732 |  |
| Generación de recursos propios | -0,1420 | 0,2179 | -0,652 | 0,5146 | -0,5691 | 0,2851 |  |
| Partos institucionales | -0,4978 | 0,2545 | -1,956 | 0,0505 | -0,9966 | 0,0010 | \* |

\*\*\* p < 0,01 · \*\* p < 0,05 · \* p < 0,10

**Diagnósticos de especificación**

| Diagnóstico | Resultado |
| --- | --- |
| R² / R² ajustado | 0,5779 / 0,5165 |
| F robusto · p | 11,568 · 0,0000 |
| AIC / BIC | 500,12 / 519,55 |
| Breusch-Pagan (LM · p) | 9,032 · 0,3396 |
| RESET de Ramsey (F · p) | 2,009 · 0,1442 |
| Jarque-Bera (JB · p) | 0,766 · 0,6817 |
| Durbin-Watson | 1,913 |
| Número de condición | 4.644,7 |

**Multicolinealidad (VIF)**

| Variable | VIF |
| --- | --- |
| Valor agregado per cápita (real) | 1,46 |
| Cobertura neta en educación | 1,44 |
| Deserción escolar intraanual | 1,50 |
| Tasa de homicidios | 2,05 |
| Coca sobre el área municipal | 1,98 |
| Dependencia de transferencias | 1,83 |
| Generación de recursos propios | 1,88 |
| Partos institucionales | 1,36 |

**Matriz de varianzas-covarianzas de β (robustos HC3)**

|  | const | va\_pc | cobertura\_neta | desercion | tasa\_homicidios | coca\_pct | dep\_transf | rec\_propios | partos\_inst |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| const | 2.457,366782 | 7,487606 | 0,093749 | -30,810374 | 0,825258 | 3,603959 | -19,688767 | -7,023090 | -6,693422 |
| va\_pc | 7,487606 | 0,680311 | -0,020377 | 0,291058 | -0,008551 | 1,454547 | -0,043708 | -0,052595 | -0,064610 |
| cobertura\_neta | 0,093749 | -0,020377 | 0,009941 | -0,031453 | 0,000030 | 0,087970 | -0,009281 | -0,008058 | 0,004644 |
| desercion | -30,810374 | 0,291058 | -0,031453 | 8,333722 | -0,035252 | -1,506607 | 0,304222 | 0,115207 | -0,158781 |
| tasa\_homicidios | 0,825258 | -0,008551 | 0,000030 | -0,035252 | 0,003045 | -0,141453 | -0,009649 | -0,002301 | 0,001494 |
| coca\_pct | 3,603959 | 1,454547 | 0,087970 | -1,506607 | -0,141453 | 18,860030 | -0,108769 | -0,249753 | 0,017054 |
| dep\_transf | -19,688767 | -0,043708 | -0,009281 | 0,304222 | -0,009649 | -0,108769 | 0,192396 | 0,077047 | 0,018192 |
| rec\_propios | -7,023090 | -0,052595 | -0,008058 | 0,115207 | -0,002301 | -0,249753 | 0,077047 | 0,047483 | -0,003114 |
| partos\_inst | -6,693422 | -0,064610 | 0,004644 | -0,158781 | 0,001494 | 0,017054 | 0,018192 | -0,003114 | 0,064771 |

**Salida completa de statsmodels**

### Pestaña Econometría
Pregunta que responde: Laboratorio de modelos econométricos Elija primero el modelo, luego la variable que quiere explicar y los factores, y pulse Ejecutar. Abajo aparecen los resultados principales con una explicación en palabras simples.

**Controles de la pestaña Econometría.** 1. Modelo, 2. Variable a explicar (Y) y 3. Factores explicativos (X), y luego el botón Ejecutar. Según el modelo aparecen controles extra. En regresión por cuantiles se elige el cuantil 0,25, 0,50 o 0,75. En los modelos espaciales se elige la vecindad entre municipios. En VAR y VECM se eligen de 2 a 4 series departamentales, la variante (Automático, VAR en niveles, VAR en diferencias o VECM), la variable que recibe el choque, la que responde, el horizonte en años y si el efecto es acumulado. En ARIMA y ETS se elige el territorio (Nariño o un municipio), el indicador y la variante.

**Qué muestra la pestaña Econometría.** Laboratorio con doce modelos. Regresión · MCO con errores robustos; Regresión · Por cuantiles; Conteos · Poisson; Conteos · Binomial negativa; Elección binaria · Logit; Elección binaria · Probit; Panel · Efectos fijos; Panel · Efectos aleatorios y prueba de Hausman; Espacial · Rezago espacial (SAR); Espacial · Error espacial (SEM); Series de tiempo · VAR y VECM (efectos en cadena); Series de tiempo · ARIMA y ETS (pronóstico). Los modelos de series de tiempo usan series departamentales de Nariño y no aplican los filtros de subregión y municipio.

**Resultados de la pestaña Econometría con la configuración por defecto**

**📐 Resultado · Regresión · MCO con errores robustos**

Se estimó un **regresión lineal (MCO)** para explicar **pobreza multidimensional (IPM)** con 8 factores, usando promedios municipales del periodo de 2005 a 2025 (64 observaciones). Medida de ajuste: R² = **0,578**.

Factores con relación estadística clara:

- **Cobertura neta en educación** se asocia con menos pobreza multidimensional (IPM) (p = 0,000).
- **Tasa de homicidios** se asocia con menos pobreza multidimensional (IPM) (p = 0,015).
- **Coca sobre el área municipal** se asocia con más pobreza multidimensional (IPM) (p = 0,017).

- Errores estándar robustos HC3.

Muestra relaciones estadísticas, no prueba que un factor cause el resultado. ● Copia oficial guardada el 27/10/2026 · DANE · IPM municipal CNPV 2018

Resultados principales

Observaciones

64

R²

0,578

R² ajustado

0,516

AIC

500,1

BIC

519,6

Breusch-Pagan (p)

0,3396

RESET de Ramsey (p)

0,1442

**Coeficientes estimados**

| Variable | Coeficiente | Error estándar | Estadístico | p-valor | IC 95 % inf. | IC 95 % sup. | Sig. |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Constante | 104,2264 | 49,5718 | 2,1025 | 0,0355 | 7,0674 | 201,3855 | \*\* |
| Valor agregado per cápita (real) | -0,9783 | 0,8248 | -1,1861 | 0,2356 | -2,5949 | 0,6383 |  |
| Cobertura neta en educación | -0,3815 | 0,0997 | -3,8259 | 0,0001 | -0,5769 | -0,1860 | \*\*\* |
| Deserción escolar intraanual | 3,7547 | 2,8868 | 1,3006 | 0,1934 | -1,9034 | 9,4127 |  |
| Tasa de homicidios | -0,1336 | 0,0552 | -2,4215 | 0,0155 | -0,2418 | -0,0255 | \*\* |
| Coca sobre el área municipal | 10,3541 | 4,3428 | 2,3842 | 0,0171 | 1,8424 | 18,8659 | \*\* |
| Dependencia de transferencias | 0,2135 | 0,4386 | 0,4867 | 0,6265 | -0,6462 | 1,0732 |  |
| Generación de recursos propios | -0,1420 | 0,2179 | -0,6516 | 0,5146 | -0,5691 | 0,2851 |  |
| Partos institucionales | -0,4978 | 0,2545 | -1,9559 | 0,0505 | -0,9966 | 0,0010 | \* |

\*\*\* p < 0,01 · \*\* p < 0,05 · \* p < 0,10

**Multicolinealidad (VIF)**

| Variable | VIF |
| --- | --- |
| Valor agregado per cápita (real) | 1,46 |
| Cobertura neta en educación | 1,44 |
| Deserción escolar intraanual | 1,50 |
| Tasa de homicidios | 2,05 |
| Coca sobre el área municipal | 1,98 |
| Dependencia de transferencias | 1,83 |
| Generación de recursos propios | 1,88 |
| Partos institucionales | 1,36 |

**Detalles técnicos de la pestaña Econometría con la configuración por defecto**

**Salida completa del modelo**

### Pestaña Machine learning
Pregunta que responde: Laboratorio de machine learning Elija el modelo, la variable que quiere predecir y los factores, y pulse Ejecutar. El modelo se evalúa con datos que no vio al entrenar, para medir qué tan bien predice de verdad.

**Controles de la pestaña Machine learning.** 1. Modelo, 2. Variable a predecir (Y) y 3. Factores (X), y luego el botón Ejecutar.

**Qué muestra la pestaña Machine learning.** Laboratorio con diez modelos. Regresión lineal (referencia), Ridge, Lasso, ElasticNet, Árbol de decisión, Random Forest, Gradient Boosting, SVR (máquina de soporte vectorial), k vecinos más cercanos, Red neuronal (perceptrón multicapa). El modelo se evalúa con datos que no vio al entrenar, mediante validación cruzada, y se muestran métricas, observado frente a predicho, importancia de factores y residuos.

**Resultados de la pestaña Machine learning con la configuración por defecto**

**🤖 Resultado · Random Forest**

El modelo **Random Forest** aprendió a predecir **pobreza multidimensional (IPM)** con 8 factores y 64 municipios (2005 a 2025). En datos que no vio durante el entrenamiento explica el **25 %** de la variación: capacidad predictiva **baja**.

- Los factores que más pesan son **Coca sobre el área municipal, Cobertura neta en educación, Valor agregado per cápita (real)**.
- Error típico de predicción (RMSE): 14,0 % · error absoluto medio: 11,1 %.

Un buen poder predictivo no implica que un factor cause el resultado. ● Copia oficial guardada el 27/10/2026 · DANE · IPM municipal CNPV 2018

Resultados principales

R² fuera de muestra

0,249

RMSE

14,0 %

MAE

11,1 %

Observaciones

64

Factores

8

Configuración

300 árboles · mínimo 3 observaciones por hoja

**Importancia de los factores**

| Factor | Importancia media | Desv. est. |
| --- | --- | --- |
| Coca sobre el área municipal | 0,2767 | 0,1490 |
| Cobertura neta en educación | 0,1309 | 0,0764 |
| Valor agregado per cápita (real) | 0,0899 | 0,0428 |
| Partos institucionales | -0,0032 | 0,0183 |
| Deserción escolar intraanual | -0,0097 | 0,0402 |
| Generación de recursos propios | -0,0206 | 0,0328 |
| Dependencia de transferencias | -0,0358 | 0,0184 |
| Tasa de homicidios | -0,0605 | 0,0190 |

**Detalles técnicos de la pestaña Machine learning con la configuración por defecto**

**Validación cruzada por bloques**

| Bloque | Observaciones de prueba | R² | RMSE | MAE |
| --- | --- | --- | --- | --- |
| 1 | 13 | 0,297 | 12,800 | 9,828 |
| 2 | 13 | -0,612 | 12,918 | 10,423 |
| 3 | 13 | 0,150 | 16,248 | 12,424 |
| 4 | 13 | 0,425 | 12,691 | 10,068 |
| 5 | 12 | 0,265 | 14,821 | 12,875 |

Validación en 5 bloques aleatorios. Importancia por permutación con 8 repeticiones sobre un 25 % de datos reservados. Configuración: 300 árboles · mínimo 3 observaciones por hoja.

### Pestaña Simulador
Pregunta que responde: ¿Qué pasaría si cambian las finanzas del municipio? Pruebe qué pasaría si un territorio recauda más, depende menos de las transferencias o invierte más, y compárelo con lo que pasaría sin cambios hasta 2030.

**Controles de la pestaña Simulador.** Alcance territorial (Todo Nariño, una subregión o un municipio), Recaudo propio predial más ICA (cambio en puntos porcentuales, de −10 a 20, por defecto 10), Dependencia de transferencias SGP (de −20 a 10, por defecto −5), Magnitud de la inversión (de −5 a 5, por defecto 2), Duración del choque en años (1 a 5, por defecto 3) y Persistencia de los efectos ρ (0 a 0,9, por defecto 0,5).

**Qué muestra la pestaña Simulador.** Tarjetas con el efecto del escenario en 2030 frente a la línea base sobre valor agregado per cápita, cobertura neta en educación, tasa de homicidios y desempleo de Pasto A.M., con su intervalo del 90 %, y un gráfico de abanico al 2030. Usa elasticidades de un panel de efectos fijos, simulación Monte Carlo de 1.000 réplicas y la ley de Okun para el desempleo.

**Resultados de la pestaña Simulador con la configuración por defecto**

Valor agregado per cápita real

+0,03 %

IC 90 %: -0,89 a 0,97 · no concluyente

Cobertura neta en educación

+0,22 p.p.

IC 90 %: -0,38 a 0,81 · no concluyente

Tasa de homicidios

-0,03

IC 90 %: -1,52 a 1,57 · no concluyente

Desempleo Pasto A.M.

-0,00 p.p.

IC 90 %: -0,18 a 0,17 · no concluyente

**🎯 Resultado del escenario**

Escenario en **Todo Nariño**: +10 p.p. en recursos propios, -5 p.p. en dependencia de transferencias y +2 p.p. en magnitud de la inversión durante 3 año(s). Las tarjetas muestran la diferencia frente a la línea base en 2030 y su intervalo del 90 %; **«no concluyente»** significa que la evidencia histórica no permite distinguir el efecto de cero.

Palancas con evidencia histórica (p < 0,10):

- Valor agregado per cápita real: Dependencia de transferencias (β = 0,0016, p = 0,034).

Elasticidades estimadas con datos oficiales (DNP-IDF, DANE, MEN, MinDefensa) en un panel de efectos fijos de municipio y año; simulación de forma reducida, útil para comparar escenarios y no como predicción puntual. La persistencia ρ = 0.5 es un supuesto del escenario y no se estima con los datos: con ρ mayor que 0 el efecto se acumula hasta 2,0 veces el efecto de un año, algo que el panel estático no respalda por sí solo; con ρ = 0 el resultado coincide con lo que estima el modelo.

**Detalles técnicos de la pestaña Simulador con la configuración por defecto**

**Especificación**

yit = αi + τt + β₁ recursos propiosi,t−1 + β₂ dependencia de transferenciasi,t−1 + β₃ magnitud de inversióni,t−1 + εit; errores agrupados por municipio. Dinámica: efectot = ρ·efectot−1 + β′·choquet−1, ρ = 0.5. Bandas: β ~ N(β̂, V̂) con 1.000 réplicas. Líneas base: crecimiento mediano 8 años (VA), tendencia lineal 6 años (cobertura), convergencia a la media de 5 años con vida media de 1 año (homicidios).

**Variable dependiente: Valor agregado per cápita real (log) · R² = 0,788 · n = 832 · 2011–2023**

| Palanca (rezago 1) | β | EE agrupado | t | p-valor | Sig. |
| --- | --- | --- | --- | --- | --- |
| Generación de recursos propios | 0,00028 | 0,00103 | 0,266 | 0,7902 |  |
| Dependencia de transferencias | 0,00158 | 0,00075 | 2,116 | 0,0344 | \*\* |
| Magnitud de la inversión | 0,00287 | 0,00370 | 0,776 | 0,4379 |  |

**Variable dependiente: Cobertura neta en educación · R² = 0,645 · n = 822 · 2011–2023**

| Palanca (rezago 1) | β | EE agrupado | t | p-valor | Sig. |
| --- | --- | --- | --- | --- | --- |
| Generación de recursos propios | 0,05534 | 0,05730 | 0,966 | 0,3342 |  |
| Dependencia de transferencias | -0,03748 | 0,06403 | -0,585 | 0,5583 |  |
| Magnitud de la inversión | -0,11386 | 0,16521 | -0,689 | 0,4907 |  |

**Variable dependiente: Tasa de homicidios · R² = 0,650 · n = 832 · 2011–2023**

| Palanca (rezago 1) | β | EE agrupado | t | p-valor | Sig. |
| --- | --- | --- | --- | --- | --- |
| Generación de recursos propios | -0,09099 | 0,11610 | -0,784 | 0,4332 |  |
| Dependencia de transferencias | -0,09051 | 0,10133 | -0,893 | 0,3717 |  |
| Magnitud de la inversión | 0,23396 | 0,27744 | 0,843 | 0,3991 |  |

**Ley de Okun (Pasto A.M., excluye 2020-2021)**

Δ desempleo = 0,015 + (-0,163) · crecimiento del PIB · EE robusto = 0,084, p = 0,0504, R² = 0,091

### Pestaña Diagnóstico
Pregunta que responde: Diagnóstico y recomendaciones para cada municipio Genera un diagnóstico del municipio elegido con sus fortalezas, sus rezagos y recomendaciones, y explica qué factores pesan más en su resultado.

**Controles de la pestaña Diagnóstico.** Resultado a explicar (IPM, valor agregado per cápita, tasa de homicidios, cobertura neta, deserción o coca sobre el área) y Municipio a diagnosticar (por defecto Pasto).

**Qué muestra la pestaña Diagnóstico.** Diagnóstico del municipio con fortalezas, rezagos y recomendaciones, radar de percentiles frente a los demás municipios, explicación local de su resultado, importancia por permutación y dependencia parcial. Usa Random Forest e interpretabilidad (XAI).

**Resultados de la pestaña Diagnóstico con la configuración por defecto**

**🔎 Diagnóstico automatizado · Pasto**

**Pasto** (Centro, capital) tiene cerca de **404.102** habitantes (DANE) y un IPM censal de **16,3 %**. Su pobreza multidimensional (IPM) de referencia es **16,3 %** (el modelo predice 28,2 %).**

- **Fortalezas relativas:** pobreza multidimensional (IPM) (p100), trabajo informal (privación IPM) (p100), índice de Desempeño Fiscal (p100).
- **Rezagos prioritarios:** violencia intrafamiliar (denuncias) (p2).

**Recomendaciones territoriales:**

- **Violencia intrafamiliar (denuncias)** (percentil 2): Fortalecer comisarías de familia, rutas de atención y prevención en colegios (una tasa alta de denuncias también refleja mayor capacidad institucional para denunciar).

Percentil orientado: 100 = mejor situación entre los 64 municipios. Diagnóstico automático: complementar con conocimiento local.

**Detalles técnicos de la pestaña Diagnóstico con la configuración por defecto**

**Modelo explicativo**

Random Forest (250 árboles, hoja mínima 3) sobre el corte transversal municipal 2005–2025; R² en datos no vistos = 0,328. Importancia por permutación (10 repeticiones) en la muestra de prueba. Explicación local: diferencia entre la predicción del municipio y la obtenida al llevar cada factor a la mediana (análisis ceteris paribus).

| Variable | Importancia media | Desv. est. |
| --- | --- | --- |
| Violencia intrafamiliar (denuncias) | 0,1364 | 0,1438 |
| Coca sobre el área municipal | 0,0920 | 0,0505 |
| Cobertura neta en educación | 0,0637 | 0,0561 |
| Valor agregado per cápita (real) | 0,0567 | 0,0440 |
| Índice de Desempeño Fiscal | 0,0087 | 0,0089 |
| Magnitud de la inversión | -0,0007 | 0,0052 |
| Generación de recursos propios | -0,0082 | 0,0322 |
| Deserción escolar intraanual | -0,0112 | 0,0428 |
| Partos institucionales | -0,0136 | 0,0202 |
| Tasa de homicidios | -0,0198 | 0,0106 |
| Dependencia de transferencias | -0,0327 | 0,0122 |

**Tablero de percentiles de Pasto**

| Indicador | Valor | Mediana Nariño | Percentil orientado | Mediana subregión (percentil) |
| --- | --- | --- | --- | --- |
| Pobreza multidimensional (IPM) | 16,3 % | 42,7 % | 100 | 50 |
| Sin acceso a fuente de agua mejorada | 1,5 % | 17,0 % | 96 | 84 |
| Trabajo informal (privación IPM) | 81,8 % | 93,5 % | 100 | 96 |
| Valor agregado per cápita (real) | $ 12,41 | $ 6,46 | 97 | 84 |
| Cobertura neta en educación | 101,8 % | 79,8 % | 92 | 52 |
| Deserción escolar intraanual | 1,64 % | 1,70 % | 53 | 84 |
| Partos institucionales | 99,7 % | 92,9 % | 73 | 65 |
| Tasa de homicidios | 11,3 | 16,2 | 66 | 75 |
| Violencia intrafamiliar (denuncias) | 487,4 | 68,8 | 2 | 23 |
| Coca sobre el área municipal | 0,00 % | 0,00 % | 72 | 72 |
| Generación de recursos propios | 81,1 % | 37,9 % | 98 | 63 |
| Índice de Desempeño Fiscal | 76,1 | 65,9 | 100 | 67 |

### Pestaña Investigación
Presenta el trabajo de seminario *De la universidad a la informalidad. Factores asociados a la informalidad laboral de los jóvenes graduados en Pasto, 2019 a 2025*, de Francisco Javier Lagos Tello, Cristian Camilo Linares Guerrero y Julieth Nathaly Viteri Zambrano. Muestra la ficha del estudio, tarjetas con los resultados clave, gráficos del panorama de informalidad frente a 23 ciudades, sobreeducación, áreas de conocimiento, efectos marginales de los modelos, descomposición de Fairlie, robustez, conclusiones y un desplegable con las tablas técnicas. Esta pestaña no tiene descargas ni informe en PDF y sus resultados son fijos, así que los filtros del panel no la modifican. El detalle completo del estudio está en el documento del artículo.

**ℹ️ Esta pestaña tiene su propia definición y su propia población**

El resto del observatorio muestra la informalidad oficial del DANE para todos los ocupados de Pasto A.M. (56,5 % en 2025). Este estudio mide otra cosa: la proporción de **jóvenes graduados ocupados que no cotizan a pensión**. Por eso las dos cifras no se deben comparar entre sí.

Los resultados son los del documento final del estudio y cubren solo la ciudad de Pasto entre 2019 y 2025, así que los filtros del panel no los modifican. Se leen como asociaciones condicionales a estar ocupado y no como efectos causales.

## Indicadores del observatorio
Cada indicador tiene un nivel (municipal o departamental), una unidad, un sentido (si más es mejor o peor), un tipo de corte (serie anual o corte único del censo 2018) y una fuente oficial.
- **Pobreza multidimensional (IPM)**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente DANE · IPM municipal CNPV 2018.
- **IPM rural (centros poblados y rural disperso)**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Distribución del ingreso y equidad. Sentido más es peor. Fuente DANE · IPM municipal CNPV 2018.
- **Brecha urbano-rural del IPM**. Nivel municipal, corte único del censo 2018. Unidad puntos porcentuales. Dimensión Distribución del ingreso y equidad. Sentido más es peor. Fuente DANE · IPM municipal CNPV 2018.
- **Bajo logro educativo**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente DANE · Privaciones IPM CNPV 2018.
- **Sin acceso a fuente de agua mejorada**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente DANE · Privaciones IPM CNPV 2018.
- **Inadecuada eliminación de excretas**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente DANE · Privaciones IPM CNPV 2018.
- **Sin aseguramiento en salud**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente DANE · Privaciones IPM CNPV 2018.
- **Trabajo informal (privación IPM)**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Mercado de trabajo. Sentido más es peor. Fuente DANE · Privaciones IPM CNPV 2018.
- **Analfabetismo**. Nivel municipal, corte único del censo 2018. Unidad % de personas. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente DANE · Privaciones IPM CNPV 2018.
- **Valor agregado per cápita (real)**. Nivel municipal, serie anual. Unidad millones COP de 2015 por habitante. Dimensión Cuentas económicas y valor agregado. Sentido más es mejor. Fuente DANE · Valor agregado municipal 2011-2024p, deflactado con el VAB de Nariño.
- **Peso de actividades primarias en el VA**. Nivel municipal, corte 2024p. Unidad % del VA municipal (2024p). Dimensión Cuentas económicas y valor agregado. Sentido neutro. Fuente DANE · VA municipal por grandes actividades 2024p.
- **Tasa de homicidios**. Nivel municipal, serie anual. Unidad por 100.000 hab.. Dimensión Seguridad ciudadana y orden público. Sentido más es peor. Fuente MinDefensa · datos.gov.co m8fd-ahd9.
- **Tasa de secuestros**. Nivel municipal, serie anual. Unidad por 100.000 hab.. Dimensión Seguridad ciudadana y orden público. Sentido más es peor. Fuente MinDefensa · datos.gov.co d7zw-hpf4.
- **Violencia intrafamiliar (denuncias)**. Nivel municipal, serie anual. Unidad por 100.000 hab.. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente Policía Nacional · datos.gov.co vuyt-mqpw.
- **Cultivos de coca**. Nivel municipal, serie anual. Unidad hectáreas detectadas. Dimensión Economías ilícitas y vulnerabilidad. Sentido más es peor. Fuente MinJusticia/UNODC-SIMCI · datos.gov.co acs4-3wgp.
- **Coca sobre el área municipal**. Nivel municipal, serie anual. Unidad % del territorio. Dimensión Economías ilícitas y vulnerabilidad. Sentido más es peor. Fuente SIMCI y área oficial MGN-DANE.
- **Cobertura neta en educación**. Nivel municipal, serie anual. Unidad % de la población de 5 a 16 años. Dimensión Desarrollo social y demografía. Sentido más es mejor. Fuente MinEducación · datos.gov.co nudc-7mev.
- **Deserción escolar intraanual**. Nivel municipal, serie anual. Unidad % de matriculados. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente MinEducación · datos.gov.co nudc-7mev.
- **Partos institucionales**. Nivel municipal, serie anual. Unidad % de nacidos vivos. Dimensión Desarrollo social y demografía. Sentido más es mejor. Fuente MinSalud · datos.gov.co 4e4i-ua65.
- **Dependencia de transferencias**. Nivel municipal, serie anual. Unidad % de los ingresos totales. Dimensión Gestión y finanzas públicas. Sentido más es peor. Fuente DNP · Índice de Desempeño Fiscal.
- **Generación de recursos propios**. Nivel municipal, serie anual. Unidad % de ingresos corrientes (tributarios). Dimensión Gestión y finanzas públicas. Sentido más es mejor. Fuente DNP · Índice de Desempeño Fiscal.
- **Magnitud de la inversión**. Nivel municipal, serie anual. Unidad % del gasto total. Dimensión Gestión y finanzas públicas. Sentido más es mejor. Fuente DNP · Índice de Desempeño Fiscal.
- **Índice de Desempeño Fiscal**. Nivel municipal, serie anual. Unidad puntaje (0 a 100). Dimensión Gestión y finanzas públicas. Sentido más es mejor. Fuente DNP · IDF (metodología 2000-2022).
- **Medición del Desempeño Municipal**. Nivel municipal, serie anual. Unidad puntaje (0 a 100). Dimensión Gestión y finanzas públicas. Sentido más es mejor. Fuente DNP · datos.gov.co nkjx-rsq7.
- **Población**. Nivel municipal, serie anual. Unidad habitantes. Dimensión Desarrollo social y demografía. Sentido neutro. Fuente DANE · Proyecciones municipales CNPV 2018.
- **PIB de Nariño (real)**. Nivel departamental, serie anual. Unidad miles de millones COP de 2015. Dimensión Cuentas económicas y valor agregado. Sentido más es mejor. Fuente DANE · PIB departamental base 2015 (2025pr).
- **Crecimiento real del PIB**. Nivel departamental, serie anual. Unidad % anual. Dimensión Cuentas económicas y valor agregado. Sentido más es mejor. Fuente DANE · PIB departamental.
- **PIB per cápita real**. Nivel departamental, serie anual. Unidad millones COP de 2015. Dimensión Cuentas económicas y valor agregado. Sentido más es mejor. Fuente DANE · PIB y proyecciones de población.
- **Tasa de desempleo (Pasto A.M.)**. Nivel departamental, serie anual. Unidad % de la fuerza de trabajo. Dimensión Mercado de trabajo. Sentido más es peor. Fuente DANE · GEIH, 23 ciudades.
- **Tasa global de participación (Pasto A.M.)**. Nivel departamental, serie anual. Unidad % de la PET. Dimensión Mercado de trabajo. Sentido más es mejor. Fuente DANE · GEIH.
- **Tasa de ocupación (Pasto A.M.)**. Nivel departamental, serie anual. Unidad % de la PET. Dimensión Mercado de trabajo. Sentido más es mejor. Fuente DANE · GEIH.
- **Informalidad laboral (Pasto A.M.)**. Nivel departamental, serie anual. Unidad % de ocupados. Dimensión Mercado de trabajo. Sentido más es peor. Fuente DANE · GEIH-EISS.
- **Inflación anual (IPC nacional)**. Nivel departamental, serie anual. Unidad % dic-dic. Dimensión Variables monetarias y costo de vida. Sentido más es peor. Fuente DANE · IPC base 2018 (serie de empalme).
- **Pobreza monetaria**. Nivel departamental, serie anual. Unidad % de personas. Dimensión Distribución del ingreso y equidad. Sentido más es peor. Fuente DANE · Pobreza monetaria departamental.
- **Pobreza monetaria extrema**. Nivel departamental, serie anual. Unidad % de personas. Dimensión Distribución del ingreso y equidad. Sentido más es peor. Fuente DANE · Pobreza monetaria departamental.
- **Coeficiente de Gini**. Nivel departamental, serie anual. Unidad índice (0 a 1). Dimensión Distribución del ingreso y equidad. Sentido más es peor. Fuente DANE · Pobreza monetaria departamental.
- **IPM departamental**. Nivel departamental, serie anual. Unidad % de personas. Dimensión Desarrollo social y demografía. Sentido más es peor. Fuente DANE · IPM departamental (ECV).
- **Tasa de homicidios de Nariño**. Nivel departamental, serie anual. Unidad por 100.000 hab.. Dimensión Seguridad ciudadana y orden público. Sentido más es peor. Fuente MinDefensa · m8fd-ahd9 y DANE.
- **Secuestros en Nariño**. Nivel departamental, serie anual. Unidad casos. Dimensión Seguridad ciudadana y orden público. Sentido más es peor. Fuente MinDefensa · d7zw-hpf4.
- **Cultivos de coca en Nariño**. Nivel departamental, serie anual. Unidad hectáreas. Dimensión Economías ilícitas y vulnerabilidad. Sentido más es peor. Fuente UNODC-SIMCI · acs4-3wgp.
- **Cobertura neta (promedio ponderado)**. Nivel departamental, serie anual. Unidad %. Dimensión Desarrollo social y demografía. Sentido más es mejor. Fuente MinEducación · nudc-7mev.
- **IDF mediano municipal**. Nivel departamental, serie anual. Unidad puntaje (0 a 100). Dimensión Gestión y finanzas públicas. Sentido más es mejor. Fuente DNP · IDF.
- **Dependencia de transferencias (mediana)**. Nivel departamental, serie anual. Unidad % de ingresos. Dimensión Gestión y finanzas públicas. Sentido más es peor. Fuente DNP · IDF.
- **Inversión pagada en proyectos (MapaInversiones)**. Nivel departamental, serie anual. Unidad miles de millones COP. Dimensión Gestión y finanzas públicas. Sentido más es mejor. Fuente DNP · datos.gov.co wc86-9j4a.
- **Inversión en proyectos de CTeI**. Nivel departamental, serie anual. Unidad miles de millones COP. Dimensión Ciencia, tecnología e innovación. Sentido más es mejor. Fuente DNP · MapaInversiones, sector CTeI.

## Datos, fuentes y calidad
Trazabilidad de fuentes

Las series de datos.gov.co se consultan en vivo cada vez que se abre el observatorio. Si un servidor no responde, o si la entidad publica sus datos solo en archivos, se usa una copia oficial guardada el 27/10/2026 con las mismas cifras de la fuente.

| Serie | Entidad | Estado | Origen |
| --- | --- | --- | --- |
| Población municipal (proyecciones 2005-2017 y 2018-2042, CNPV 2018) | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-p…](https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion) |
| IPM municipal y privaciones, Censo Nacional de Población y Vivienda 2018 | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-cond…](https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-y-desigualdad/medida-de-pobreza-multidimensional-de-fuente-censal) |
| Valor agregado por municipio 2011-2024p y por grandes actividades | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/cuentas-nacion…](https://www.dane.gov.co/index.php/estadisticas-por-tema/cuentas-nacionales/cuentas-nacionales-departamentales) |
| PIB departamental de Nariño por ramas 2005-2025pr (base 2015) | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/cuentas-nacion…](https://www.dane.gov.co/index.php/estadisticas-por-tema/cuentas-nacionales/cuentas-nacionales-departamentales) |
| Mercado laboral GEIH: TD, TGP y TO de Pasto A.M. 2007-2025 | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/mercado-labora…](https://www.dane.gov.co/index.php/estadisticas-por-tema/mercado-laboral/empleo-y-desempleo) |
| Informalidad laboral GEIH-EISS, Pasto A.M. 2021-2025 | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/mercado-labora…](https://www.dane.gov.co/index.php/estadisticas-por-tema/mercado-laboral/empleo-informal-y-seguridad-social) |
| IPC nacional, variación anual diciembre-diciembre | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-cost…](https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-precios-al-consumidor-ipc) |
| Pobreza monetaria, extrema y Gini de Nariño 2021-2025 | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-cond…](https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-monetaria) |
| IPM departamental de Nariño 2018-2025 (ECV) | DANE | Copia oficial del 27/10/2026 | [https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-cond…](https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-multidimensional) |
| Homicidios por municipio (víctimas) | MinDefensa / Policía | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/m8fd-ahd9.json> |
| Secuestros por municipio | MinDefensa | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/d7zw-hpf4.json> |
| Violencia intrafamiliar por municipio (denuncias) | Policía Nacional | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/vuyt-mqpw.json> |
| Detección de cultivos de coca por municipio 2001-2024 | MinJusticia / UNODC-SIMCI | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/acs4-3wgp.json> |
| Cobertura neta y deserción por municipio 2011-2024 | MinEducación | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/nudc-7mev.json> |
| Partos institucionales por municipio 2005-2020 | MinSalud | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/4e4i-ua65.json> |
| Medición del Desempeño Municipal 2016-2020 | DNP | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/nkjx-rsq7.json> |
| Índice de Desempeño Fiscal municipal 2005-2022 | DNP | Copia oficial del 27/10/2026 | [https://www.dnp.gov.co/LaEntidad\_/subdireccion-general-descentralizaci…](https://www.dnp.gov.co/LaEntidad_/subdireccion-general-descentralizacion-desarrollo-territorial/direccion-descentralizacion-fortalecimiento-fiscal/Paginas/informacion-fiscal-y-financiera.aspx) |
| Inversión pagada en proyectos y sector CTeI (MapaInversiones) | DNP | Copia oficial del 27/10/2026 | <https://www.datos.gov.co/resource/wc86-9j4a.json> |
| Índice Departamental de Competitividad (puntaje y puesto) | Consejo Privado de Competitividad | Copia oficial del 27/10/2026 | <https://compite.com.co/indice-departamental-de-competitividad/> |
| Límites municipales MGN 2018 (64 polígonos de Nariño) | DANE (MGN) | Actualizado en vivo el 28/11/2026 | [https://raw.githubusercontent.com/caticoa3/colombia\_mapa/master/co\_201…](https://raw.githubusercontent.com/caticoa3/colombia_mapa/master/co_2018_MGN_MPIO_POLITICO.geojson) |

**Lista de fuentes oficiales con su enlace**

- Población municipal (proyecciones 2005-2017 y 2018-2042, CNPV 2018). Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion
- IPM municipal y privaciones, Censo Nacional de Población y Vivienda 2018. Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-y-desigualdad/medida-de-pobreza-multidimensional-de-fuente-censal
- Valor agregado por municipio 2011-2024p y por grandes actividades. Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/cuentas-nacionales/cuentas-nacionales-departamentales
- PIB departamental de Nariño por ramas 2005-2025pr (base 2015). Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/cuentas-nacionales/cuentas-nacionales-departamentales
- Mercado laboral GEIH: TD, TGP y TO de Pasto A.M. 2007-2025. Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/mercado-laboral/empleo-y-desempleo
- Informalidad laboral GEIH-EISS, Pasto A.M. 2021-2025. Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/mercado-laboral/empleo-informal-y-seguridad-social
- IPC nacional, variación anual diciembre-diciembre. Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/precios-y-costos/indice-de-precios-al-consumidor-ipc
- Pobreza monetaria, extrema y Gini de Nariño 2021-2025. Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-monetaria
- IPM departamental de Nariño 2018-2025 (ECV). Entidad DANE. Enlace https://www.dane.gov.co/index.php/estadisticas-por-tema/pobreza-y-condiciones-de-vida/pobreza-multidimensional
- Homicidios por municipio (víctimas). Entidad MinDefensa / Policía. Enlace https://www.datos.gov.co/resource/m8fd-ahd9.json
- Secuestros por municipio. Entidad MinDefensa. Enlace https://www.datos.gov.co/resource/d7zw-hpf4.json
- Violencia intrafamiliar por municipio (denuncias). Entidad Policía Nacional. Enlace https://www.datos.gov.co/resource/vuyt-mqpw.json
- Detección de cultivos de coca por municipio 2001-2024. Entidad MinJusticia / UNODC-SIMCI. Enlace https://www.datos.gov.co/resource/acs4-3wgp.json
- Cobertura neta y deserción por municipio 2011-2024. Entidad MinEducación. Enlace https://www.datos.gov.co/resource/nudc-7mev.json
- Partos institucionales por municipio 2005-2020. Entidad MinSalud. Enlace https://www.datos.gov.co/resource/4e4i-ua65.json
- Medición del Desempeño Municipal 2016-2020. Entidad DNP. Enlace https://www.datos.gov.co/resource/nkjx-rsq7.json
- Índice de Desempeño Fiscal municipal 2005-2022. Entidad DNP. Enlace https://www.dnp.gov.co/LaEntidad_/subdireccion-general-descentralizacion-desarrollo-territorial/direccion-descentralizacion-fortalecimiento-fiscal/Paginas/informacion-fiscal-y-financiera.aspx
- Inversión pagada en proyectos y sector CTeI (MapaInversiones). Entidad DNP. Enlace https://www.datos.gov.co/resource/wc86-9j4a.json
- Índice Departamental de Competitividad (puntaje y puesto). Entidad Consejo Privado de Competitividad. Enlace https://compite.com.co/indice-departamental-de-competitividad/
- Límites municipales MGN 2018 (64 polígonos de Nariño). Entidad DANE (MGN). Enlace https://raw.githubusercontent.com/caticoa3/colombia_mapa/master/co_2018_MGN_MPIO_POLITICO.geojson

**Bitácora de auditoría de datos.** Revisión automática de calidad que el observatorio ejecuta al iniciar.

Bitácora de auditoría de datos

Revisión automática de calidad ejecutada al iniciar: rupturas, valores imposibles, coberturas e imputaciones.

| Tipo | Tema | Hallazgo | Tratamiento |
| --- | --- | --- | --- |
| corrección | **Cobertura temporal · VIF** | El registro de 2010 está incompleto (inicio del sistema de reporte). | La serie se analiza desde 2011. |
| corrección | **Cobertura temporal · seguridad** | El año 2026 está en curso. | Se excluye para no sesgar tasas anuales. |
| corrección | **Ruptura metodológica · recursos propios (DNP)** | Antes de 2010 el indicador se expresa sobre ingresos totales y desde 2010 sobre ingresos corrientes (salto de nivel). | Se usa solo 2010-2022 para no mezclar definiciones. |
| corrección | **Calidad · magnitud de la inversión (DNP)** | 2 registros con valor 0 %, incompatible con la ejecución presupuestal municipal. | Se tratan como faltantes y se imputan si son huecos interiores. |
| info | **Interpretación · cobertura neta (MEN)** | 67 observaciones superan 100 % por matrícula de estudiantes de otros municipios. | Se conservan (es el dato oficial) y se advierte en la interpretación. |
| info | **Ruptura de denominador · educación** | Desde 2018 el MEN calcula coberturas con proyecciones del CNPV 2018. | Se documenta; las comparaciones 2017-2018 deben leerse con cautela. |
| corrección | **Calidad · cobertura neta** | Año 2014: 59% de los municipios se aparta más de 8 unidades del promedio de 2013 y 2015 (puntaje de ruptura 4.0). | Se trata como dato atípico de fuente y se reemplaza por interpolación PCHIP (marcada como imputación). |
| imputación | **Imputación técnica · Cobertura neta en educación** | 63 celdas municipio-año eran huecos interiores. | Interpoladas con PCHIP (monótona, sin extrapolación); quedan marcadas en las tablas. |
| imputación | **Imputación técnica · Deserción escolar intraanual** | 3 celdas municipio-año eran huecos interiores. | Interpoladas con PCHIP (monótona, sin extrapolación); quedan marcadas en las tablas. |
| imputación | **Imputación técnica · Partos institucionales** | 10 celdas municipio-año eran huecos interiores. | Interpoladas con PCHIP (monótona, sin extrapolación); quedan marcadas en las tablas. |
| imputación | **Imputación técnica · Magnitud de la inversión** | 2 celdas municipio-año eran huecos interiores. | Interpoladas con PCHIP (monótona, sin extrapolación); quedan marcadas en las tablas. |
| info | **Corte censal · IPM municipal** | El DANE publica IPM municipal solo para el Censo 2018; no existe serie anual oficial por municipio. | Se usa como corte transversal (no se anualiza: hacerlo sería fabricar datos). La serie anual es la departamental (ECV 2018-2025). |
| info | **Cobertura · inflación** | No hay serie anual descargable del IPC de Pasto en los anexos vigentes del DANE. | Se usa el IPC nacional y se rotula como tal. |
| info | **Cobertura · mercado laboral** | La GEIH publica tasas anuales robustas para Pasto A.M., no para el agregado de Nariño en la serie larga. | Se reporta Pasto A.M. como referente urbano del departamento. |

La imputación técnica usa interpolación PCHIP (monótona) solo en huecos interiores de series anuales. Nunca se extrapolan datos ni se anualizan los cortes censales, y las celdas imputadas quedan marcadas en las tablas.

## Cifras departamentales de Nariño por año

### Serie departamental de PIB de Nariño (real)
PIB de Nariño (real) en Nariño, en miles de millones COP de 2015, fuente DANE · PIB departamental base 2015 (2025pr). 2010 $ 9.259; 2011 $ 9.828; 2012 $ 10.376; 2013 $ 11.037; 2014 $ 11.569; 2015 $ 12.230; 2016 $ 12.760; 2017 $ 12.441; 2018 $ 12.643; 2019 $ 13.064; 2020 $ 12.515; 2021 $ 13.745; 2022 $ 14.344; 2023 $ 14.348; 2024 $ 14.628; 2025 $ 15.016.

### Serie departamental de Crecimiento real del PIB
Crecimiento real del PIB en Nariño, en % anual, fuente DANE · PIB departamental. 2010 0,2 %; 2011 6,1 %; 2012 5,6 %; 2013 6,4 %; 2014 4,8 %; 2015 5,7 %; 2016 4,3 %; 2017 -2,5 %; 2018 1,6 %; 2019 3,3 %; 2020 -4,2 %; 2021 9,8 %; 2022 4,4 %; 2023 0,0 %; 2024 1,9 %; 2025 2,7 %.

### Serie departamental de PIB per cápita real
PIB per cápita real en Nariño, en millones COP de 2015, fuente DANE · PIB y proyecciones de población. 2010 $ 5,90; 2011 $ 6,23; 2012 $ 6,54; 2013 $ 6,92; 2014 $ 7,22; 2015 $ 7,60; 2016 $ 7,90; 2017 $ 7,67; 2018 $ 7,75; 2019 $ 7,94; 2020 $ 7,53; 2021 $ 8,21; 2022 $ 8,52; 2023 $ 8,47; 2024 $ 8,58; 2025 $ 8,76.

### Serie departamental de Tasa de desempleo (Pasto A.M.)
Tasa de desempleo (Pasto A.M.) en Nariño, en % de la fuerza de trabajo, fuente DANE · GEIH, 23 ciudades. 2010 16,0 %; 2011 13,4 %; 2012 12,5 %; 2013 10,8 %; 2014 10,6 %; 2015 10,0 %; 2016 9,4 %; 2017 9,7 %; 2018 8,9 %; 2019 10,8 %; 2020 17,6 %; 2021 13,4 %; 2022 11,7 %; 2023 10,6 %; 2024 11,0 %; 2025 9,3 %.

### Serie departamental de Tasa global de participación (Pasto A.M.)
Tasa global de participación (Pasto A.M.) en Nariño, en % de la PET, fuente DANE · GEIH. 2010 69,6 %; 2011 69,4 %; 2012 69,5 %; 2013 69,4 %; 2014 69,3 %; 2015 68,1 %; 2016 69,3 %; 2017 68,5 %; 2018 63,7 %; 2019 64,5 %; 2020 61,5 %; 2021 63,9 %; 2022 67,0 %; 2023 69,2 %; 2024 69,5 %; 2025 69,3 %.

### Serie departamental de Tasa de ocupación (Pasto A.M.)
Tasa de ocupación (Pasto A.M.) en Nariño, en % de la PET, fuente DANE · GEIH. 2010 58,4 %; 2011 60,1 %; 2012 60,8 %; 2013 61,9 %; 2014 62,0 %; 2015 61,3 %; 2016 62,7 %; 2017 61,8 %; 2018 58,0 %; 2019 57,5 %; 2020 50,7 %; 2021 55,3 %; 2022 59,1 %; 2023 61,9 %; 2024 61,9 %; 2025 62,9 %.

### Serie departamental de Informalidad laboral (Pasto A.M.)
Informalidad laboral (Pasto A.M.) en Nariño, en % de ocupados, fuente DANE · GEIH-EISS. 2021 54,7 %; 2022 55,4 %; 2023 54,7 %; 2024 54,2 %; 2025 56,5 %.

### Serie departamental de Inflación anual (IPC nacional)
Inflación anual (IPC nacional) en Nariño, en % dic-dic, fuente DANE · IPC base 2018 (serie de empalme). 2010 3,16 %; 2011 3,73 %; 2012 2,44 %; 2013 1,93 %; 2014 3,66 %; 2015 6,77 %; 2016 5,75 %; 2017 4,09 %; 2018 3,18 %; 2019 3,80 %; 2020 1,62 %; 2021 5,62 %; 2022 13,12 %; 2023 9,28 %; 2024 5,20 %; 2025 5,10 %.

### Serie departamental de Pobreza monetaria
Pobreza monetaria en Nariño, en % de personas, fuente DANE · Pobreza monetaria departamental. 2021 41,8 %; 2022 40,8 %; 2023 38,8 %; 2024 39,2 %; 2025 33,4 %.

### Serie departamental de Pobreza monetaria extrema
Pobreza monetaria extrema en Nariño, en % de personas, fuente DANE · Pobreza monetaria departamental. 2021 11,4 %; 2022 13,0 %; 2023 12,3 %; 2024 15,3 %; 2025 10,1 %.

### Serie departamental de Coeficiente de Gini
Coeficiente de Gini en Nariño, en índice (0 a 1), fuente DANE · Pobreza monetaria departamental. 2021 0,514; 2022 0,496; 2023 0,507; 2024 0,512; 2025 0,486.

### Serie departamental de IPM departamental
IPM departamental en Nariño, en % de personas, fuente DANE · IPM departamental (ECV). 2018 33,1 %; 2019 23,2 %; 2020 27,3 %; 2021 22,1 %; 2022 17,6 %; 2023 16,6 %; 2024 18,1 %; 2025 13,2 %.

### Serie departamental de Tasa de homicidios de Nariño
Tasa de homicidios de Nariño en Nariño, en por 100.000 hab., fuente MinDefensa · m8fd-ahd9 y DANE. 2010 38,5; 2011 36,6; 2012 41,1; 2013 36,1; 2014 29,7; 2015 27,4; 2016 27,2; 2017 32,9; 2018 38,7; 2019 34,7; 2020 34,0; 2021 34,0; 2022 31,6; 2023 26,3; 2024 21,0; 2025 17,4.

### Serie departamental de Secuestros en Nariño
Secuestros en Nariño en Nariño, en casos, fuente MinDefensa · d7zw-hpf4. 2010 18; 2011 32; 2012 20; 2013 6; 2014 11; 2015 8; 2016 8; 2017 13; 2018 13; 2019 6; 2020 9; 2021 4; 2022 13; 2023 30; 2024 30; 2025 26.

### Serie departamental de Cultivos de coca en Nariño
Cultivos de coca en Nariño en Nariño, en hectáreas, fuente UNODC-SIMCI · acs4-3wgp. 2010 15.951 ha; 2011 17.231 ha; 2012 10.733 ha; 2013 13.177 ha; 2014 17.285 ha; 2015 29.755 ha; 2016 42.627 ha; 2017 45.735 ha; 2018 41.903 ha; 2019 36.964 ha; 2020 30.751 ha; 2021 56.516 ha; 2022 59.746 ha; 2023 64.990 ha; 2024 74.548 ha.

### Serie departamental de Cobertura neta (promedio ponderado)
Cobertura neta (promedio ponderado) en Nariño, en %, fuente MinEducación · nudc-7mev. 2011 84,1 %; 2012 81,9 %; 2013 80,9 %; 2014 79,7 %; 2015 78,3 %; 2016 75,4 %; 2017 74,7 %; 2018 87,0 %; 2019 86,6 %; 2020 86,9 %; 2021 86,2 %; 2022 82,8 %; 2023 80,6 %; 2024 78,5 %.

### Serie departamental de IDF mediano municipal
IDF mediano municipal en Nariño, en puntaje (0 a 100), fuente DNP · IDF. 2010 62,8; 2011 62,5; 2012 61,4; 2013 63,1; 2014 65,7; 2015 67,6; 2016 63,7; 2017 64,1; 2018 65,7; 2019 65,1; 2020 63,5; 2021 65,8; 2022 67,6.

### Serie departamental de Dependencia de transferencias (mediana)
Dependencia de transferencias (mediana) en Nariño, en % de ingresos, fuente DNP · IDF. 2010 88,8 %; 2011 88,0 %; 2012 90,6 %; 2013 89,2 %; 2014 87,1 %; 2015 83,0 %; 2016 84,7 %; 2017 82,3 %; 2018 83,3 %; 2019 88,3 %; 2020 90,8 %; 2021 86,4 %; 2022 84,5 %.

### Serie departamental de Inversión pagada en proyectos (MapaInversiones)
Inversión pagada en proyectos (MapaInversiones) en Nariño, en miles de millones COP, fuente DNP · datos.gov.co wc86-9j4a. 2010 $ 525; 2011 $ 631; 2012 $ 999; 2013 $ 1.642; 2014 $ 1.371; 2015 $ 1.631; 2016 $ 1.132; 2017 $ 1.320; 2018 $ 1.096; 2019 $ 2.022; 2020 $ 1.741; 2021 $ 2.775; 2022 $ 3.764; 2023 $ 3.846; 2024 $ 1.171; 2025 $ 2.063.

### Serie departamental de Inversión en proyectos de CTeI
Inversión en proyectos de CTeI en Nariño, en miles de millones COP, fuente DNP · MapaInversiones, sector CTeI. 2010 $ 0,7; 2011 $ 1,1; 2012 $ 7,0; 2013 $ 85,4; 2014 $ 3,9; 2015 $ 5,7; 2016 $ 2,0; 2017 $ 37,0; 2018 $ 0,2; 2019 $ 76,5; 2020 $ 2,4; 2021 $ 66,9; 2022 $ 3,6; 2023 $ 2,2; 2024 $ 16,9; 2025 $ 2,3.

## Subregiones, zonas y municipios de Nariño
Nariño tiene 64 municipios en 13 subregiones. Para algunos gráficos el observatorio agrupa los municipios en seis zonas. Capital (Pasto), Zona andina, Frontera sur (Exprovincia de Obando), Cordillera, Piedemonte costero (Pie de Monte Costero) y Litoral Pacífico (Sanquianga, Pacífico Sur y Telembí).
- **Subregión Centro** (6 municipios). Chachagüí (código DIVIPOLA 52240), La Florida (código DIVIPOLA 52381), Nariño (código DIVIPOLA 52480), Pasto (código DIVIPOLA 52001), Tangua (código DIVIPOLA 52788), Yacuanquer (código DIVIPOLA 52885).
- **Subregión Exprovincia de Obando** (13 municipios). Aldana (código DIVIPOLA 52022), Contadero (código DIVIPOLA 52210), Cuaspud (código DIVIPOLA 52224), Cumbal (código DIVIPOLA 52227), Córdoba (código DIVIPOLA 52215), Funes (código DIVIPOLA 52287), Guachucal (código DIVIPOLA 52317), Gualmatán (código DIVIPOLA 52323), Iles (código DIVIPOLA 52352), Ipiales (código DIVIPOLA 52356), Potosí (código DIVIPOLA 52560), Puerres (código DIVIPOLA 52573), Pupiales (código DIVIPOLA 52585).
- **Subregión Sabana** (5 municipios). Guaitarilla (código DIVIPOLA 52320), Imués (código DIVIPOLA 52354), Ospina (código DIVIPOLA 52506), Sapuyes (código DIVIPOLA 52720), Túquerres (código DIVIPOLA 52838).
- **Subregión Abades** (3 municipios). Providencia (código DIVIPOLA 52565), Samaniego (código DIVIPOLA 52678), Santacruz (código DIVIPOLA 52699).
- **Subregión Occidente** (4 municipios). Ancuya (código DIVIPOLA 52036), Consacá (código DIVIPOLA 52207), Linares (código DIVIPOLA 52411), Sandoná (código DIVIPOLA 52683).
- **Subregión Cordillera** (5 municipios). Cumbitara (código DIVIPOLA 52233), El Rosario (código DIVIPOLA 52256), Leiva (código DIVIPOLA 52405), Policarpa (código DIVIPOLA 52540), Taminango (código DIVIPOLA 52786).
- **Subregión Juanambú** (5 municipios). Arboleda (código DIVIPOLA 52051), Buesaco (código DIVIPOLA 52110), La Unión (código DIVIPOLA 52399), San Lorenzo (código DIVIPOLA 52687), San Pedro de Cartago (código DIVIPOLA 52694).
- **Subregión Río Mayo** (7 municipios). Albán (código DIVIPOLA 52019), Belén (código DIVIPOLA 52083), Colón (código DIVIPOLA 52203), El Tablón de Gómez (código DIVIPOLA 52258), La Cruz (código DIVIPOLA 52378), San Bernardo (código DIVIPOLA 52685), San Pablo (código DIVIPOLA 52693).
- **Subregión Guambuyaco** (4 municipios). El Peñol (código DIVIPOLA 52254), El Tambo (código DIVIPOLA 52260), La Llanada (código DIVIPOLA 52385), Los Andes (código DIVIPOLA 52418).
- **Subregión Pie de Monte Costero** (2 municipios). Mallama (código DIVIPOLA 52435), Ricaurte (código DIVIPOLA 52612).
- **Subregión Sanquianga** (5 municipios). El Charco (código DIVIPOLA 52250), La Tola (código DIVIPOLA 52390), Mosquera (código DIVIPOLA 52473), Olaya Herrera (código DIVIPOLA 52490), Santa Bárbara (código DIVIPOLA 52696).
- **Subregión Pacífico Sur** (2 municipios). Francisco Pizarro (código DIVIPOLA 52520), Tumaco (código DIVIPOLA 52835).
- **Subregión Telembí** (3 municipios). Barbacoas (código DIVIPOLA 52079), Magüí (código DIVIPOLA 52427), Roberto Payán (código DIVIPOLA 52621).

## Municipios con valores más altos y más bajos
Rankings con el último año disponible de cada indicador para los 64 municipios.

### Ranking de municipios por pobreza multidimensional (IPM) (censo 2018)
Municipios con pobreza multidimensional (IPM) más alto. Magüí 85,3 %, Roberto Payán 81,0 %, Barbacoas 76,1 %, El Charco 75,9 %, Olaya Herrera 75,9 %, Santa Bárbara 75,1 %, La Tola 73,9 %, Ricaurte 71,9 %. Municipios con pobreza multidimensional (IPM) más bajo. Pasto 16,3 %, Ancuya 22,2 %, Ipiales 23,4 %, Potosí 27,5 %, La Cruz 27,8 %, Cumbal 28,6 %, Ospina 28,9 %, Sandoná 28,9 %.

### Ranking de municipios por IPM rural (centros poblados y rural disperso) (censo 2018)
Municipios con IPM rural (centros poblados y rural disperso) más alto. Magüí 91,2 %, El Charco 85,2 %, Roberto Payán 85,0 %, Barbacoas 83,3 %, Olaya Herrera 80,3 %, La Tola 80,2 %, Ricaurte 76,3 %, Santa Bárbara 76,2 %. Municipios con IPM rural (centros poblados y rural disperso) más bajo. Ancuya 26,0 %, Pasto 30,1 %, Potosí 31,0 %, Cumbal 31,9 %, Aldana 32,2 %, Guachucal 33,0 %, Ospina 33,1 %, Sandoná 35,7 %.

### Ranking de municipios por sin acceso a fuente de agua mejorada (censo 2018)
Municipios con sin acceso a fuente de agua mejorada más alto. La Tola 98,4 %, Mosquera 96,3 %, Magüí 95,9 %, Santa Bárbara 90,9 %, Olaya Herrera 90,4 %, Barbacoas 87,7 %, Roberto Payán 86,7 %, El Charco 79,7 %. Municipios con sin acceso a fuente de agua mejorada más bajo. Potosí 0,7 %, Sandoná 1,3 %, Pasto 1,5 %, La Cruz 1,5 %, Ancuya 1,8 %, Gualmatán 2,7 %, Guaitarilla 3,3 %, Ospina 3,5 %.

### Ranking de municipios por trabajo informal (privación IPM) (censo 2018)
Municipios con trabajo informal (privación IPM) más alto. Magüí 98,6 %, Roberto Payán 97,9 %, La Tola 97,0 %, Olaya Herrera 96,9 %, Santa Bárbara 95,9 %, El Charco 95,7 %, Santacruz 95,7 %, Barbacoas 95,4 %. Municipios con trabajo informal (privación IPM) más bajo. Pasto 81,8 %, Yacuanquer 88,3 %, Chachagüí 89,1 %, Tangua 89,5 %, Ancuya 89,6 %, Ipiales 89,8 %, Aldana 89,9 %, Nariño 90,1 %.

### Ranking de municipios por valor agregado per cápita (real) (2024)
Municipios con valor agregado per cápita (real) más alto. Potosí $ 21,03, Albán $ 17,51, Pasto $ 12,48, Chachagüí $ 9,81, Ipiales $ 9,70, Guaitarilla $ 9,53, Yacuanquer $ 9,38, Colón $ 9,18. Municipios con valor agregado per cápita (real) más bajo. Magüí $ 2,29, Francisco Pizarro $ 2,83, Mosquera $ 3,00, La Tola $ 3,28, Olaya Herrera $ 3,49, Cumbal $ 3,69, Barbacoas $ 4,16, Santacruz $ 4,32.

### Ranking de municipios por tasa de homicidios (2025)
Municipios con tasa de homicidios más alto. Policarpa 131,7, Los Andes 73,3, Taminango 70,5, Ricaurte 69,5, El Rosario 69,4, El Peñol 50,7, Linares 48,8, Samaniego 47,6. Municipios con tasa de homicidios más bajo. Tangua 0,0, Sapuyes 0,0, Sandoná 0,0, San Bernardo 0,0, Roberto Payán 0,0, Nariño 0,0, Francisco Pizarro 0,0, Ospina 0,0.

### Ranking de municipios por violencia intrafamiliar (denuncias) (2025)
Municipios con violencia intrafamiliar (denuncias) más alto. Pasto 492,4, La Llanada 304,2, Ipiales 264,4, Contadero 251,5, Chachagüí 230,7, Potosí 192,4, Nariño 176,2, Mallama 168,0. Municipios con violencia intrafamiliar (denuncias) más bajo. Santa Bárbara 0,0, La Tola 0,0, Magüí 7,0, Olaya Herrera 7,4, Francisco Pizarro 12,6, Mosquera 16,6, Linares 19,5, El Rosario 23,1.

### Ranking de municipios por cultivos de coca (2024)
Municipios con cultivos de coca más alto. Tumaco 31.300 ha, El Charco 8.800 ha, Roberto Payán 5.950 ha, Olaya Herrera 5.361 ha, Barbacoas 4.662 ha, Magüí 4.443 ha, Ipiales 2.032 ha, Policarpa 1.692 ha. Municipios con cultivos de coca más bajo. Yacuanquer 0 ha, Túquerres 0 ha, Tangua 0 ha, Taminango 0 ha, Sapuyes 0 ha, San Lorenzo 0 ha, San Pablo 0 ha, San Pedro de Cartago 0 ha.

### Ranking de municipios por cobertura neta en educación (2024)
Municipios con cobertura neta en educación más alto. Policarpa 114,1 %, Cumbitara 112,3 %, Aldana 102,2 %, Potosí 100,6 %, Ipiales 99,8 %, Pasto 96,4 %, Pupiales 93,3 %, Gualmatán 90,6 %. Municipios con cobertura neta en educación más bajo. Magüí 29,4 %, El Rosario 42,2 %, Francisco Pizarro 42,4 %, Mosquera 51,5 %, Contadero 52,9 %, Consacá 54,3 %, Barbacoas 54,6 %, Santa Bárbara 55,2 %.

### Ranking de municipios por deserción escolar intraanual (2024)
Municipios con deserción escolar intraanual más alto. Barbacoas 4,81 %, Cumbitara 4,72 %, Tumaco 3,83 %, Leiva 3,73 %, Policarpa 3,66 %, Magüí 3,61 %, La Tola 3,60 %, Providencia 3,52 %. Municipios con deserción escolar intraanual más bajo. Guaitarilla 0,15 %, El Peñol 0,41 %, Imués 0,44 %, Sapuyes 0,60 %, Nariño 0,65 %, Guachucal 0,71 %, Ospina 0,73 %, Funes 0,73 %.

### Ranking de municipios por partos institucionales (2020)
Municipios con partos institucionales más alto. Belén 100,0 %, Ancuya 100,0 %, Cuaspud 100,0 %, Consacá 100,0 %, El Peñol 100,0 %, El Rosario 100,0 %, Imués 100,0 %, Iles 100,0 %. Municipios con partos institucionales más bajo. Yacuanquer 50,0 %, San Pedro de Cartago 50,0 %, Arboleda 50,0 %, Santacruz 57,1 %, Santa Bárbara 57,9 %, Ricaurte 58,4 %, El Charco 60,8 %, Barbacoas 65,5 %.

### Ranking de municipios por índice de Desempeño Fiscal (2022)
Municipios con índice de Desempeño Fiscal más alto. Imués 82,0, Ospina 78,6, Contadero 78,3, Pasto 76,0, La Unión 75,8, Policarpa 75,7, Iles 75,1, Taminango 73,5. Municipios con índice de Desempeño Fiscal más bajo. Mosquera 57,9, Albán 58,6, Guachucal 60,1, Aldana 60,8, San Pedro de Cartago 60,9, Belén 61,5, Arboleda 62,2, La Llanada 62,3.

### Ranking de municipios por dependencia de transferencias (2022)
Municipios con dependencia de transferencias más alto. Mosquera 92,6 %, Ricaurte 92,2 %, Cumbal 92,1 %, Sapuyes 91,8 %, La Tola 91,7 %, San Lorenzo 91,4 %, Mallama 91,4 %, El Tablón de Gómez 91,2 %. Municipios con dependencia de transferencias más bajo. Imués 42,2 %, Nariño 53,7 %, Ancuya 54,2 %, El Peñol 57,7 %, Contadero 63,0 %, Ospina 67,1 %, La Florida 67,4 %, Pasto 69,3 %.

### Ranking de municipios por población (2025)
Municipios con población más alto. Pasto 404.102, Tumaco 274.765, Ipiales 122.149, Barbacoas 64.392, Túquerres 47.314, Cumbal 40.971, La Unión 34.707, Samaniego 29.386. Municipios con población más bajo. Nariño 4.540, Providencia 5.571, Cumbitara 5.949, Belén 6.278, La Llanada 6.575, San Pedro de Cartago 6.820, Ospina 7.099, Sapuyes 7.374.

## Ficha de cada municipio
Valores del último año con dato. Entre paréntesis va el año de cada cifra. El IPM y sus privaciones son del censo 2018.

### Ficha del municipio de Albán
Datos de Albán. subregión Río Mayo; zona Zona andina; código DIVIPOLA 52019; población 9.627 (2025); valor agregado per cápita (real) $ 17,51 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 51,9 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 73,2 % (2024); deserción escolar intraanual 1,72 % (2024); partos institucionales 92,3 % (2020); índice de Desempeño Fiscal 58,6 (2022); medición del Desempeño Municipal 59,4 (2020); dependencia de transferencias 86,6 % (2022); generación de recursos propios 38,6 % (2022); magnitud de la inversión 88,1 % (2022); pobreza multidimensional (IPM) 44,2 % (2018); IPM rural (centros poblados y rural disperso) 52,6 % (2018); brecha urbano-rural del IPM 29,7 (2018); bajo logro educativo 69,1 % (2018); sin acceso a fuente de agua mejorada 23,5 % (2018); inadecuada eliminación de excretas 6,6 % (2018); sin aseguramiento en salud 7,6 % (2018); trabajo informal (privación IPM) 92,2 % (2018); analfabetismo 14,6 % (2018); peso de actividades primarias en el valor agregado 73,9 % (2024p).

### Ficha del municipio de Aldana
Datos de Aldana. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52022; población 7.802 (2025); valor agregado per cápita (real) $ 6,63 (2024); tasa de homicidios 25,6 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 89,7 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 102,2 % (2024); deserción escolar intraanual 1,32 % (2024); partos institucionales 100,0 % (2019); índice de Desempeño Fiscal 60,8 (2022); medición del Desempeño Municipal 34,3 (2020); dependencia de transferencias 90,2 % (2022); generación de recursos propios 34,5 % (2022); magnitud de la inversión 92,4 % (2022); pobreza multidimensional (IPM) 29,1 % (2018); IPM rural (centros poblados y rural disperso) 32,2 % (2018); brecha urbano-rural del IPM 13,9 (2018); bajo logro educativo 70,6 % (2018); sin acceso a fuente de agua mejorada 15,6 % (2018); inadecuada eliminación de excretas 26,7 % (2018); sin aseguramiento en salud 7,3 % (2018); trabajo informal (privación IPM) 89,9 % (2018); analfabetismo 10,3 % (2018); peso de actividades primarias en el valor agregado 23,2 % (2024p).

### Ficha del municipio de Ancuya
Datos de Ancuya. subregión Occidente; zona Zona andina; código DIVIPOLA 52036; población 8.813 (2025); valor agregado per cápita (real) $ 5,91 (2024); tasa de homicidios 11,3 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 147,5 (2025); cultivos de coca 39 ha (2024); cobertura neta en educación 71,4 % (2024); deserción escolar intraanual 1,05 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 65,7 (2022); medición del Desempeño Municipal 44,0 (2020); dependencia de transferencias 54,2 % (2022); generación de recursos propios 31,7 % (2022); magnitud de la inversión 95,8 % (2022); pobreza multidimensional (IPM) 22,2 % (2018); IPM rural (centros poblados y rural disperso) 26,0 % (2018); brecha urbano-rural del IPM 14,1 (2018); bajo logro educativo 69,2 % (2018); sin acceso a fuente de agua mejorada 1,8 % (2018); inadecuada eliminación de excretas 11,5 % (2018); sin aseguramiento en salud 6,6 % (2018); trabajo informal (privación IPM) 89,6 % (2018); analfabetismo 13,0 % (2018); peso de actividades primarias en el valor agregado 36,1 % (2024p).

### Ficha del municipio de Arboleda
Datos de Arboleda. subregión Juanambú; zona Zona andina; código DIVIPOLA 52051; población 9.147 (2025); valor agregado per cápita (real) $ 8,81 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 65,6 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 64,8 % (2024); deserción escolar intraanual 1,27 % (2024); partos institucionales 50,0 % (2020); índice de Desempeño Fiscal 62,2 (2022); medición del Desempeño Municipal 29,7 (2020); dependencia de transferencias 77,0 % (2022); generación de recursos propios 30,9 % (2022); magnitud de la inversión 91,5 % (2022); pobreza multidimensional (IPM) 54,3 % (2018); IPM rural (centros poblados y rural disperso) 58,2 % (2018); brecha urbano-rural del IPM 25,8 (2018); bajo logro educativo 75,8 % (2018); sin acceso a fuente de agua mejorada 30,3 % (2018); inadecuada eliminación de excretas 15,4 % (2018); sin aseguramiento en salud 14,8 % (2018); trabajo informal (privación IPM) 94,1 % (2018); analfabetismo 25,2 % (2018); peso de actividades primarias en el valor agregado 62,0 % (2024p).

### Ficha del municipio de Barbacoas
Datos de Barbacoas. subregión Telembí; zona Litoral Pacífico; código DIVIPOLA 52079; población 64.392 (2025); valor agregado per cápita (real) $ 4,16 (2024); tasa de homicidios 17,1 (2025); tasa de secuestros 7,76 (2025); violencia intrafamiliar (denuncias) 77,6 (2025); cultivos de coca 4.662 ha (2024); cobertura neta en educación 54,6 % (2024); deserción escolar intraanual 4,81 % (2024); partos institucionales 65,5 % (2020); índice de Desempeño Fiscal 66,4 (2022); medición del Desempeño Municipal 47,1 (2020); dependencia de transferencias 87,2 % (2022); generación de recursos propios 42,3 % (2022); magnitud de la inversión 94,7 % (2022); pobreza multidimensional (IPM) 76,1 % (2018); IPM rural (centros poblados y rural disperso) 83,3 % (2018); brecha urbano-rural del IPM 22,0 (2018); bajo logro educativo 78,3 % (2018); sin acceso a fuente de agua mejorada 87,7 % (2018); inadecuada eliminación de excretas 79,7 % (2018); sin aseguramiento en salud 21,5 % (2018); trabajo informal (privación IPM) 95,4 % (2018); analfabetismo 33,5 % (2018); peso de actividades primarias en el valor agregado 26,8 % (2024p).

### Ficha del municipio de Belén
Datos de Belén. subregión Río Mayo; zona Zona andina; código DIVIPOLA 52083; población 6.278 (2025); valor agregado per cápita (real) $ 5,87 (2024); tasa de homicidios 15,9 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 95,6 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 82,4 % (2024); deserción escolar intraanual 1,75 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 61,5 (2022); medición del Desempeño Municipal 47,0 (2020); dependencia de transferencias 88,3 % (2022); generación de recursos propios 41,9 % (2022); magnitud de la inversión 87,8 % (2022); pobreza multidimensional (IPM) 34,1 % (2018); IPM rural (centros poblados y rural disperso) 47,4 % (2018); brecha urbano-rural del IPM 24,8 (2018); bajo logro educativo 65,9 % (2018); sin acceso a fuente de agua mejorada 7,6 % (2018); inadecuada eliminación de excretas 7,5 % (2018); sin aseguramiento en salud 8,6 % (2018); trabajo informal (privación IPM) 93,6 % (2018); analfabetismo 13,9 % (2018); peso de actividades primarias en el valor agregado 12,0 % (2024p).

### Ficha del municipio de Buesaco
Datos de Buesaco. subregión Juanambú; zona Zona andina; código DIVIPOLA 52110; población 25.192 (2025); valor agregado per cápita (real) $ 6,12 (2024); tasa de homicidios 7,9 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 83,4 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 75,1 % (2024); deserción escolar intraanual 2,16 % (2024); partos institucionales 88,6 % (2020); índice de Desempeño Fiscal 68,0 (2022); medición del Desempeño Municipal 51,0 (2020); dependencia de transferencias 81,7 % (2022); generación de recursos propios 55,2 % (2022); magnitud de la inversión 94,1 % (2022); pobreza multidimensional (IPM) 39,2 % (2018); IPM rural (centros poblados y rural disperso) 46,0 % (2018); brecha urbano-rural del IPM 23,2 (2018); bajo logro educativo 77,8 % (2018); sin acceso a fuente de agua mejorada 26,4 % (2018); inadecuada eliminación de excretas 15,5 % (2018); sin aseguramiento en salud 8,6 % (2018); trabajo informal (privación IPM) 91,0 % (2018); analfabetismo 18,3 % (2018); peso de actividades primarias en el valor agregado 35,2 % (2024p).

### Ficha del municipio de Chachagüí
Datos de Chachagüí. subregión Centro; zona Zona andina; código DIVIPOLA 52240; población 16.474 (2025); valor agregado per cápita (real) $ 9,81 (2024); tasa de homicidios 6,1 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 230,7 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 80,0 % (2024); deserción escolar intraanual 2,55 % (2024); partos institucionales 88,9 % (2020); índice de Desempeño Fiscal 71,5 (2022); medición del Desempeño Municipal 65,1 (2020); dependencia de transferencias 70,9 % (2022); generación de recursos propios 61,5 % (2022); magnitud de la inversión 87,1 % (2022); pobreza multidimensional (IPM) 32,2 % (2018); IPM rural (centros poblados y rural disperso) 36,4 % (2018); brecha urbano-rural del IPM 12,2 (2018); bajo logro educativo 68,8 % (2018); sin acceso a fuente de agua mejorada 6,6 % (2018); inadecuada eliminación de excretas 4,1 % (2018); sin aseguramiento en salud 12,3 % (2018); trabajo informal (privación IPM) 89,1 % (2018); analfabetismo 18,2 % (2018); peso de actividades primarias en el valor agregado 39,9 % (2024p).

### Ficha del municipio de Colón
Datos de Colón. subregión Río Mayo; zona Zona andina; código DIVIPOLA 52203; población 8.510 (2025); valor agregado per cápita (real) $ 9,18 (2024); tasa de homicidios 23,5 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 23,5 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 75,6 % (2024); deserción escolar intraanual 3,38 % (2024); partos institucionales 83,3 % (2020); índice de Desempeño Fiscal 67,8 (2022); medición del Desempeño Municipal 53,2 (2020); dependencia de transferencias 81,6 % (2022); generación de recursos propios 47,3 % (2022); magnitud de la inversión 93,5 % (2022); pobreza multidimensional (IPM) 42,4 % (2018); IPM rural (centros poblados y rural disperso) 46,3 % (2018); brecha urbano-rural del IPM 31,8 (2018); bajo logro educativo 78,4 % (2018); sin acceso a fuente de agua mejorada 21,4 % (2018); inadecuada eliminación de excretas 11,8 % (2018); sin aseguramiento en salud 7,4 % (2018); trabajo informal (privación IPM) 93,4 % (2018); analfabetismo 23,1 % (2018); peso de actividades primarias en el valor agregado 62,8 % (2024p).

### Ficha del municipio de Consacá
Datos de Consacá. subregión Occidente; zona Zona andina; código DIVIPOLA 52207; población 15.347 (2025); valor agregado per cápita (real) $ 4,51 (2024); tasa de homicidios 39,1 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 52,1 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 54,3 % (2024); deserción escolar intraanual 3,29 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 65,2 (2022); medición del Desempeño Municipal 45,9 (2020); dependencia de transferencias 88,6 % (2022); generación de recursos propios 42,3 % (2022); magnitud de la inversión 91,7 % (2022); pobreza multidimensional (IPM) 34,9 % (2018); IPM rural (centros poblados y rural disperso) 37,9 % (2018); brecha urbano-rural del IPM 15,7 (2018); bajo logro educativo 73,7 % (2018); sin acceso a fuente de agua mejorada 5,5 % (2018); inadecuada eliminación de excretas 13,0 % (2018); sin aseguramiento en salud 8,8 % (2018); trabajo informal (privación IPM) 91,1 % (2018); analfabetismo 18,0 % (2018); peso de actividades primarias en el valor agregado 42,7 % (2024p).

### Ficha del municipio de Contadero
Datos de Contadero. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52210; población 7.554 (2025); valor agregado per cápita (real) $ 8,49 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 251,5 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 52,9 % (2024); deserción escolar intraanual 1,49 % (2024); partos institucionales 83,3 % (2020); índice de Desempeño Fiscal 78,3 (2022); medición del Desempeño Municipal 55,7 (2020); dependencia de transferencias 63,0 % (2022); generación de recursos propios 65,3 % (2022); magnitud de la inversión 96,2 % (2022); pobreza multidimensional (IPM) 44,0 % (2018); IPM rural (centros poblados y rural disperso) 49,6 % (2018); brecha urbano-rural del IPM 28,5 (2018); bajo logro educativo 70,5 % (2018); sin acceso a fuente de agua mejorada 10,1 % (2018); inadecuada eliminación de excretas 35,3 % (2018); sin aseguramiento en salud 8,3 % (2018); trabajo informal (privación IPM) 92,3 % (2018); analfabetismo 12,1 % (2018); peso de actividades primarias en el valor agregado 58,6 % (2024p).

### Ficha del municipio de Cuaspud
Datos de Cuaspud. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52224; población 9.995 (2025); valor agregado per cápita (real) $ 5,62 (2024); tasa de homicidios 20,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 50,0 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 58,1 % (2024); deserción escolar intraanual 1,48 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 69,0 (2022); medición del Desempeño Municipal 28,9 (2020); dependencia de transferencias 87,4 % (2022); generación de recursos propios 51,5 % (2022); magnitud de la inversión 92,9 % (2022); pobreza multidimensional (IPM) 51,4 % (2018); IPM rural (centros poblados y rural disperso) 58,5 % (2018); brecha urbano-rural del IPM 23,8 (2018); bajo logro educativo 77,4 % (2018); sin acceso a fuente de agua mejorada 47,0 % (2018); inadecuada eliminación de excretas 58,1 % (2018); sin aseguramiento en salud 8,0 % (2018); trabajo informal (privación IPM) 94,4 % (2018); analfabetismo 12,3 % (2018); peso de actividades primarias en el valor agregado 37,4 % (2024p).

### Ficha del municipio de Cumbal
Datos de Cumbal. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52227; población 40.971 (2025); valor agregado per cápita (real) $ 3,69 (2024); tasa de homicidios 7,3 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 53,7 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 79,5 % (2024); deserción escolar intraanual 0,86 % (2024); partos institucionales 88,1 % (2020); índice de Desempeño Fiscal 69,1 (2022); medición del Desempeño Municipal 42,9 (2020); dependencia de transferencias 92,1 % (2022); generación de recursos propios 65,7 % (2022); magnitud de la inversión 94,8 % (2022); pobreza multidimensional (IPM) 28,6 % (2018); IPM rural (centros poblados y rural disperso) 31,9 % (2018); brecha urbano-rural del IPM 16,6 (2018); bajo logro educativo 68,4 % (2018); sin acceso a fuente de agua mejorada 10,0 % (2018); inadecuada eliminación de excretas 12,6 % (2018); sin aseguramiento en salud 9,2 % (2018); trabajo informal (privación IPM) 93,7 % (2018); analfabetismo 15,3 % (2018); peso de actividades primarias en el valor agregado 28,3 % (2024p).

### Ficha del municipio de Cumbitara
Datos de Cumbitara. subregión Cordillera; zona Cordillera; código DIVIPOLA 52233; población 5.949 (2025); valor agregado per cápita (real) $ 6,47 (2024); tasa de homicidios 33,6 (2025); tasa de secuestros 33,62 (2025); violencia intrafamiliar (denuncias) 117,7 (2025); cultivos de coca 1.449 ha (2024); cobertura neta en educación 112,3 % (2024); deserción escolar intraanual 4,72 % (2024); partos institucionales 77,8 % (2020); índice de Desempeño Fiscal 71,0 (2022); medición del Desempeño Municipal 47,6 (2020); dependencia de transferencias 71,2 % (2022); generación de recursos propios 43,7 % (2022); magnitud de la inversión 94,2 % (2022); pobreza multidimensional (IPM) 39,4 % (2018); IPM rural (centros poblados y rural disperso) 42,2 % (2018); brecha urbano-rural del IPM 9,8 (2018); bajo logro educativo 76,9 % (2018); sin acceso a fuente de agua mejorada 17,2 % (2018); inadecuada eliminación de excretas 18,9 % (2018); sin aseguramiento en salud 8,2 % (2018); trabajo informal (privación IPM) 93,5 % (2018); analfabetismo 14,0 % (2018); peso de actividades primarias en el valor agregado 20,3 % (2024p).

### Ficha del municipio de Córdoba
Datos de Córdoba. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52215; población 16.936 (2025); valor agregado per cápita (real) $ 7,51 (2024); tasa de homicidios 23,6 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 53,1 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 75,0 % (2024); deserción escolar intraanual 1,48 % (2024); partos institucionales 87,1 % (2020); índice de Desempeño Fiscal 65,7 (2022); medición del Desempeño Municipal 47,2 (2020); dependencia de transferencias 89,8 % (2022); generación de recursos propios 41,4 % (2022); magnitud de la inversión 93,4 % (2022); pobreza multidimensional (IPM) 41,8 % (2018); IPM rural (centros poblados y rural disperso) 47,0 % (2018); brecha urbano-rural del IPM 25,4 (2018); bajo logro educativo 70,3 % (2018); sin acceso a fuente de agua mejorada 9,1 % (2018); inadecuada eliminación de excretas 36,2 % (2018); sin aseguramiento en salud 7,5 % (2018); trabajo informal (privación IPM) 94,1 % (2018); analfabetismo 14,0 % (2018); peso de actividades primarias en el valor agregado 45,2 % (2024p).

### Ficha del municipio de El Charco
Datos de El Charco. subregión Sanquianga; zona Litoral Pacífico; código DIVIPOLA 52250; población 22.434 (2025); valor agregado per cápita (real) $ 7,32 (2024); tasa de homicidios 13,4 (2025); tasa de secuestros 4,46 (2025); violencia intrafamiliar (denuncias) 31,2 (2025); cultivos de coca 8.800 ha (2024); cobertura neta en educación 80,5 % (2024); deserción escolar intraanual 2,09 % (2024); partos institucionales 60,8 % (2020); índice de Desempeño Fiscal 65,1 (2022); medición del Desempeño Municipal 45,1 (2020); dependencia de transferencias 90,2 % (2022); generación de recursos propios 34,6 % (2022); magnitud de la inversión 92,0 % (2022); pobreza multidimensional (IPM) 75,9 % (2018); IPM rural (centros poblados y rural disperso) 85,2 % (2018); brecha urbano-rural del IPM 28,2 (2018); bajo logro educativo 75,6 % (2018); sin acceso a fuente de agua mejorada 79,7 % (2018); inadecuada eliminación de excretas 89,3 % (2018); sin aseguramiento en salud 26,6 % (2018); trabajo informal (privación IPM) 95,7 % (2018); analfabetismo 31,5 % (2018); peso de actividades primarias en el valor agregado 54,0 % (2024p).

### Ficha del municipio de El Peñol
Datos de El Peñol. subregión Guambuyaco; zona Zona andina; código DIVIPOLA 52254; población 7.885 (2025); valor agregado per cápita (real) $ 6,63 (2024); tasa de homicidios 50,7 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 88,8 (2025); cultivos de coca 70 ha (2024); cobertura neta en educación 62,3 % (2024); deserción escolar intraanual 0,41 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 69,8 (2022); medición del Desempeño Municipal 47,5 (2020); dependencia de transferencias 57,7 % (2022); generación de recursos propios 43,9 % (2022); magnitud de la inversión 95,6 % (2022); pobreza multidimensional (IPM) 43,0 % (2018); IPM rural (centros poblados y rural disperso) 48,7 % (2018); brecha urbano-rural del IPM 30,1 (2018); bajo logro educativo 80,4 % (2018); sin acceso a fuente de agua mejorada 36,8 % (2018); inadecuada eliminación de excretas 19,7 % (2018); sin aseguramiento en salud 6,8 % (2018); trabajo informal (privación IPM) 92,9 % (2018); analfabetismo 24,6 % (2018); peso de actividades primarias en el valor agregado 50,1 % (2024p).

### Ficha del municipio de El Rosario
Datos de El Rosario. subregión Cordillera; zona Cordillera; código DIVIPOLA 52256; población 12.964 (2025); valor agregado per cápita (real) $ 9,04 (2024); tasa de homicidios 69,4 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 23,1 (2025); cultivos de coca 1.623 ha (2024); cobertura neta en educación 42,2 % (2024); deserción escolar intraanual 2,43 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 64,3 (2022); medición del Desempeño Municipal 45,0 (2020); dependencia de transferencias 90,3 % (2022); generación de recursos propios 35,5 % (2022); magnitud de la inversión 92,2 % (2022); pobreza multidimensional (IPM) 52,1 % (2018); IPM rural (centros poblados y rural disperso) 54,9 % (2018); brecha urbano-rural del IPM 12,0 (2018); bajo logro educativo 80,3 % (2018); sin acceso a fuente de agua mejorada 23,3 % (2018); inadecuada eliminación de excretas 9,6 % (2018); sin aseguramiento en salud 6,5 % (2018); trabajo informal (privación IPM) 94,6 % (2018); analfabetismo 17,1 % (2018); peso de actividades primarias en el valor agregado 67,9 % (2024p).

### Ficha del municipio de El Tablón de Gómez
Datos de El Tablón de Gómez. subregión Río Mayo; zona Zona andina; código DIVIPOLA 52258; población 14.702 (2025); valor agregado per cápita (real) $ 5,62 (2024); tasa de homicidios 6,8 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 136,0 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 74,2 % (2024); deserción escolar intraanual 1,52 % (2024); partos institucionales 93,8 % (2020); índice de Desempeño Fiscal 65,8 (2022); medición del Desempeño Municipal 44,8 (2020); dependencia de transferencias 91,2 % (2022); generación de recursos propios 35,6 % (2022); magnitud de la inversión 94,1 % (2022); pobreza multidimensional (IPM) 50,4 % (2018); IPM rural (centros poblados y rural disperso) 53,6 % (2018); brecha urbano-rural del IPM 29,0 (2018); bajo logro educativo 76,0 % (2018); sin acceso a fuente de agua mejorada 46,4 % (2018); inadecuada eliminación de excretas 34,9 % (2018); sin aseguramiento en salud 7,2 % (2018); trabajo informal (privación IPM) 94,6 % (2018); analfabetismo 15,5 % (2018); peso de actividades primarias en el valor agregado 39,5 % (2024p).

### Ficha del municipio de El Tambo
Datos de El Tambo. subregión Guambuyaco; zona Zona andina; código DIVIPOLA 52260; población 14.560 (2025); valor agregado per cápita (real) $ 8,94 (2024); tasa de homicidios 6,9 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 164,8 (2025); cultivos de coca 30 ha (2024); cobertura neta en educación 73,2 % (2024); deserción escolar intraanual 1,69 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 67,0 (2022); medición del Desempeño Municipal 47,0 (2020); dependencia de transferencias 84,3 % (2022); generación de recursos propios 42,0 % (2022); magnitud de la inversión 92,1 % (2022); pobreza multidimensional (IPM) 31,9 % (2018); IPM rural (centros poblados y rural disperso) 38,8 % (2018); brecha urbano-rural del IPM 18,0 (2018); bajo logro educativo 74,0 % (2018); sin acceso a fuente de agua mejorada 14,8 % (2018); inadecuada eliminación de excretas 8,6 % (2018); sin aseguramiento en salud 6,8 % (2018); trabajo informal (privación IPM) 91,3 % (2018); analfabetismo 15,9 % (2018); peso de actividades primarias en el valor agregado 44,0 % (2024p).

### Ficha del municipio de Francisco Pizarro
Datos de Francisco Pizarro. subregión Pacífico Sur; zona Litoral Pacífico; código DIVIPOLA 52520; población 15.906 (2025); valor agregado per cápita (real) $ 2,83 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 12,6 (2025); cultivos de coca 508 ha (2024); cobertura neta en educación 42,4 % (2024); deserción escolar intraanual 1,72 % (2024); partos institucionales 95,0 % (2020); índice de Desempeño Fiscal 66,3 (2022); medición del Desempeño Municipal 54,4 (2020); dependencia de transferencias 84,6 % (2022); generación de recursos propios 31,0 % (2022); magnitud de la inversión 91,1 % (2022); pobreza multidimensional (IPM) 69,5 % (2018); IPM rural (centros poblados y rural disperso) 70,2 % (2018); brecha urbano-rural del IPM 1,1 (2018); bajo logro educativo 73,1 % (2018); sin acceso a fuente de agua mejorada 65,3 % (2018); inadecuada eliminación de excretas 82,9 % (2018); sin aseguramiento en salud 19,8 % (2018); trabajo informal (privación IPM) 94,0 % (2018); analfabetismo 29,8 % (2018); peso de actividades primarias en el valor agregado 18,7 % (2024p).

### Ficha del municipio de Funes
Datos de Funes. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52287; población 7.452 (2025); valor agregado per cápita (real) $ 8,01 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 40,3 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 64,0 % (2024); deserción escolar intraanual 0,73 % (2024); partos institucionales 83,3 % (2020); índice de Desempeño Fiscal 67,0 (2022); medición del Desempeño Municipal 31,2 (2020); dependencia de transferencias 74,0 % (2022); generación de recursos propios 45,5 % (2022); magnitud de la inversión 90,8 % (2022); pobreza multidimensional (IPM) 41,1 % (2018); IPM rural (centros poblados y rural disperso) 49,6 % (2018); brecha urbano-rural del IPM 18,8 (2018); bajo logro educativo 75,3 % (2018); sin acceso a fuente de agua mejorada 10,7 % (2018); inadecuada eliminación de excretas 18,8 % (2018); sin aseguramiento en salud 6,0 % (2018); trabajo informal (privación IPM) 91,4 % (2018); analfabetismo 18,1 % (2018); peso de actividades primarias en el valor agregado 50,5 % (2024p).

### Ficha del municipio de Guachucal
Datos de Guachucal. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52317; población 20.577 (2025); valor agregado per cápita (real) $ 7,79 (2024); tasa de homicidios 4,9 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 72,9 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 81,0 % (2024); deserción escolar intraanual 0,71 % (2024); partos institucionales 90,9 % (2020); índice de Desempeño Fiscal 60,1 (2022); medición del Desempeño Municipal 49,1 (2020); dependencia de transferencias 89,7 % (2022); generación de recursos propios 48,2 % (2022); magnitud de la inversión 70,9 % (2022); pobreza multidimensional (IPM) 30,4 % (2018); IPM rural (centros poblados y rural disperso) 33,0 % (2018); brecha urbano-rural del IPM 16,4 (2018); bajo logro educativo 72,7 % (2018); sin acceso a fuente de agua mejorada 7,2 % (2018); inadecuada eliminación de excretas 10,3 % (2018); sin aseguramiento en salud 8,7 % (2018); trabajo informal (privación IPM) 93,1 % (2018); analfabetismo 16,7 % (2018); peso de actividades primarias en el valor agregado 18,1 % (2024p).

### Ficha del municipio de Guaitarilla
Datos de Guaitarilla. subregión Sabana; zona Zona andina; código DIVIPOLA 52320; población 11.593 (2025); valor agregado per cápita (real) $ 9,53 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 112,1 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 69,8 % (2024); deserción escolar intraanual 0,15 % (2024); partos institucionales 80,0 % (2020); índice de Desempeño Fiscal 63,1 (2022); medición del Desempeño Municipal 49,4 (2020); dependencia de transferencias 83,5 % (2022); generación de recursos propios 41,0 % (2022); magnitud de la inversión 91,6 % (2022); pobreza multidimensional (IPM) 33,6 % (2018); IPM rural (centros poblados y rural disperso) 40,3 % (2018); brecha urbano-rural del IPM 17,8 (2018); bajo logro educativo 78,3 % (2018); sin acceso a fuente de agua mejorada 3,3 % (2018); inadecuada eliminación de excretas 7,2 % (2018); sin aseguramiento en salud 5,3 % (2018); trabajo informal (privación IPM) 91,8 % (2018); analfabetismo 13,1 % (2018); peso de actividades primarias en el valor agregado 41,9 % (2024p).

### Ficha del municipio de Gualmatán
Datos de Gualmatán. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52323; población 7.677 (2025); valor agregado per cápita (real) $ 8,20 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 52,1 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 90,6 % (2024); deserción escolar intraanual 1,73 % (2024); partos institucionales 75,0 % (2020); índice de Desempeño Fiscal 63,2 (2022); medición del Desempeño Municipal 58,1 (2020); dependencia de transferencias 87,2 % (2022); generación de recursos propios 48,2 % (2022); magnitud de la inversión 68,5 % (2022); pobreza multidimensional (IPM) 30,9 % (2018); IPM rural (centros poblados y rural disperso) 39,7 % (2018); brecha urbano-rural del IPM 19,2 (2018); bajo logro educativo 67,4 % (2018); sin acceso a fuente de agua mejorada 2,7 % (2018); inadecuada eliminación de excretas 10,5 % (2018); sin aseguramiento en salud 5,7 % (2018); trabajo informal (privación IPM) 92,8 % (2018); analfabetismo 9,4 % (2018); peso de actividades primarias en el valor agregado 49,2 % (2024p).

### Ficha del municipio de Iles
Datos de Iles. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52352; población 7.673 (2025); valor agregado per cápita (real) $ 7,58 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 117,3 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 75,6 % (2024); deserción escolar intraanual 1,90 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 75,1 (2022); medición del Desempeño Municipal 30,8 (2020); dependencia de transferencias 75,3 % (2022); generación de recursos propios 62,4 % (2022); magnitud de la inversión 91,1 % (2022); pobreza multidimensional (IPM) 43,6 % (2018); IPM rural (centros poblados y rural disperso) 48,3 % (2018); brecha urbano-rural del IPM 16,8 (2018); bajo logro educativo 75,9 % (2018); sin acceso a fuente de agua mejorada 10,5 % (2018); inadecuada eliminación de excretas 23,6 % (2018); sin aseguramiento en salud 6,5 % (2018); trabajo informal (privación IPM) 93,6 % (2018); analfabetismo 14,3 % (2018); peso de actividades primarias en el valor agregado 46,1 % (2024p).

### Ficha del municipio de Imués
Datos de Imués. subregión Sabana; zona Zona andina; código DIVIPOLA 52354; población 7.843 (2025); valor agregado per cápita (real) $ 7,41 (2024); tasa de homicidios 12,8 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 51,0 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 77,9 % (2024); deserción escolar intraanual 0,44 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 82,0 (2022); medición del Desempeño Municipal 46,7 (2020); dependencia de transferencias 42,2 % (2022); generación de recursos propios 69,8 % (2022); magnitud de la inversión 95,0 % (2022); pobreza multidimensional (IPM) 40,2 % (2018); IPM rural (centros poblados y rural disperso) 42,5 % (2018); brecha urbano-rural del IPM 17,0 (2018); bajo logro educativo 71,1 % (2018); sin acceso a fuente de agua mejorada 23,3 % (2018); inadecuada eliminación de excretas 19,4 % (2018); sin aseguramiento en salud 9,6 % (2018); trabajo informal (privación IPM) 91,2 % (2018); analfabetismo 15,3 % (2018); peso de actividades primarias en el valor agregado 36,6 % (2024p).

### Ficha del municipio de Ipiales
Datos de Ipiales. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52356; población 122.149 (2025); valor agregado per cápita (real) $ 9,70 (2024); tasa de homicidios 28,7 (2025); tasa de secuestros 2,46 (2025); violencia intrafamiliar (denuncias) 264,4 (2025); cultivos de coca 2.032 ha (2024); cobertura neta en educación 99,8 % (2024); deserción escolar intraanual 2,48 % (2024); partos institucionales 99,6 % (2020); índice de Desempeño Fiscal 70,6 (2022); medición del Desempeño Municipal 37,0 (2020); dependencia de transferencias 79,6 % (2022); generación de recursos propios 75,0 % (2022); magnitud de la inversión 90,0 % (2022); pobreza multidimensional (IPM) 23,4 % (2018); IPM rural (centros poblados y rural disperso) 41,0 % (2018); brecha urbano-rural del IPM 26,3 (2018); bajo logro educativo 57,0 % (2018); sin acceso a fuente de agua mejorada 11,7 % (2018); inadecuada eliminación de excretas 13,4 % (2018); sin aseguramiento en salud 11,7 % (2018); trabajo informal (privación IPM) 89,8 % (2018); analfabetismo 9,6 % (2018); peso de actividades primarias en el valor agregado 13,1 % (2024p).

### Ficha del municipio de La Cruz
Datos de La Cruz. subregión Río Mayo; zona Zona andina; código DIVIPOLA 52378; población 19.684 (2025); valor agregado per cápita (real) $ 4,48 (2024); tasa de homicidios 10,2 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 35,6 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 77,0 % (2024); deserción escolar intraanual 1,52 % (2024); partos institucionales 96,5 % (2020); índice de Desempeño Fiscal 67,4 (2022); medición del Desempeño Municipal 46,9 (2020); dependencia de transferencias 77,2 % (2022); generación de recursos propios 43,9 % (2022); magnitud de la inversión 93,6 % (2022); pobreza multidimensional (IPM) 27,8 % (2018); IPM rural (centros poblados y rural disperso) 35,7 % (2018); brecha urbano-rural del IPM 17,5 (2018); bajo logro educativo 70,1 % (2018); sin acceso a fuente de agua mejorada 1,5 % (2018); inadecuada eliminación de excretas 3,4 % (2018); sin aseguramiento en salud 6,6 % (2018); trabajo informal (privación IPM) 92,4 % (2018); analfabetismo 18,1 % (2018); peso de actividades primarias en el valor agregado 20,0 % (2024p).

### Ficha del municipio de La Florida
Datos de La Florida. subregión Centro; zona Zona andina; código DIVIPOLA 52381; población 10.097 (2025); valor agregado per cápita (real) $ 7,75 (2024); tasa de homicidios 9,9 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 128,8 (2025); cultivos de coca 1 ha (2024); cobertura neta en educación 78,1 % (2024); deserción escolar intraanual 1,71 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 68,7 (2022); medición del Desempeño Municipal 51,6 (2020); dependencia de transferencias 67,4 % (2022); generación de recursos propios 30,2 % (2022); magnitud de la inversión 94,1 % (2022); pobreza multidimensional (IPM) 59,0 % (2018); IPM rural (centros poblados y rural disperso) 63,9 % (2018); brecha urbano-rural del IPM 24,4 (2018); bajo logro educativo 77,0 % (2018); sin acceso a fuente de agua mejorada 5,9 % (2018); inadecuada eliminación de excretas 60,0 % (2018); sin aseguramiento en salud 7,5 % (2018); trabajo informal (privación IPM) 94,1 % (2018); analfabetismo 21,6 % (2018); peso de actividades primarias en el valor agregado 53,6 % (2024p).

### Ficha del municipio de La Llanada
Datos de La Llanada. subregión Guambuyaco; zona Zona andina; código DIVIPOLA 52385; población 6.575 (2025); valor agregado per cápita (real) $ 4,76 (2024); tasa de homicidios 45,6 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 304,2 (2025); cultivos de coca 113 ha (2024); cobertura neta en educación 72,8 % (2024); deserción escolar intraanual 2,58 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 62,3 (2022); medición del Desempeño Municipal 36,7 (2020); dependencia de transferencias 80,1 % (2022); generación de recursos propios 26,3 % (2022); magnitud de la inversión 89,3 % (2022); pobreza multidimensional (IPM) 33,6 % (2018); IPM rural (centros poblados y rural disperso) 39,3 % (2018); brecha urbano-rural del IPM 10,8 (2018); bajo logro educativo 67,1 % (2018); sin acceso a fuente de agua mejorada 22,8 % (2018); inadecuada eliminación de excretas 9,5 % (2018); sin aseguramiento en salud 7,4 % (2018); trabajo informal (privación IPM) 94,5 % (2018); analfabetismo 10,0 % (2018); peso de actividades primarias en el valor agregado 22,5 % (2024p).

### Ficha del municipio de La Tola
Datos de La Tola. subregión Sanquianga; zona Litoral Pacífico; código DIVIPOLA 52390; población 7.895 (2025); valor agregado per cápita (real) $ 3,28 (2024); tasa de homicidios 12,7 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 0,0 (2025); cultivos de coca 583 ha (2024); cobertura neta en educación 69,0 % (2024); deserción escolar intraanual 3,60 % (2024); partos institucionales 88,9 % (2020); índice de Desempeño Fiscal 62,6 (2022); medición del Desempeño Municipal 42,3 (2020); dependencia de transferencias 91,7 % (2022); generación de recursos propios 25,0 % (2022); magnitud de la inversión 90,9 % (2022); pobreza multidimensional (IPM) 73,9 % (2018); IPM rural (centros poblados y rural disperso) 80,2 % (2018); brecha urbano-rural del IPM 12,8 (2018); bajo logro educativo 70,0 % (2018); sin acceso a fuente de agua mejorada 98,4 % (2018); inadecuada eliminación de excretas 91,9 % (2018); sin aseguramiento en salud 27,4 % (2018); trabajo informal (privación IPM) 97,0 % (2018); analfabetismo 31,2 % (2018); peso de actividades primarias en el valor agregado 6,6 % (2024p).

### Ficha del municipio de La Unión
Datos de La Unión. subregión Juanambú; zona Zona andina; código DIVIPOLA 52399; población 34.707 (2025); valor agregado per cápita (real) $ 6,21 (2024); tasa de homicidios 37,5 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 141,2 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 86,7 % (2024); deserción escolar intraanual 1,59 % (2024); partos institucionales 99,9 % (2020); índice de Desempeño Fiscal 75,8 (2022); medición del Desempeño Municipal 54,1 (2020); dependencia de transferencias 69,5 % (2022); generación de recursos propios 64,5 % (2022); magnitud de la inversión 96,2 % (2022); pobreza multidimensional (IPM) 48,6 % (2018); IPM rural (centros poblados y rural disperso) 64,4 % (2018); brecha urbano-rural del IPM 39,6 (2018); bajo logro educativo 67,5 % (2018); sin acceso a fuente de agua mejorada 39,7 % (2018); inadecuada eliminación de excretas 49,4 % (2018); sin aseguramiento en salud 9,1 % (2018); trabajo informal (privación IPM) 93,4 % (2018); analfabetismo 17,9 % (2018); peso de actividades primarias en el valor agregado 32,2 % (2024p).

### Ficha del municipio de Leiva
Datos de Leiva. subregión Cordillera; zona Cordillera; código DIVIPOLA 52405; población 9.763 (2025); valor agregado per cápita (real) $ 6,88 (2024); tasa de homicidios 20,5 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 92,2 (2025); cultivos de coca 554 ha (2024); cobertura neta en educación 72,6 % (2024); deserción escolar intraanual 3,73 % (2024); partos institucionales 66,7 % (2020); índice de Desempeño Fiscal 70,0 (2022); medición del Desempeño Municipal 45,6 (2020); dependencia de transferencias 85,3 % (2022); generación de recursos propios 48,3 % (2022); magnitud de la inversión 93,6 % (2022); pobreza multidimensional (IPM) 55,3 % (2018); IPM rural (centros poblados y rural disperso) 64,5 % (2018); brecha urbano-rural del IPM 28,4 (2018); bajo logro educativo 79,1 % (2018); sin acceso a fuente de agua mejorada 38,9 % (2018); inadecuada eliminación de excretas 21,3 % (2018); sin aseguramiento en salud 9,5 % (2018); trabajo informal (privación IPM) 95,1 % (2018); analfabetismo 22,0 % (2018); peso de actividades primarias en el valor agregado 41,7 % (2024p).

### Ficha del municipio de Linares
Datos de Linares. subregión Occidente; zona Zona andina; código DIVIPOLA 52411; población 10.237 (2025); valor agregado per cápita (real) $ 7,34 (2024); tasa de homicidios 48,8 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 19,5 (2025); cultivos de coca 501 ha (2024); cobertura neta en educación 68,6 % (2024); deserción escolar intraanual 2,37 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 73,1 (2022); medición del Desempeño Municipal 57,4 (2020); dependencia de transferencias 74,0 % (2022); generación de recursos propios 53,4 % (2022); magnitud de la inversión 95,6 % (2022); pobreza multidimensional (IPM) 32,9 % (2018); IPM rural (centros poblados y rural disperso) 37,3 % (2018); brecha urbano-rural del IPM 20,7 (2018); bajo logro educativo 76,7 % (2018); sin acceso a fuente de agua mejorada 9,2 % (2018); inadecuada eliminación de excretas 14,1 % (2018); sin aseguramiento en salud 5,5 % (2018); trabajo informal (privación IPM) 91,4 % (2018); analfabetismo 17,9 % (2018); peso de actividades primarias en el valor agregado 47,3 % (2024p).

### Ficha del municipio de Los Andes
Datos de Los Andes. subregión Guambuyaco; zona Zona andina; código DIVIPOLA 52418; población 9.544 (2025); valor agregado per cápita (real) $ 5,13 (2024); tasa de homicidios 73,3 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 52,4 (2025); cultivos de coca 336 ha (2024); cobertura neta en educación 80,3 % (2024); deserción escolar intraanual 2,61 % (2024); partos institucionales 96,0 % (2020); índice de Desempeño Fiscal 70,8 (2022); medición del Desempeño Municipal 47,1 (2020); dependencia de transferencias 84,5 % (2022); generación de recursos propios 46,0 % (2022); magnitud de la inversión 94,0 % (2022); pobreza multidimensional (IPM) 44,9 % (2018); IPM rural (centros poblados y rural disperso) 58,7 % (2018); brecha urbano-rural del IPM 29,7 (2018); bajo logro educativo 76,3 % (2018); sin acceso a fuente de agua mejorada 14,7 % (2018); inadecuada eliminación de excretas 9,0 % (2018); sin aseguramiento en salud 8,1 % (2018); trabajo informal (privación IPM) 93,8 % (2018); analfabetismo 16,0 % (2018); peso de actividades primarias en el valor agregado 28,1 % (2024p).

### Ficha del municipio de Magüí
Datos de Magüí. subregión Telembí; zona Litoral Pacífico; código DIVIPOLA 52427; población 28.377 (2025); valor agregado per cápita (real) $ 2,29 (2024); tasa de homicidios 7,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 7,0 (2025); cultivos de coca 4.443 ha (2024); cobertura neta en educación 29,4 % (2024); deserción escolar intraanual 3,61 % (2024); partos institucionales 83,6 % (2020); índice de Desempeño Fiscal 64,1 (2022); medición del Desempeño Municipal 44,4 (2020); dependencia de transferencias 84,2 % (2022); generación de recursos propios 30,2 % (2022); magnitud de la inversión 92,0 % (2022); pobreza multidimensional (IPM) 85,3 % (2018); IPM rural (centros poblados y rural disperso) 91,2 % (2018); brecha urbano-rural del IPM 16,4 (2018); bajo logro educativo 82,3 % (2018); sin acceso a fuente de agua mejorada 95,9 % (2018); inadecuada eliminación de excretas 82,7 % (2018); sin aseguramiento en salud 27,0 % (2018); trabajo informal (privación IPM) 98,6 % (2018); analfabetismo 34,5 % (2018); peso de actividades primarias en el valor agregado 8,2 % (2024p).

### Ficha del municipio de Mallama
Datos de Mallama. subregión Pie de Monte Costero; zona Piedemonte costero; código DIVIPOLA 52435; población 8.927 (2025); valor agregado per cápita (real) $ 5,74 (2024); tasa de homicidios 44,8 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 168,0 (2025); cultivos de coca 20 ha (2024); cobertura neta en educación 74,8 % (2024); deserción escolar intraanual 2,88 % (2024); partos institucionales 66,7 % (2020); índice de Desempeño Fiscal 63,1 (2022); medición del Desempeño Municipal 46,4 (2020); dependencia de transferencias 91,4 % (2022); generación de recursos propios 40,9 % (2022); magnitud de la inversión 91,2 % (2022); pobreza multidimensional (IPM) 39,0 % (2018); IPM rural (centros poblados y rural disperso) 42,1 % (2018); brecha urbano-rural del IPM 22,2 (2018); bajo logro educativo 70,0 % (2018); sin acceso a fuente de agua mejorada 21,7 % (2018); inadecuada eliminación de excretas 51,4 % (2018); sin aseguramiento en salud 9,0 % (2018); trabajo informal (privación IPM) 90,1 % (2018); analfabetismo 14,8 % (2018); peso de actividades primarias en el valor agregado 36,9 % (2024p).

### Ficha del municipio de Mosquera
Datos de Mosquera. subregión Sanquianga; zona Litoral Pacífico; código DIVIPOLA 52473; población 12.083 (2025); valor agregado per cápita (real) $ 3,00 (2024); tasa de homicidios 8,3 (2025); tasa de secuestros 8,28 (2025); violencia intrafamiliar (denuncias) 16,6 (2025); cultivos de coca 456 ha (2024); cobertura neta en educación 51,5 % (2024); deserción escolar intraanual 1,23 % (2024); partos institucionales 90,0 % (2020); índice de Desempeño Fiscal 57,9 (2022); medición del Desempeño Municipal 30,4 (2020); dependencia de transferencias 92,6 % (2022); generación de recursos propios 19,5 % (2022); magnitud de la inversión 85,1 % (2022); pobreza multidimensional (IPM) 70,2 % (2018); IPM rural (centros poblados y rural disperso) 71,0 % (2018); brecha urbano-rural del IPM 1,6 (2018); bajo logro educativo 65,6 % (2018); sin acceso a fuente de agua mejorada 96,3 % (2018); inadecuada eliminación de excretas 98,0 % (2018); sin aseguramiento en salud 35,6 % (2018); trabajo informal (privación IPM) 95,4 % (2018); analfabetismo 23,5 % (2018); peso de actividades primarias en el valor agregado 8,4 % (2024p).

### Ficha del municipio de Nariño
Datos de Nariño. subregión Centro; zona Zona andina; código DIVIPOLA 52480; población 4.540 (2025); valor agregado per cápita (real) $ 5,13 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 176,2 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 63,0 % (2024); deserción escolar intraanual 0,65 % (2024); partos institucionales 83,3 % (2020); índice de Desempeño Fiscal 72,1 (2022); medición del Desempeño Municipal 48,9 (2020); dependencia de transferencias 53,7 % (2022); generación de recursos propios 31,1 % (2022); magnitud de la inversión 93,4 % (2022); pobreza multidimensional (IPM) 40,8 % (2018); IPM rural (centros poblados y rural disperso) 53,4 % (2018); brecha urbano-rural del IPM 19,4 (2018); bajo logro educativo 71,2 % (2018); sin acceso a fuente de agua mejorada 3,6 % (2018); inadecuada eliminación de excretas 36,3 % (2018); sin aseguramiento en salud 9,7 % (2018); trabajo informal (privación IPM) 90,1 % (2018); analfabetismo 11,2 % (2018); peso de actividades primarias en el valor agregado 23,1 % (2024p).

### Ficha del municipio de Olaya Herrera
Datos de Olaya Herrera. subregión Sanquianga; zona Litoral Pacífico; código DIVIPOLA 52490; población 27.052 (2025); valor agregado per cápita (real) $ 3,49 (2024); tasa de homicidios 18,5 (2025); tasa de secuestros 3,70 (2025); violencia intrafamiliar (denuncias) 7,4 (2025); cultivos de coca 5.361 ha (2024); cobertura neta en educación 66,8 % (2024); deserción escolar intraanual 1,44 % (2024); partos institucionales 74,9 % (2020); índice de Desempeño Fiscal 67,8 (2022); medición del Desempeño Municipal 45,6 (2020); dependencia de transferencias 90,7 % (2022); generación de recursos propios 32,3 % (2022); magnitud de la inversión 95,8 % (2022); pobreza multidimensional (IPM) 75,9 % (2018); IPM rural (centros poblados y rural disperso) 80,3 % (2018); brecha urbano-rural del IPM 9,3 (2018); bajo logro educativo 74,1 % (2018); sin acceso a fuente de agua mejorada 90,4 % (2018); inadecuada eliminación de excretas 95,0 % (2018); sin aseguramiento en salud 25,8 % (2018); trabajo informal (privación IPM) 96,9 % (2018); analfabetismo 27,4 % (2018); peso de actividades primarias en el valor agregado 24,2 % (2024p).

### Ficha del municipio de Ospina
Datos de Ospina. subregión Sabana; zona Zona andina; código DIVIPOLA 52506; población 7.099 (2025); valor agregado per cápita (real) $ 7,47 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 42,3 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 71,4 % (2024); deserción escolar intraanual 0,73 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 78,6 (2022); medición del Desempeño Municipal 29,8 (2020); dependencia de transferencias 67,1 % (2022); generación de recursos propios 69,5 % (2022); magnitud de la inversión 96,1 % (2022); pobreza multidimensional (IPM) 28,9 % (2018); IPM rural (centros poblados y rural disperso) 33,1 % (2018); brecha urbano-rural del IPM 14,4 (2018); bajo logro educativo 75,8 % (2018); sin acceso a fuente de agua mejorada 3,5 % (2018); inadecuada eliminación de excretas 7,9 % (2018); sin aseguramiento en salud 5,8 % (2018); trabajo informal (privación IPM) 92,1 % (2018); analfabetismo 11,8 % (2018); peso de actividades primarias en el valor agregado 53,4 % (2024p).

### Ficha del municipio de Pasto
Datos de Pasto. subregión Centro; zona Capital; código DIVIPOLA 52001; población 404.102 (2025); valor agregado per cápita (real) $ 12,48 (2024); tasa de homicidios 10,4 (2025); tasa de secuestros 0,74 (2025); violencia intrafamiliar (denuncias) 492,4 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 96,4 % (2024); deserción escolar intraanual 2,10 % (2024); partos institucionales 99,8 % (2020); índice de Desempeño Fiscal 76,0 (2022); medición del Desempeño Municipal 59,5 (2020); dependencia de transferencias 69,3 % (2022); generación de recursos propios 85,5 % (2022); magnitud de la inversión 89,5 % (2022); pobreza multidimensional (IPM) 16,3 % (2018); IPM rural (centros poblados y rural disperso) 30,1 % (2018); brecha urbano-rural del IPM 17,7 (2018); bajo logro educativo 41,0 % (2018); sin acceso a fuente de agua mejorada 1,5 % (2018); inadecuada eliminación de excretas 2,8 % (2018); sin aseguramiento en salud 15,0 % (2018); trabajo informal (privación IPM) 81,8 % (2018); analfabetismo 7,1 % (2018); peso de actividades primarias en el valor agregado 2,9 % (2024p).

### Ficha del municipio de Policarpa
Datos de Policarpa. subregión Cordillera; zona Cordillera; código DIVIPOLA 52540; población 9.869 (2025); valor agregado per cápita (real) $ 7,12 (2024); tasa de homicidios 131,7 (2025); tasa de secuestros 10,13 (2025); violencia intrafamiliar (denuncias) 50,7 (2025); cultivos de coca 1.692 ha (2024); cobertura neta en educación 114,1 % (2024); deserción escolar intraanual 3,66 % (2024); partos institucionales 82,7 % (2020); índice de Desempeño Fiscal 75,7 (2022); medición del Desempeño Municipal 57,0 (2020); dependencia de transferencias 76,2 % (2022); generación de recursos propios 70,7 % (2022); magnitud de la inversión 92,4 % (2022); pobreza multidimensional (IPM) 38,7 % (2018); IPM rural (centros poblados y rural disperso) 41,7 % (2018); brecha urbano-rural del IPM 9,7 (2018); bajo logro educativo 78,2 % (2018); sin acceso a fuente de agua mejorada 16,8 % (2018); inadecuada eliminación de excretas 18,8 % (2018); sin aseguramiento en salud 8,4 % (2018); trabajo informal (privación IPM) 94,6 % (2018); analfabetismo 15,5 % (2018); peso de actividades primarias en el valor agregado 25,5 % (2024p).

### Ficha del municipio de Potosí
Datos de Potosí. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52560; población 10.396 (2025); valor agregado per cápita (real) $ 21,03 (2024); tasa de homicidios 38,5 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 192,4 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 100,6 % (2024); deserción escolar intraanual 1,32 % (2024); partos institucionales 93,8 % (2020); índice de Desempeño Fiscal 65,8 (2022); medición del Desempeño Municipal 48,3 (2020); dependencia de transferencias 90,7 % (2022); generación de recursos propios 47,6 % (2022); magnitud de la inversión 93,5 % (2022); pobreza multidimensional (IPM) 27,5 % (2018); IPM rural (centros poblados y rural disperso) 31,0 % (2018); brecha urbano-rural del IPM 17,2 (2018); bajo logro educativo 77,3 % (2018); sin acceso a fuente de agua mejorada 0,7 % (2018); inadecuada eliminación de excretas 5,0 % (2018); sin aseguramiento en salud 7,7 % (2018); trabajo informal (privación IPM) 94,8 % (2018); analfabetismo 11,4 % (2018); peso de actividades primarias en el valor agregado 77,8 % (2024p).

### Ficha del municipio de Providencia
Datos de Providencia. subregión Abades; zona Zona andina; código DIVIPOLA 52565; población 5.571 (2025); valor agregado per cápita (real) $ 4,63 (2024); tasa de homicidios 35,9 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 71,8 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 63,2 % (2024); deserción escolar intraanual 3,52 % (2024); partos institucionales 95,0 % (2020); índice de Desempeño Fiscal 62,7 (2022); medición del Desempeño Municipal 46,5 (2020); dependencia de transferencias 89,7 % (2022); generación de recursos propios 30,9 % (2022); magnitud de la inversión 91,8 % (2022); pobreza multidimensional (IPM) 55,3 % (2018); IPM rural (centros poblados y rural disperso) 65,3 % (2018); brecha urbano-rural del IPM 36,5 (2018); bajo logro educativo 68,2 % (2018); sin acceso a fuente de agua mejorada 23,7 % (2018); inadecuada eliminación de excretas 20,0 % (2018); sin aseguramiento en salud 6,0 % (2018); trabajo informal (privación IPM) 95,2 % (2018); analfabetismo 8,8 % (2018); peso de actividades primarias en el valor agregado 26,5 % (2024p).

### Ficha del municipio de Puerres
Datos de Puerres. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52573; población 8.488 (2025); valor agregado per cápita (real) $ 8,57 (2024); tasa de homicidios 23,6 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 70,7 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 81,0 % (2024); deserción escolar intraanual 2,06 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 65,6 (2022); medición del Desempeño Municipal 30,9 (2020); dependencia de transferencias 83,1 % (2022); generación de recursos propios 45,9 % (2022); magnitud de la inversión 91,6 % (2022); pobreza multidimensional (IPM) 32,7 % (2018); IPM rural (centros poblados y rural disperso) 38,9 % (2018); brecha urbano-rural del IPM 15,4 (2018); bajo logro educativo 67,4 % (2018); sin acceso a fuente de agua mejorada 9,7 % (2018); inadecuada eliminación de excretas 17,2 % (2018); sin aseguramiento en salud 7,4 % (2018); trabajo informal (privación IPM) 90,9 % (2018); analfabetismo 10,3 % (2018); peso de actividades primarias en el valor agregado 38,4 % (2024p).

### Ficha del municipio de Pupiales
Datos de Pupiales. subregión Exprovincia de Obando; zona Frontera sur; código DIVIPOLA 52585; población 17.246 (2025); valor agregado per cápita (real) $ 8,75 (2024); tasa de homicidios 11,6 (2025); tasa de secuestros 5,80 (2025); violencia intrafamiliar (denuncias) 116,0 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 93,3 % (2024); deserción escolar intraanual 1,55 % (2024); partos institucionales 83,3 % (2020); índice de Desempeño Fiscal 66,2 (2022); medición del Desempeño Municipal 48,8 (2020); dependencia de transferencias 83,1 % (2022); generación de recursos propios 43,0 % (2022); magnitud de la inversión 91,6 % (2022); pobreza multidimensional (IPM) 32,2 % (2018); IPM rural (centros poblados y rural disperso) 38,6 % (2018); brecha urbano-rural del IPM 19,0 (2018); bajo logro educativo 73,8 % (2018); sin acceso a fuente de agua mejorada 12,4 % (2018); inadecuada eliminación de excretas 26,6 % (2018); sin aseguramiento en salud 8,1 % (2018); trabajo informal (privación IPM) 91,8 % (2018); analfabetismo 8,4 % (2018); peso de actividades primarias en el valor agregado 48,0 % (2024p).

### Ficha del municipio de Ricaurte
Datos de Ricaurte. subregión Pie de Monte Costero; zona Piedemonte costero; código DIVIPOLA 52612; población 23.033 (2025); valor agregado per cápita (real) $ 5,10 (2024); tasa de homicidios 69,5 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 43,4 (2025); cultivos de coca 807 ha (2024); cobertura neta en educación 66,1 % (2024); deserción escolar intraanual 2,55 % (2024); partos institucionales 58,4 % (2020); índice de Desempeño Fiscal 67,2 (2022); medición del Desempeño Municipal 39,3 (2020); dependencia de transferencias 92,2 % (2022); generación de recursos propios 34,8 % (2022); magnitud de la inversión 93,5 % (2022); pobreza multidimensional (IPM) 71,9 % (2018); IPM rural (centros poblados y rural disperso) 76,3 % (2018); brecha urbano-rural del IPM 37,5 (2018); bajo logro educativo 75,6 % (2018); sin acceso a fuente de agua mejorada 67,5 % (2018); inadecuada eliminación de excretas 79,8 % (2018); sin aseguramiento en salud 19,1 % (2018); trabajo informal (privación IPM) 94,1 % (2018); analfabetismo 33,1 % (2018); peso de actividades primarias en el valor agregado 30,8 % (2024p).

### Ficha del municipio de Roberto Payán
Datos de Roberto Payán. subregión Telembí; zona Litoral Pacífico; código DIVIPOLA 52621; población 12.462 (2025); valor agregado per cápita (real) $ 5,24 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 24,1 (2025); cultivos de coca 5.950 ha (2024); cobertura neta en educación 70,8 % (2024); deserción escolar intraanual 1,07 % (2024); partos institucionales 95,2 % (2020); índice de Desempeño Fiscal 70,5 (2022); medición del Desempeño Municipal 36,8 (2020); dependencia de transferencias 86,1 % (2022); generación de recursos propios 47,1 % (2022); magnitud de la inversión 94,7 % (2022); pobreza multidimensional (IPM) 81,0 % (2018); IPM rural (centros poblados y rural disperso) 85,0 % (2018); brecha urbano-rural del IPM 18,1 (2018); bajo logro educativo 82,6 % (2018); sin acceso a fuente de agua mejorada 86,7 % (2018); inadecuada eliminación de excretas 56,2 % (2018); sin aseguramiento en salud 30,2 % (2018); trabajo informal (privación IPM) 97,9 % (2018); analfabetismo 34,6 % (2018); peso de actividades primarias en el valor agregado 48,8 % (2024p).

### Ficha del municipio de Samaniego
Datos de Samaniego. subregión Abades; zona Zona andina; código DIVIPOLA 52678; población 29.386 (2025); valor agregado per cápita (real) $ 7,25 (2024); tasa de homicidios 47,6 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 54,4 (2025); cultivos de coca 784 ha (2024); cobertura neta en educación 78,9 % (2024); deserción escolar intraanual 2,43 % (2024); partos institucionales 88,0 % (2020); índice de Desempeño Fiscal 68,9 (2022); medición del Desempeño Municipal 30,6 (2020); dependencia de transferencias 85,8 % (2022); generación de recursos propios 50,9 % (2022); magnitud de la inversión 94,3 % (2022); pobreza multidimensional (IPM) 47,7 % (2018); IPM rural (centros poblados y rural disperso) 61,8 % (2018); brecha urbano-rural del IPM 42,7 (2018); bajo logro educativo 73,1 % (2018); sin acceso a fuente de agua mejorada 25,4 % (2018); inadecuada eliminación de excretas 29,4 % (2018); sin aseguramiento en salud 5,9 % (2018); trabajo informal (privación IPM) 93,9 % (2018); analfabetismo 20,0 % (2018); peso de actividades primarias en el valor agregado 41,4 % (2024p).

### Ficha del municipio de San Bernardo
Datos de San Bernardo. subregión Río Mayo; zona Zona andina; código DIVIPOLA 52685; población 9.190 (2025); valor agregado per cápita (real) $ 5,03 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 54,4 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 68,9 % (2024); deserción escolar intraanual 2,19 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 67,9 (2022); medición del Desempeño Municipal 49,2 (2020); dependencia de transferencias 83,5 % (2022); generación de recursos propios 40,4 % (2022); magnitud de la inversión 93,1 % (2022); pobreza multidimensional (IPM) 59,4 % (2018); IPM rural (centros poblados y rural disperso) 68,9 % (2018); brecha urbano-rural del IPM 33,9 (2018); bajo logro educativo 76,7 % (2018); sin acceso a fuente de agua mejorada 42,5 % (2018); inadecuada eliminación de excretas 18,9 % (2018); sin aseguramiento en salud 8,1 % (2018); trabajo informal (privación IPM) 95,2 % (2018); analfabetismo 17,6 % (2018); peso de actividades primarias en el valor agregado 33,3 % (2024p).

### Ficha del municipio de San Lorenzo
Datos de San Lorenzo. subregión Juanambú; zona Zona andina; código DIVIPOLA 52687; población 18.745 (2025); valor agregado per cápita (real) $ 7,71 (2024); tasa de homicidios 10,7 (2025); tasa de secuestros 5,33 (2025); violencia intrafamiliar (denuncias) 133,4 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 72,9 % (2024); deserción escolar intraanual 2,33 % (2024); partos institucionales 95,8 % (2020); índice de Desempeño Fiscal 65,1 (2022); medición del Desempeño Municipal 43,6 (2020); dependencia de transferencias 91,4 % (2022); generación de recursos propios 37,9 % (2022); magnitud de la inversión 96,2 % (2022); pobreza multidimensional (IPM) 55,3 % (2018); IPM rural (centros poblados y rural disperso) 58,4 % (2018); brecha urbano-rural del IPM 25,7 (2018); bajo logro educativo 80,3 % (2018); sin acceso a fuente de agua mejorada 36,8 % (2018); inadecuada eliminación de excretas 12,7 % (2018); sin aseguramiento en salud 7,0 % (2018); trabajo informal (privación IPM) 93,5 % (2018); analfabetismo 20,7 % (2018); peso de actividades primarias en el valor agregado 57,3 % (2024p).

### Ficha del municipio de San Pablo
Datos de San Pablo. subregión Río Mayo; zona Zona andina; código DIVIPOLA 52693; población 15.378 (2025); valor agregado per cápita (real) $ 6,47 (2024); tasa de homicidios 6,5 (2025); tasa de secuestros 6,50 (2025); violencia intrafamiliar (denuncias) 32,5 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 76,9 % (2024); deserción escolar intraanual 1,40 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 69,2 (2022); medición del Desempeño Municipal 50,6 (2020); dependencia de transferencias 74,6 % (2022); generación de recursos propios 56,1 % (2022); magnitud de la inversión 92,6 % (2022); pobreza multidimensional (IPM) 41,1 % (2018); IPM rural (centros poblados y rural disperso) 51,6 % (2018); brecha urbano-rural del IPM 36,8 (2018); bajo logro educativo 73,0 % (2018); sin acceso a fuente de agua mejorada 41,0 % (2018); inadecuada eliminación de excretas 18,6 % (2018); sin aseguramiento en salud 7,0 % (2018); trabajo informal (privación IPM) 91,5 % (2018); analfabetismo 21,3 % (2018); peso de actividades primarias en el valor agregado 35,4 % (2024p).

### Ficha del municipio de San Pedro de Cartago
Datos de San Pedro de Cartago. subregión Juanambú; zona Zona andina; código DIVIPOLA 52694; población 6.820 (2025); valor agregado per cápita (real) $ 7,65 (2024); tasa de homicidios 14,7 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 88,0 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 65,7 % (2024); deserción escolar intraanual 3,40 % (2024); partos institucionales 50,0 % (2020); índice de Desempeño Fiscal 60,9 (2022); medición del Desempeño Municipal 45,5 (2020); dependencia de transferencias 90,6 % (2022); generación de recursos propios 27,8 % (2022); magnitud de la inversión 89,3 % (2022); pobreza multidimensional (IPM) 54,6 % (2018); IPM rural (centros poblados y rural disperso) 60,2 % (2018); brecha urbano-rural del IPM 46,8 (2018); bajo logro educativo 79,6 % (2018); sin acceso a fuente de agua mejorada 69,6 % (2018); inadecuada eliminación de excretas 67,6 % (2018); sin aseguramiento en salud 5,5 % (2018); trabajo informal (privación IPM) 90,5 % (2018); analfabetismo 23,3 % (2018); peso de actividades primarias en el valor agregado 56,7 % (2024p).

### Ficha del municipio de Sandoná
Datos de Sandoná. subregión Occidente; zona Zona andina; código DIVIPOLA 52683; población 20.804 (2025); valor agregado per cápita (real) $ 6,87 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 163,4 (2025); cultivos de coca 6 ha (2024); cobertura neta en educación 81,2 % (2024); deserción escolar intraanual 2,15 % (2024); partos institucionales 88,9 % (2020); índice de Desempeño Fiscal 68,1 (2022); medición del Desempeño Municipal 50,9 (2020); dependencia de transferencias 90,7 % (2022); generación de recursos propios 61,3 % (2022); magnitud de la inversión 93,3 % (2022); pobreza multidimensional (IPM) 28,9 % (2018); IPM rural (centros poblados y rural disperso) 35,7 % (2018); brecha urbano-rural del IPM 13,9 (2018); bajo logro educativo 70,0 % (2018); sin acceso a fuente de agua mejorada 1,3 % (2018); inadecuada eliminación de excretas 4,8 % (2018); sin aseguramiento en salud 8,9 % (2018); trabajo informal (privación IPM) 91,2 % (2018); analfabetismo 18,8 % (2018); peso de actividades primarias en el valor agregado 35,3 % (2024p).

### Ficha del municipio de Santa Bárbara
Datos de Santa Bárbara. subregión Sanquianga; zona Litoral Pacífico; código DIVIPOLA 52696; población 14.254 (2025); valor agregado per cápita (real) $ 5,30 (2024); tasa de homicidios 14,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 0,0 (2025); cultivos de coca 1.681 ha (2024); cobertura neta en educación 55,2 % (2024); deserción escolar intraanual 1,71 % (2024); partos institucionales 57,9 % (2020); índice de Desempeño Fiscal 69,6 (2022); medición del Desempeño Municipal 41,0 (2020); dependencia de transferencias 78,8 % (2022); generación de recursos propios 33,5 % (2022); magnitud de la inversión 93,8 % (2022); pobreza multidimensional (IPM) 75,1 % (2018); IPM rural (centros poblados y rural disperso) 76,2 % (2018); brecha urbano-rural del IPM 3,0 (2018); bajo logro educativo 76,4 % (2018); sin acceso a fuente de agua mejorada 90,9 % (2018); inadecuada eliminación de excretas 97,0 % (2018); sin aseguramiento en salud 23,8 % (2018); trabajo informal (privación IPM) 95,9 % (2018); analfabetismo 26,0 % (2018); peso de actividades primarias en el valor agregado 44,9 % (2024p).

### Ficha del municipio de Santacruz
Datos de Santacruz. subregión Abades; zona Zona andina; código DIVIPOLA 52699; población 10.646 (2025); valor agregado per cápita (real) $ 4,32 (2024); tasa de homicidios 28,2 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 75,1 (2025); cultivos de coca 747 ha (2024); cobertura neta en educación 61,5 % (2024); deserción escolar intraanual 2,79 % (2024); partos institucionales 57,1 % (2020); índice de Desempeño Fiscal 68,5 (2022); medición del Desempeño Municipal 41,4 (2020); dependencia de transferencias 86,1 % (2022); generación de recursos propios 42,9 % (2022); magnitud de la inversión 91,4 % (2022); pobreza multidimensional (IPM) 65,1 % (2018); IPM rural (centros poblados y rural disperso) 69,6 % (2018); brecha urbano-rural del IPM 29,1 (2018); bajo logro educativo 82,2 % (2018); sin acceso a fuente de agua mejorada 44,5 % (2018); inadecuada eliminación de excretas 40,7 % (2018); sin aseguramiento en salud 10,0 % (2018); trabajo informal (privación IPM) 95,7 % (2018); analfabetismo 18,7 % (2018); peso de actividades primarias en el valor agregado 17,4 % (2024p).

### Ficha del municipio de Sapuyes
Datos de Sapuyes. subregión Sabana; zona Zona andina; código DIVIPOLA 52720; población 7.374 (2025); valor agregado per cápita (real) $ 7,87 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 67,8 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 66,3 % (2024); deserción escolar intraanual 0,60 % (2024); índice de Desempeño Fiscal 64,2 (2022); medición del Desempeño Municipal 27,2 (2020); dependencia de transferencias 91,8 % (2022); generación de recursos propios 31,3 % (2022); magnitud de la inversión 91,5 % (2022); pobreza multidimensional (IPM) 43,0 % (2018); IPM rural (centros poblados y rural disperso) 43,7 % (2018); brecha urbano-rural del IPM 3,5 (2018); bajo logro educativo 80,4 % (2018); sin acceso a fuente de agua mejorada 8,7 % (2018); inadecuada eliminación de excretas 8,3 % (2018); sin aseguramiento en salud 7,1 % (2018); trabajo informal (privación IPM) 94,1 % (2018); analfabetismo 12,5 % (2018); peso de actividades primarias en el valor agregado 44,9 % (2024p).

### Ficha del municipio de Taminango
Datos de Taminango. subregión Cordillera; zona Cordillera; código DIVIPOLA 52786; población 18.438 (2025); valor agregado per cápita (real) $ 6,16 (2024); tasa de homicidios 70,5 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 59,7 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 85,6 % (2024); deserción escolar intraanual 1,80 % (2024); partos institucionales 88,9 % (2020); índice de Desempeño Fiscal 73,5 (2022); medición del Desempeño Municipal 50,1 (2020); dependencia de transferencias 78,3 % (2022); generación de recursos propios 67,0 % (2022); magnitud de la inversión 93,8 % (2022); pobreza multidimensional (IPM) 36,1 % (2018); IPM rural (centros poblados y rural disperso) 40,3 % (2018); brecha urbano-rural del IPM 17,7 (2018); bajo logro educativo 74,2 % (2018); sin acceso a fuente de agua mejorada 16,0 % (2018); inadecuada eliminación de excretas 13,0 % (2018); sin aseguramiento en salud 9,6 % (2018); trabajo informal (privación IPM) 93,9 % (2018); analfabetismo 26,1 % (2018); peso de actividades primarias en el valor agregado 34,9 % (2024p).

### Ficha del municipio de Tangua
Datos de Tangua. subregión Centro; zona Zona andina; código DIVIPOLA 52788; población 14.662 (2025); valor agregado per cápita (real) $ 6,74 (2024); tasa de homicidios 0,0 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 122,8 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 57,2 % (2024); deserción escolar intraanual 0,81 % (2024); partos institucionales 100,0 % (2020); índice de Desempeño Fiscal 69,6 (2022); medición del Desempeño Municipal 56,0 (2020); dependencia de transferencias 80,8 % (2022); generación de recursos propios 54,2 % (2022); magnitud de la inversión 90,5 % (2022); pobreza multidimensional (IPM) 46,0 % (2018); IPM rural (centros poblados y rural disperso) 52,0 % (2018); brecha urbano-rural del IPM 22,5 (2018); bajo logro educativo 79,2 % (2018); sin acceso a fuente de agua mejorada 8,0 % (2018); inadecuada eliminación de excretas 14,7 % (2018); sin aseguramiento en salud 8,1 % (2018); trabajo informal (privación IPM) 89,5 % (2018); analfabetismo 16,0 % (2018); peso de actividades primarias en el valor agregado 50,2 % (2024p).

### Ficha del municipio de Tumaco
Datos de Tumaco. subregión Pacífico Sur; zona Litoral Pacífico; código DIVIPOLA 52835; población 274.765 (2025); valor agregado per cápita (real) $ 6,29 (2024); tasa de homicidios 14,6 (2025); tasa de secuestros 2,18 (2025); violencia intrafamiliar (denuncias) 83,3 (2025); cultivos de coca 31.300 ha (2024); cobertura neta en educación 66,1 % (2024); deserción escolar intraanual 3,83 % (2024); partos institucionales 97,1 % (2020); índice de Desempeño Fiscal 71,6 (2022); medición del Desempeño Municipal 44,6 (2020); dependencia de transferencias 86,4 % (2022); generación de recursos propios 84,1 % (2022); magnitud de la inversión 94,3 % (2022); pobreza multidimensional (IPM) 53,7 % (2018); IPM rural (centros poblados y rural disperso) 63,3 % (2018); brecha urbano-rural del IPM 17,5 (2018); bajo logro educativo 61,7 % (2018); sin acceso a fuente de agua mejorada 58,3 % (2018); inadecuada eliminación de excretas 73,1 % (2018); sin aseguramiento en salud 19,5 % (2018); trabajo informal (privación IPM) 91,6 % (2018); analfabetismo 19,5 % (2018); peso de actividades primarias en el valor agregado 15,8 % (2024p).

### Ficha del municipio de Túquerres
Datos de Túquerres. subregión Sabana; zona Zona andina; código DIVIPOLA 52838; población 47.314 (2025); valor agregado per cápita (real) $ 8,03 (2024); tasa de homicidios 6,3 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 69,7 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 79,6 % (2024); deserción escolar intraanual 1,59 % (2024); partos institucionales 98,7 % (2020); índice de Desempeño Fiscal 68,9 (2022); medición del Desempeño Municipal 53,8 (2020); dependencia de transferencias 89,2 % (2022); generación de recursos propios 59,0 % (2022); magnitud de la inversión 93,8 % (2022); pobreza multidimensional (IPM) 32,5 % (2018); IPM rural (centros poblados y rural disperso) 42,3 % (2018); brecha urbano-rural del IPM 24,2 (2018); bajo logro educativo 71,5 % (2018); sin acceso a fuente de agua mejorada 9,8 % (2018); inadecuada eliminación de excretas 18,8 % (2018); sin aseguramiento en salud 9,1 % (2018); trabajo informal (privación IPM) 93,4 % (2018); analfabetismo 11,7 % (2018); peso de actividades primarias en el valor agregado 39,1 % (2024p).

### Ficha del municipio de Yacuanquer
Datos de Yacuanquer. subregión Centro; zona Zona andina; código DIVIPOLA 52885; población 11.661 (2025); valor agregado per cápita (real) $ 9,38 (2024); tasa de homicidios 8,6 (2025); tasa de secuestros 0,00 (2025); violencia intrafamiliar (denuncias) 137,2 (2025); cultivos de coca 0 ha (2024); cobertura neta en educación 74,1 % (2024); deserción escolar intraanual 1,29 % (2024); partos institucionales 50,0 % (2020); índice de Desempeño Fiscal 62,5 (2022); medición del Desempeño Municipal 41,3 (2020); dependencia de transferencias 88,2 % (2022); generación de recursos propios 41,6 % (2022); magnitud de la inversión 89,2 % (2022); pobreza multidimensional (IPM) 44,2 % (2018); IPM rural (centros poblados y rural disperso) 51,3 % (2018); brecha urbano-rural del IPM 22,6 (2018); bajo logro educativo 73,9 % (2018); sin acceso a fuente de agua mejorada 6,7 % (2018); inadecuada eliminación de excretas 10,9 % (2018); sin aseguramiento en salud 9,0 % (2018); trabajo informal (privación IPM) 88,3 % (2018); analfabetismo 18,1 % (2018); peso de actividades primarias en el valor agregado 60,9 % (2024p).

## Glosario de términos y métodos en palabras sencillas

- **IPM (Índice de Pobreza Multidimensional).** Porcentaje de personas que tienen varias carencias al mismo tiempo en educación, niñez y juventud, trabajo, salud, vivienda y servicios. Por municipio el DANE solo lo publica con el Censo 2018, por eso en el observatorio el IPM municipal es un corte único de 2018. La serie anual que existe es la departamental.
- **Privaciones del IPM.** Cada una de las carencias que forman el IPM, por ejemplo bajo logro educativo, sin acceso a agua mejorada, inadecuada eliminación de excretas, sin aseguramiento en salud, trabajo informal o analfabetismo.
- **Pobreza monetaria.** Porcentaje de personas cuyo ingreso no alcanza para comprar una canasta básica de bienes y servicios. La pobreza extrema usa una canasta solo de alimentos.
- **Coeficiente de Gini.** Medida de desigualdad del ingreso que va de 0 (todos ganan lo mismo) a 1 (una sola persona tiene todo el ingreso).
- **PIB real.** Valor de todo lo que produce la economía en un año, medido a precios de un año base (2015) para quitar el efecto de la inflación.
- **Valor agregado per cápita.** Valor que genera la economía de un municipio dividido entre su población.
- **Tasa por 100.000 habitantes.** Forma de comparar hechos como homicidios entre municipios de distinto tamaño. Es el número de casos dividido entre la población, multiplicado por 100.000.
- **Tasa de desempleo, TGP y TO.** El desempleo es la proporción de personas que buscan trabajo y no lo consiguen. La tasa global de participación (TGP) es la proporción de la población en edad de trabajar que trabaja o busca trabajo. La tasa de ocupación (TO) es la proporción de la población en edad de trabajar que está ocupada.
- **Índice de Desempeño Fiscal (IDF).** Puntaje del DNP de 0 a 100 que mide la salud de las finanzas de cada municipio.
- **Medición del Desempeño Municipal (MDM).** Puntaje del DNP de 0 a 100 que mide la gestión y los resultados de cada municipio.
- **Dependencia de transferencias.** Proporción de los ingresos del municipio que viene de transferencias de la Nación, sobre todo del Sistema General de Participaciones (SGP).
- **DIVIPOLA.** Código del DANE que identifica a cada municipio. Los municipios de Nariño empiezan por 52.
- **MGN.** Marco Geoestadístico Nacional del DANE, de donde salen los límites oficiales de los municipios que usan los mapas.
- **Copia oficial o instantánea.** Copia de las cifras oficiales guardada dentro del observatorio el 27/10/2026, que se usa cuando una fuente no responde en vivo o solo publica sus datos en archivos.
- **Imputación PCHIP.** Forma de rellenar un año faltante en medio de una serie usando una curva suave entre los años vecinos. El observatorio solo la usa en huecos interiores, nunca para inventar años al inicio o al final, y marca esas celdas.
- **Valores atípicos (Tukey y puntaje Z).** Municipios cuyo valor se aleja mucho del resto. Tukey usa los cuartiles y el puntaje Z mide cuántas desviaciones estándar se aleja un valor del promedio.
- **Shapiro-Wilk, Kruskal-Wallis, ANOVA y Spearman.** Shapiro-Wilk revisa si los datos siguen una distribución normal. ANOVA y Kruskal-Wallis revisan si los promedios o las medianas de las subregiones son distintos. Spearman mide qué tan relacionados están dos indicadores según su orden.
- **I de Moran.** Mide si los municipios vecinos se parecen entre sí. Un valor positivo y significativo indica que los valores altos están cerca de otros altos y los bajos cerca de otros bajos.
- **C de Geary.** Otra medida de parecido entre vecinos. Valores menores que 1 indican que los vecinos se parecen.
- **LISA (indicadores locales de asociación espacial).** Versión del I de Moran para cada municipio. Clasifica los municipios en Alto-Alto (zona caliente, el municipio y sus vecinos tienen valores altos), Bajo-Bajo (zona fría), Alto-Bajo y Bajo-Alto (municipios que se salen del patrón de sus vecinos) o No significativo.
- **Matriz de pesos espaciales W.** Define quién es vecino de quién. Queen considera vecinos a los municipios que comparten frontera o un punto, Rook solo a los que comparten frontera, K vecinos a los k municipios más cercanos y distancia inversa da más peso a los más cercanos.
- **Corrección FDR.** Ajuste que evita encontrar zonas calientes por azar cuando se hacen muchas pruebas al mismo tiempo.
- **K-Means, Ward y DBSCAN.** Métodos para agrupar municipios parecidos. K-Means arma k grupos alrededor de centros, Ward une municipios paso a paso en un árbol (dendrograma) y DBSCAN forma grupos según la densidad y puede dejar municipios sin grupo.
- **Silhouette, Calinski-Harabasz y Davies-Bouldin.** Medidas de qué tan bien separados están los grupos. Silhouette va de −1 a 1 y es mejor cuanto más alto.
- **PCA (análisis de componentes principales).** Técnica que resume muchas variables en pocas componentes. El Ranking la usa para construir un índice de desarrollo de 0 a 100.
- **Criterio de Kaiser, KMO y Bartlett.** Kaiser conserva las componentes con valor propio mayor que 1. KMO y Bartlett revisan si las variables están suficientemente relacionadas para que el PCA tenga sentido.
- **MCO con errores robustos.** Regresión lineal clásica, con errores estándar que no dependen de que la varianza sea constante.
- **Ridge, Lasso y ElasticNet.** Regresiones con penalización que evitan sobreajustar. Lasso puede dejar en cero factores poco útiles.
- **SVR, árbol de decisión, Random Forest, Gradient Boosting, k vecinos y red neuronal.** Modelos de machine learning que aprenden relaciones no lineales. Random Forest combina muchos árboles de decisión.
- **Validación cruzada.** Forma de evaluar un modelo con datos que no usó para entrenar, para medir qué tan bien predice de verdad.
- **R² y RMSE.** R² indica qué parte de las diferencias entre municipios explica el modelo, de 0 a 1. RMSE es el error típico de predicción en las unidades del indicador.
- **Breusch-Pagan, RESET de Ramsey y VIF.** Breusch-Pagan revisa si la varianza de los errores cambia, RESET si falta alguna forma no lineal y VIF si los factores están demasiado relacionados entre sí.
- **Regresión por cuantiles.** Estima la relación para municipios con valores bajos, medios o altos del indicador, y no solo para el promedio.
- **Poisson y binomial negativa.** Modelos para conteos, como número de homicidios. La binomial negativa admite más variación que la Poisson.
- **Logit y Probit.** Modelos para resultados de sí o no. En el observatorio estiman la probabilidad de que un municipio esté por encima de la mediana del indicador elegido.
- **Panel de efectos fijos y efectos aleatorios.** Modelos que siguen a los mismos municipios en varios años. Los efectos fijos controlan las características propias de cada municipio que no cambian. La prueba de Hausman ayuda a elegir entre efectos fijos y aleatorios.
- **SAR y SEM.** Modelos espaciales. El SAR incluye el valor de los vecinos como factor y el SEM permite que los errores de los vecinos estén relacionados.
- **ADF.** Prueba de Dickey-Fuller aumentada que revisa si una serie de tiempo tiene raíz unitaria, es decir, si no vuelve a un nivel estable.
- **Cointegración de Johansen.** Revisa si varias series se mueven juntas en el largo plazo.
- **VAR y VECM.** Modelos con varias series de tiempo que se influyen entre sí. El VECM se usa cuando las series están cointegradas.
- **IRF (función impulso respuesta).** Muestra cómo responde una variable, año tras año, a un choque inesperado en otra.
- **FEVD (descomposición de varianza).** Indica qué parte de la incertidumbre de una variable se explica por choques en cada una de las otras.
- **ARIMA y ETS.** Modelos de pronóstico de series de tiempo. ARIMA usa la historia de la serie y sus errores, y ETS usa suavizamiento exponencial con tendencia amortiguada. El observatorio pronostica 5 años con intervalo del 95 %.
- **Simulación Monte Carlo.** Repetir un cálculo muchas veces con valores posibles de los parámetros para obtener un rango de resultados. El Simulador usa 1.000 réplicas.
- **Ley de Okun.** Relación entre crecimiento económico y desempleo. El Simulador la usa para pasar del efecto en valor agregado al efecto en desempleo.
- **Persistencia ρ.** Supuesto del Simulador sobre cuánto del efecto de un año se mantiene al año siguiente. Con ρ = 0 no se acumula y con ρ cercano a 1 se acumula mucho.
- **XAI (inteligencia artificial explicable).** Técnicas que explican por qué un modelo da su resultado. El Diagnóstico usa importancia por permutación, que mide cuánto empeora el modelo al desordenar un factor, y dependencia parcial, que muestra cómo cambia la predicción al mover un factor.
- **Asociación y causalidad.** Todos los modelos del observatorio muestran asociaciones estadísticas. Que un factor vaya de la mano con un resultado no prueba que lo cause.

## Preguntas frecuentes sobre el observatorio

- **¿Quién hizo el observatorio?** Nataly Viteri, Francisco Javier Lagos y Camilo Linares, estudiantes de Economía de la Universidad de Nariño, en el Seminario de Investigación Regional con el docente Julio Riascos, en San Juan de Pasto, 2026.
- **¿Qué territorio cubre?** El departamento de Nariño completo, con sus 13 subregiones y 64 municipios, entre 2005 y 2025 según la disponibilidad de cada serie.
- **¿De dónde salen los datos?** De fuentes oficiales. DANE, DNP, Ministerio de Defensa y Policía Nacional, Ministerio de Educación, Ministerio de Salud, Ministerio de Justicia con UNODC-SIMCI y el Consejo Privado de Competitividad. Los límites municipales salen del MGN del DANE.
- **¿Por qué algunas cifras dicen copia oficial?** Porque cuando una fuente no responde en vivo, o solo publica sus datos en archivos, el observatorio usa una copia de las cifras oficiales guardada el 27/10/2026.
- **¿Por qué el IPM municipal es solo de 2018?** Porque el DANE solo publica el IPM por municipio con el Censo 2018. El observatorio no lo anualiza, porque hacerlo sería inventar datos.
- **¿Por qué el desempleo es de Pasto y no de todo Nariño?** Porque la Gran Encuesta Integrada de Hogares publica tasas anuales confiables para Pasto y su área metropolitana, y no para todo el departamento en la serie larga.
- **¿Cómo veo solo un municipio o una subregión?** En el Panel de control territorial se marcan las subregiones o los municipios, se ajusta el periodo y se pulsa Aplicar filtros.
- **¿Cómo descargo los datos?** Al final de cada pestaña, en el desplegable Descargar datos de esta pestaña (Excel o CSV), se eligen las tablas y el formato, se pulsa Preparar descarga y luego el botón Archivo listo, haga clic para descargarlo.
- **¿Cómo saco un informe en PDF?** Al final de cada pestaña, en el desplegable Informe en PDF de esta pestaña, se eligen las secciones, se pulsa Generar informe y luego el botón Informe listo, haga clic para descargarlo.
- **¿Las predicciones y simulaciones son seguras?** No. Son escenarios y asociaciones con bandas de incertidumbre, útiles para comparar opciones, no predicciones exactas ni pruebas de causalidad.
- **¿Qué relación hay entre el observatorio y la investigación?** La pestaña Investigación presenta el trabajo De la universidad a la informalidad, sobre jóvenes graduados en Pasto. Usa su propia definición de informalidad (no cotizar a pensión) y su propia población, por eso su cifra no se compara con la informalidad oficial de Pasto que muestra el resto del observatorio.

