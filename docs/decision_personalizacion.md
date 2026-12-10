# Decision de personalizacion

## 1. El problema
La revision del diseño de una estructura para que se ajuste a los criterios y limites indicados en 
las normas vigentes, requiere contar con un formato de respuesta del modelo claro y especifico, 
donde se indique el elemento o parte de estructura calificada junto a su grado de cumplimiento o no 
de lo indicado en la normativa

## 2. Resultado del metodo de decision
- RAG: 5 puntos
- PEFT: 5 puntos
- Fine-tuning completo: 1 puntos

**Empate entre: RAG, PEFT**

## 3. Tecnica elegida y por que
Se propone usar ambas tecnicas en forma combinada, ya que por una parte se requiere complementar 
la pregunta sobre el estado de un elemento o parte en estudio con los criterios y limites de diseño 
indicados en las normas vigentes. En general los criterios y limites indicados en las normas van 
cambiando en el tiempo, por la aparicion de nuevos materiales, nuevas herramientas de calculo y 
mas datos de desempeño de las estructuras frente a eventos nuevos en particular sismicos. Junto a 
la complementación de la consulta con informacion relevante especifica, que mejora el conocimiento 
del modelo, se requiere que este responda de una forma puntual y clara que permita concluir si el 
diseño es viable o no normativamente. 

## 4. Que necesitarias para ejecutarla
Se requiere contar con un corpus donde se incorpore los criterios y limites indicados en las normas 
especificas, relativas a los tipos de elementos y partes de estructuras que deben ser calificadas en su diseño. 
Este corpus se extraera desde la normativa y requiere un trabajo de recoleccion, extraccion y revision muy 
intenso ya que sera la parte vital del conocimiento entregado al modelo en el momento de la consulta.
Para el entrenamiento de los adapter de la tecnica PEFT, se requiere contar con un dataset con consultas 
de diseño tipicas a realizar al modelo junto a las respuestas esperadas exactas y en el formato especifico 
que se requiere.