"""Inferencia: de un EnvioEntrada validado a un PrediccionSalida validado (B4)."""
from envios.data.features import preparar_fila
from envios.model.cargador import ModeloCargado, cargar_modelo
from envios.schemas import EnvioEntrada, PrediccionSalida

UMBRAL_RIESGO = 0.35
UMBRAL_RETRASO = 0.65


def clasificar_nivel(probabilidad: float) -> str:
    """Devuelve "a_tiempo" si p < 0.35, "riesgo" si p < 0.65 y "retraso_probable" en el resto."""
    if probabilidad < UMBRAL_RIESGO:
        return "a_tiempo"
    elif probabilidad < UMBRAL_RETRASO:
        return "riesgo"
    else:
        return "retraso_probable"

def predecir(entrada: EnvioEntrada, modelo: ModeloCargado | None = None) -> PrediccionSalida:
    """Probabilidad de retraso y nivel. Si no se pasa `modelo`, se carga el de disco."""
    # TODO B4b: usa preparar_fila(...) con los datos de la entrada y la
    #   probabilidad de la clase 1 (retraso). Redondea a 4 decimales.
    if not modelo:
        modelo=cargar_modelo()

    fila=preparar_fila(entrada.model_dump())
    prediction=round(modelo.modelo.predict_proba(fila)[0][1],4)

    return PrediccionSalida(probabilidad_retraso=prediction, nivel=clasificar_nivel(prediction), version_modelo=model.version)