# Radar de obra pública

**¿Qué obras públicas de Colombia se van a alargar, cuáles van a pedir más plata y dónde conviene revisar primero?**

### [Abrir el tablero interactivo](https://mafelml9.github.io/prorrogas-obra-secop/)

[![Tablero: 61 de cada 100 obras se prorrogaron](img/tablero.png)](https://mafelml9.github.io/prorrogas-obra-secop/)

> **In short:** I analyzed 18,916 Colombian public works contracts (2021–2023) and built a risk model and an interactive dashboard that flag, on signing day, which ones are most likely to need a time extension or extra budget. Among the 20% ranked as riskiest, 82% were in fact extended, against 56% overall.

## El problema

Cuando una obra se alarga, le cuesta a la entidad, a la interventoría y a la aseguradora que expidió la garantía. Nadie alcanza a revisar todos los contratos con el mismo detalle. Este proyecto ayuda a decidir **por dónde empezar**.

## Lo que encontré

| | |
|---|---|
| **61 %** | de las obras con historia completa se prorrogó |
| **33 %** | tuvo adición, como mínimo |
| **19 %** | sigue abierta en SECOP más de 6 meses después de su fecha final |

1. **El tamaño pesa más que el sector.** Se prorroga el 31 % de las obras con presupuesto de hasta 50 millones y el 82 % de las de más de 1.500 millones.
2. **Prorrogar y adicionar son riesgos distintos.** Las vías rurales son las que más se prorrogan (69 %) y las que menos se adicionan (12 %). Alumbrado público es el que más se adiciona (47 %).
3. **Muchas adiciones paran justo en el tope legal.** El 23 % aumentó el contrato entre 45 % y 50 %. La Ley 80 no deja pasar del 50 %.
4. **La causa casi nunca queda escrita.** Solo se pudo identificar en el 14 % de los contratos prorrogados o suspendidos. Entre esos, las más comunes son obras no previstas (48 %) y lluvias (40 %).
5. **Cero prórrogas puede ser falta de datos.** 36 de las 138 entidades comparadas tienen 30 % o más de sus contratos sin cerrar, y no se pueden calificar.

![Prórrogas, adiciones y contratos sin cerrar por sector](img/sectores.png)

## El modelo

Aprende con contratos firmados en 2021 y 2022, y se examina con 5.782 contratos de 2023 que nunca vio.

| Si solo se puede revisar 1 de cada 5 contratos | Cuántos sí se prorrogaron |
|---|---|
| Escogiendo al azar | 56 % |
| Mirando solo el presupuesto | 78 % |
| **Con el modelo** (AUC 0,74) | **82 %** |

- **Usa solo lo que se sabe el día de la firma.** Con la duración que muestra SECOP sube a 92 %, pero es una trampa: ese dato se actualiza después de la prórroga.
- **El tablero usa una versión más sencilla**, una regresión logística que acierta 81 % y permite ver cuánto pesa cada dato.
- **No atina igual en todos los sectores.** En vías rurales dijo 64 % y en 2023 fue 50 %.

![Riesgo estimado y real por sector en 2023](img/modelo_por_sector.png)

## Los cuadernos

| Cuaderno | Pregunta que responde |
|---|---|
| [1 · Los datos](01_conocer_los_datos.ipynb) | ¿Puedo confiar en la información de SECOP? |
| [2 · Sectores y causas](02_prorrogas_por_tipo_de_obra.ipynb) | ¿Qué obras se alargan, cuáles se adicionan y por qué? |
| [3 · El modelo](03_modelo_de_riesgo.ipynb) | ¿Qué contratos revisaría primero? |
| [4 · Entidades](04_riesgo_por_entidad.ipynb) | ¿Qué entidades se prorrogan más de lo esperado para sus obras? |

## Cómo correrlo

```
pip install -r requirements.txt
python descargar_datos.py
```

`descargar_datos.py` crea `datos_secop.zip`, que necesita el cuaderno 2. Los cuadernos 3 y 4 usan `datos_modelo.csv`, que ya está aquí. Para actualizar el tablero, corre el cuaderno 4 y luego `python tablero.py`.

Los textos originales de SECOP pueden traer nombres de personas, así que el repositorio no incluye las tablas completas.

## Lo que este proyecto no dice

- **No mide incumplimiento.** Una prórroga puede estar bien justificada.
- **No califica contratistas ni dice a quién afianzar.** En una garantía de cumplimiento el riesgo es el contratista, y aquí no se evalúa a ninguno.
- **Solo ve lo que cada entidad registró en SECOP.** Una prórroga que no se subió no aparece.
- **El sector sale de palabras clave.** En una revisión de 60 contratos, cerca de 9 de cada 10 quedaron bien.

## Fuente

Colombia Compra Eficiente, SECOP II, en [datos.gov.co](https://www.datos.gov.co): Contratos Electrónicos, Modificaciones a contratos, Suspensiones de Contratos, Adiciones y Procesos de Contratación. Datos descargados el 28 de diciembre de 2026.

**Herramientas:** Python, SQL (SoQL), pandas, scikit-learn, matplotlib, HTML y JavaScript.
