# Sistema experto

Proyecto educativo que simula un sistema de diagnóstico utilizando reglas y el método de encadenamiento hacia adelante. Su finalidad es mostrar cómo funciona un sistema experto. No reemplaza una evaluación médica profesional.

## Instrucciones de ejecución

Instalar la librería necesaria:

```bash
pip install experta
```

Ejecutar el programa:

```bash
python main.py
```

## Resultados esperados

1. Diagnóstico de gripe.
2. Diagnóstico de alergia.
3. Diagnóstico de gastroenteritis.
4. Caso sin diagnóstico.
5. Gripe: no se cumple la condición de picazón necesaria para identificar una alergia.

Las pruebas complementarias permiten obtener otros posibles diagnósticos, como COVID-19, resfriado común, bronquitis e infección urinaria.

En la prueba de conflicto se generan dos diagnósticos: primero gripe y posteriormente alergia. Este orden se controla mediante el parámetro `salience`, que determina la prioridad de ejecución de las reglas. Un valor más alto indica mayor prioridad. Modificar el orden en que se encuentran los métodos no altera esta prioridad.
