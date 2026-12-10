"""
- `datalib/stats.py`:
- `mean(data, key)`: Función para calcular la media de los valores numéricos de una clave específica en una lista
  de diccionarios.
- `median(data, key)`: Función para calcular la mediana de los valores numéricos de una clave específica en una
  lista de diccionarios."""

import numpy as np

def mean(data, key):
  values = []
  for row in data:
    values.append(float(row[key]))
  return np.mean(values)


def median(data, key):
  values = []
  for row in data:
    values.append(float(row[key]))
  return np.median(values)