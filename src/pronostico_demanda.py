#!/usr/bin/env python3
"""
Pronostico de demanda mensual con suavizamiento exponencial de Holt-Winters
(aditivo, implementado desde cero) comparado contra el metodo ingenuo estacional.
Autor: Gisela Yamilet Cruz Herrera
Lee data/ventas_mensuales.csv, valida con los ultimos 12 meses, pronostica los
siguientes 6 meses y guarda resultados en outputs/. Solo biblioteca estandar;
matplotlib es opcional y solo se usa para la grafica.
"""
import csv, json, math
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
DATA = BASE / "data" / "ventas_mensuales.csv"
OUT = BASE / "outputs"
PERIODO = 12
HORIZONTE = 6

def cargar():
    with open(DATA, newline="", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    return [f["mes"] for f in filas], [float(f["ventas"]) for f in filas]

def holt_winters(y, alfa, beta, gamma, horizonte):
    """Holt-Winters aditivo: nivel, tendencia y estacionalidad."""
    nivel = sum(y[:PERIODO])/PERIODO
    tendencia = (sum(y[PERIODO:2*PERIODO])/PERIODO - nivel)/PERIODO
    estacional = [y[i]-nivel for i in range(PERIODO)]
    for t in range(PERIODO, len(y)):
        s = estacional[t % PERIODO]
        nivel_prev = nivel
        nivel = alfa*(y[t]-s) + (1-alfa)*(nivel+tendencia)
        tendencia = beta*(nivel-nivel_prev) + (1-beta)*tendencia
        estacional[t % PERIODO] = gamma*(y[t]-nivel) + (1-gamma)*s
    return [nivel + h*tendencia + estacional[(len(y)+h-1) % PERIODO]
            for h in range(1, horizonte+1)]

def metricas(real, estimado):
    errores = [r-e for r, e in zip(real, estimado)]
    mae = sum(abs(e) for e in errores)/len(errores)
    rmse = math.sqrt(sum(e*e for e in errores)/len(errores))
    mape = sum(abs(e)/r for e, r in zip(errores, real))/len(real)
    return {"mae": round(mae, 2), "rmse": round(rmse, 2), "mape": round(mape, 4)}

def buscar_parametros(y_ent, y_val):
    """Busqueda en rejilla que minimiza el MAPE de validacion."""
    mejor = None
    for alfa in [0.1, 0.3, 0.5, 0.7, 0.9]:
        for beta in [0.05, 0.1, 0.3, 0.5]:
            for gamma in [0.1, 0.3, 0.5, 0.7, 0.9]:
                est = holt_winters(y_ent, alfa, beta, gamma, len(y_val))
                mape = metricas(y_val, est)["mape"]
                if mejor is None or mape < mejor[0]:
                    mejor = (mape, alfa, beta, gamma)
    return mejor[1], mejor[2], mejor[3]

def meses_siguientes(ultimo, n):
    anio, mes = int(ultimo[:4]), int(ultimo[5:7])
    salida = []
    for _ in range(n):
        mes += 1
        if mes > 12:
            mes, anio = 1, anio+1
        salida.append(f"{anio}-{mes:02d}")
    return salida

def grafica(meses, y, meses_pron, pronostico):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return
    plt.figure(figsize=(9, 4.5))
    plt.plot(meses, y, label="Ventas observadas")
    plt.plot(meses_pron, pronostico, marker="o", label="Pronostico Holt-Winters")
    plt.xticks(meses[::6] + meses_pron, rotation=45, ha="right")
    plt.ylabel("Ventas (MXN)"); plt.title("Pronostico de demanda mensual")
    plt.legend(); plt.grid(alpha=0.3); plt.tight_layout()
    plt.savefig(OUT/"pronostico.png", dpi=150); plt.close()

def main():
    OUT.mkdir(exist_ok=True)
    meses, y = cargar()
    y_ent, y_val = y[:-12], y[-12:]
    alfa, beta, gamma = buscar_parametros(y_ent, y_val)
    est_val = holt_winters(y_ent, alfa, beta, gamma, 12)
    ingenuo = y[-24:-12]  # mismo mes del anio anterior
    m_hw, m_ing = metricas(y_val, est_val), metricas(y_val, ingenuo)
    pronostico = holt_winters(y, alfa, beta, gamma, HORIZONTE)
    meses_pron = meses_siguientes(meses[-1], HORIZONTE)
    resultados = {"meses_historicos": len(y), "desde": meses[0], "hasta": meses[-1],
                  "parametros": {"alfa": alfa, "beta": beta, "gamma": gamma},
                  "validacion_holt_winters": m_hw, "validacion_ingenuo_estacional": m_ing,
                  "pronostico": [{"mes": m, "ventas_estimadas": round(v, 2)}
                                 for m, v in zip(meses_pron, pronostico)]}
    (OUT/"resultados.json").write_text(json.dumps(resultados, indent=2, ensure_ascii=False),
                                       encoding="utf-8")
    with open(OUT/"pronostico.csv", "w", newline="", encoding="utf-8") as f:
        esc = csv.writer(f); esc.writerow(["mes", "ventas_estimadas"])
        for m, v in zip(meses_pron, pronostico):
            esc.writerow([m, round(v, 2)])
    grafica(meses, y, meses_pron, pronostico)
    lineas = ["PRONOSTICO DE DEMANDA MENSUAL - RESULTADOS",
              f"Serie: {meses[0]} a {meses[-1]} ({len(y)} meses)",
              f"Parametros Holt-Winters: alfa={alfa} beta={beta} gamma={gamma}",
              f"Validacion (ultimos 12 meses) Holt-Winters: MAPE={m_hw['mape']:.2%} "
              f"MAE=${m_hw['mae']:,.2f} RMSE=${m_hw['rmse']:,.2f}",
              f"Validacion ingenuo estacional: MAPE={m_ing['mape']:.2%} "
              f"MAE=${m_ing['mae']:,.2f} RMSE=${m_ing['rmse']:,.2f}",
              "Pronostico a 6 meses:"] + \
             [f"  {m}: ${v:,.2f}" for m, v in zip(meses_pron, pronostico)]
    (OUT/"resultados.txt").write_text("\n".join(lineas)+"\n", encoding="utf-8")
    print("\n".join(lineas))

if __name__ == "__main__":
    main()
