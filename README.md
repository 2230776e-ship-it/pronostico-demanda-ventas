# Pronóstico de Demanda Mensual con Holt-Winters

**Autora:** Gisela Yamilet Cruz Herrera — Actuaría y Ciencia de Datos, Universidad Michoacana de San Nicolás de Hidalgo (UMSNH)

## Resumen ejecutivo

Pronóstico de ventas mensuales a 6 meses con suavizamiento exponencial de Holt-Winters (nivel, tendencia y estacionalidad) implementado desde cero, validado contra el método ingenuo estacional con MAE, RMSE y MAPE.

## Resultados clave

| Indicador | Valor |
|---|---|
| Serie histórica | 2021-01 a 2026-12 (72 meses) |
| Parámetros elegidos | alfa=0.1, beta=0.1, gamma=0.1 |
| MAPE validación Holt-Winters | 3.31% |
| MAPE validación ingenuo estacional | 10.08% |
| MAE / RMSE Holt-Winters | $28,079.23 / $47,547.01 |
| MAE / RMSE ingenuo estacional | $78,036.30 / $92,162.88 |
| Pronóstico 2027-01 | $726,197.58 |
| Pronóstico 2027-02 | $721,483.06 |
| Pronóstico 2027-03 | $781,272.63 |
| Pronóstico 2027-04 | $780,069.83 |
| Pronóstico 2027-05 | $820,021.49 |
| Pronóstico 2027-06 | $836,610.87 |

## Estructura del repositorio

```
.
├── README.md                  <- este archivo
├── requirements.txt           <- dependencias (solo matplotlib opcional)
├── data/
│   └── ventas_mensuales.csv            <- datos de entrada
├── docs/
│   ├── documento_teorico.pdf  <- justificación, marco teórico y metodología
│   └── documento_teorico.md   <- misma versión en Markdown
├── src/
│   └── pronostico_demanda.py          <- código principal
└── outputs/                   <- resultados generados al ejecutar
```

## Requisitos

- Python 3.10 o superior. El código usa únicamente la biblioteca estándar.
- Opcional: `matplotlib` para generar la gráfica en `outputs/` (`pip install -r requirements.txt`).

## Cómo ejecutarlo

Desde la raíz del repositorio:

```bash
python src/pronostico_demanda.py
```

El programa lee `data/ventas_mensuales.csv` con rutas relativas, imprime los resultados en pantalla y guarda en `outputs/` los archivos `resultados.txt`, `resultados.json` y las tablas/gráficas del proyecto. No requiere rutas locales ni configuración adicional.

## Datos

Archivo `data/ventas_mensuales.csv`. Datos sintéticos reproducibles con semilla fija, generados para este portafolio con estructura realista; no contienen información personal.

| Variable | Descripción |
|---|---|
| `mes` | Mes de la observación (AAAA-MM) |
| `ventas` | Ventas mensuales (MXN) |

## Metodología (resumen)

1. Generación de una serie sintética reproducible de 72 meses (2021-2026) con tendencia creciente, estacionalidad anual y ruido, con semilla fija.
2. Separación de los últimos 12 meses como conjunto de validación.
3. Búsqueda en rejilla de alfa, beta y gamma minimizando el MAPE de validación.
4. Comparación contra el método ingenuo estacional en el mismo periodo de validación.
5. Reajuste con la serie completa y pronóstico de los siguientes 6 meses.
6. Exportación del pronóstico a outputs/pronostico.csv.

El detalle completo (porqué, para qué y cómo), el marco teórico con fórmulas, la interpretación de resultados y las limitaciones están en [`docs/documento_teorico.pdf`](docs/documento_teorico.pdf).

## Limitaciones

- Los datos son sintéticos y reproducibles (semilla fija documentada en el código de generación del portafolio): reproducen estructura y relaciones realistas para demostrar la metodología, pero ningún resultado debe usarse para decisiones reales sin recalibrar con datos de la institución.
- El análisis es univariado por segmento o con un solo modelo base; con datos reales convendría contrastar modelos alternativos (por ejemplo, modelos lineales generalizados en tarificación o métodos de machine learning en scoring) y validar estabilidad temporal.
- No se incorporan variables externas (macroeconomía, precios de la competencia, cambios regulatorios) que en la práctica pueden mover los resultados.
