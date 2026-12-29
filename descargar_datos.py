"""Descarga de datos.gov.co los datos que usa el cuaderno 2 y crea datos_secop.zip.

Uso: python descargar_datos.py     (tarda unos minutos)

Los textos originales de SECOP pueden traer nombres de personas, por eso este
repositorio no los republica: cada quien los baja de la fuente oficial.
"""
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import urlopen

import pandas as pd

CONTRATOS, MODIFICACIONES = "jbjy-vk9h", "u8cx-r425"
SUSPENSIONES, ADICIONES = "u99c-7mfm", "cb9c-h8sn"
PROCESOS = "p6dx-8zbt"


def consultar(base, consulta, intentos=6):
    """Manda una consulta SQL al portal. Si el portal se cae, espera y reintenta."""
    url = f"https://www.datos.gov.co/resource/{base}.csv?" + urlencode({"$query": consulta})
    for intento in range(1, intentos + 1):
        try:
            with urlopen(url, timeout=60) as respuesta:      # si no responde en un minuto, lo intenta otra vez
                return pd.read_csv(respuesta, low_memory=False)
        except (URLError, HTTPException, TimeoutError, ConnectionError):
            if intento == intentos:
                raise
            time.sleep(5 * intento)


def por_lotes(base, columnas, ids, filtro="", tamano=150, llave="id_contrato"):
    """Pide los registros de muchos contratos, de a pocos por consulta."""
    def un_lote(lote):
        lista = ", ".join(f"'{x}'" for x in lote)
        return consultar(base, f"select {columnas} where {llave} in ({lista}) {filtro} limit 50000")

    lotes = [ids[i:i + tamano] for i in range(0, len(ids), tamano)]
    with ThreadPoolExecutor(4) as grupo:
        return pd.concat(grupo.map(un_lote, lotes)).drop_duplicates()


contratos = consultar(CONTRATOS, """
    select id_contrato, proceso_de_compra, nombre_entidad, nit_entidad, departamento, orden,
           modalidad_de_contratacion, estado_contrato, duraci_n_del_contrato, es_grupo,
           fecha_de_firma, fecha_de_fin_del_contrato, valor_del_contrato, valor_pagado, objeto_del_contrato
    where tipo_de_contrato = 'Obra' and fecha_de_firma >= '2021-01-01' and fecha_de_firma < '2024-01-01'
    order by id_contrato limit 50000""")
ids = contratos["id_contrato"].tolist()
print("Contratos de obra:", len(ids))

tablas = {
    "contratos": contratos,
    "procesos": por_lotes(
        PROCESOS, "id_del_portafolio, precio_base, duracion, unidad_de_duracion, valor_total_adjudicacion",
        contratos["proceso_de_compra"].dropna().unique().tolist(), llave="id_del_portafolio"),
    "modificaciones": por_lotes(
        MODIFICACIONES,
        "id_contrato, identificador_modificacion, fecha_de_aprobacion, dias_extendidos, valor_modificacion, proposito_modificacion",
        ids, "and estado_modificacion = 'Publicado'"),
    "suspensiones": por_lotes(
        SUSPENSIONES, "id_contrato, tipo, fecha_de_aprobacion, proposito_de_la_modificacion", ids
    ).rename(columns={"proposito_de_la_modificacion": "proposito_modificacion"}),
    "adiciones": por_lotes(
        ADICIONES, "id_contrato, fecharegistro, tipo", ids, "and tipo = 'Adicion en el valor'"),
}

with zipfile.ZipFile("datos_secop.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for nombre, tabla in tablas.items():
        z.writestr(f"{nombre}.csv", tabla.to_csv(index=False))
        print(f"{nombre}: {len(tabla)} filas")
