
# Sistema experto

Práctica educativa de diagnóstico mediante reglas y encadenamiento
hacia adelante. No sustituye una valoración médica.

## Ejecutar

pip install experta
python main.py

## Resultados esperados

1. Gripe.
2. Alergia.
3. Gastroenteritis.
4. Sin diagnóstico.
5. Gripe: falta picazón para activar alergia.

Las pruebas adicionales producen COVID-19, resfriado, bronquitis
e infección urinaria.

La prueba de conflicto genera dos diagnósticos: gripe y después
alergia. El orden se establece con salience; un valor mayor tiene
prioridad. Cambiar la posición de los métodos no cambia ese orden.
