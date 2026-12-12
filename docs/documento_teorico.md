# Pronóstico de Demanda Mensual con Holt-Winters

**Gisela Yamilet Cruz Herrera**
Actuaría y Ciencia de Datos — Universidad Michoacana de San Nicolás de Hidalgo (UMSNH)
Documento teórico y metodológico — Portafolio Profesional en GitHub

## Resumen

Pronóstico de ventas mensuales a 6 meses con suavizamiento exponencial de Holt-Winters (nivel, tendencia y estacionalidad) implementado desde cero, validado contra el método ingenuo estacional con MAE, RMSE y MAPE.

## 1. Porqué: problemática y contexto

Comprar inventario, contratar personal y planear flujo de efectivo exige anticipar la demanda. Cuando la serie tiene tendencia y estacionalidad (por ejemplo, ventas que crecen cada año y se disparan en diciembre), promediar el pasado subestima los meses fuertes y sobreestima los débiles, generando faltantes o sobreinventario.

## 2. Para qué: objetivo e impacto

Construir un pronóstico mensual que separe nivel, tendencia y patrón estacional, seleccionar sus parámetros con validación fuera de muestra y medir su error frente a una referencia simple antes de confiar en él.

El impacto es operativo: un pronóstico con error porcentual bajo permite ajustar compras y presupuesto mes a mes en lugar de reaccionar cuando el problema ya ocurrió.

## 3. Cómo: marco teórico

### Suavizamiento exponencial de Holt-Winters

El método mantiene tres componentes que se actualizan cada mes: el nivel (valor base de la serie), la tendencia (crecimiento por periodo) y un índice estacional para cada mes del año. Cada componente se actualiza como promedio ponderado entre la observación nueva y la estimación anterior, con pesos alfa (nivel), beta (tendencia) y gamma (estacionalidad) entre 0 y 1. El pronóstico a h meses es: nivel + h × tendencia + índice estacional del mes correspondiente.

### Validación y métricas de error

Un pronóstico solo es creíble si se evalúa en datos que no se usaron para ajustarlo. Aquí se reservan los últimos 12 meses como validación y se comparan dos métodos: Holt-Winters y el ingenuo estacional (predecir el mismo mes del año anterior). Las métricas son MAE (error absoluto medio, en pesos), RMSE (penaliza más los errores grandes) y MAPE (error porcentual medio, comparable entre series).

## 4. Metodología paso a paso

1. Generación de una serie sintética reproducible de 72 meses (2021-2026) con tendencia creciente, estacionalidad anual y ruido, con semilla fija.
2. Separación de los últimos 12 meses como conjunto de validación.
3. Búsqueda en rejilla de alfa, beta y gamma minimizando el MAPE de validación.
4. Comparación contra el método ingenuo estacional en el mismo periodo de validación.
5. Reajuste con la serie completa y pronóstico de los siguientes 6 meses.
6. Exportación del pronóstico a outputs/pronostico.csv.

## 5. Datos y variables

Archivo `data/ventas_mensuales.csv`. Datos sintéticos reproducibles con semilla fija, generados para este portafolio con estructura y relaciones realistas; no contienen información personal.

| Variable | Descripción |
|---|---|
| `mes` | Mes de la observación (AAAA-MM) |
| `ventas` | Ventas mensuales (MXN) |

## 6. Resultados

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

## 7. Interpretación

En los 12 meses de validación, Holt-Winters obtiene un MAPE de 3.31% frente a 10.08% del método ingenuo estacional, una reducción del error porcentual de 67.16%. Esto confirma que modelar nivel, tendencia y estacionalidad aporta valor real sobre simplemente repetir el año anterior.

Los parámetros seleccionados (alfa=0.1, beta=0.1, gamma=0.1) indican cuánto peso da el método a las observaciones recientes en cada componente. El pronóstico a 6 meses reproduce el patrón estacional esperado y la tendencia creciente de la serie, con valores entre $721,483.06 y $836,610.87.

El pronóstico debe actualizarse cada mes al incorporar la venta real: Holt-Winters está diseñado para ese uso continuo, y monitorear el MAPE permite detectar cambios estructurales en la demanda.

## 8. Limitaciones

- Los datos son sintéticos y reproducibles (semilla fija documentada en el código de generación del portafolio): reproducen estructura y relaciones realistas para demostrar la metodología, pero ningún resultado debe usarse para decisiones reales sin recalibrar con datos de la institución.
- El análisis es univariado por segmento o con un solo modelo base; con datos reales convendría contrastar modelos alternativos (por ejemplo, modelos lineales generalizados en tarificación o métodos de machine learning en scoring) y validar estabilidad temporal.
- No se incorporan variables externas (macroeconomía, precios de la competencia, cambios regulatorios) que en la práctica pueden mover los resultados.

## 9. Conclusiones

El proyecto cumple su objetivo con un procedimiento reproducible de principio a fin: cualquier persona puede clonar el repositorio, ejecutar un solo comando y obtener exactamente los resultados reportados en este documento. La metodología es la misma que se aplica en la práctica profesional del área, y el paso siguiente natural sería recalibrarla con datos reales de una institución.

## Referencias

- Hyndman, R. J. y Athanasopoulos, G. (2021). Forecasting: Principles and Practice (3.ª ed.). OTexts.
- Holt, C. C. (2004). Forecasting seasonals and trends by exponentially weighted moving averages. International Journal of Forecasting, 20(1), 5-10.
- Winters, P. R. (1960). Forecasting sales by exponentially weighted moving averages. Management Science, 6(3), 324-342.
