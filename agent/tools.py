# agent/tools.py — Herramientas del agente KIWI para Keller Williams

import os
import yaml
import logging
from datetime import datetime

logger = logging.getLogger("agentkit")


def cargar_info_negocio() -> dict:
    """Carga la información del negocio desde business.yaml."""
    try:
        with open("config/business.yaml", "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        logger.error("config/business.yaml no encontrado")
        return {}


def obtener_horario() -> dict:
    """Retorna el horario de atención del negocio."""
    info = cargar_info_negocio()
    return {
        "horario": info.get("negocio", {}).get("horario", "No disponible"),
        "esta_abierto": True,
    }


def buscar_en_knowledge(consulta: str) -> str:
    """Busca información relevante en los archivos de /knowledge."""
    resultados = []
    knowledge_dir = "knowledge"

    if not os.path.exists(knowledge_dir):
        return "No hay archivos de conocimiento disponibles."

    for archivo in os.listdir(knowledge_dir):
        ruta = os.path.join(knowledge_dir, archivo)
        if archivo.startswith(".") or not os.path.isfile(ruta):
            continue
        try:
            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()
                if consulta.lower() in contenido.lower():
                    resultados.append(f"[{archivo}]: {contenido[:500]}")
        except (UnicodeDecodeError, IOError):
            continue

    if resultados:
        return "\n---\n".join(resultados)
    return "No encontré información específica sobre eso en mis archivos."


# ── Calificación de leads ──────────────────────────────────────────────────

def registrar_lead(telefono: str, nombre: str, perfil: str, interes: str) -> dict:
    """
    Registra un lead interesado en los servicios de Keller Williams.
    perfil: 'asesor_independiente' | 'equipo' | 'agencia'
    interes: descripción de lo que busca
    """
    lead = {
        "telefono": telefono,
        "nombre": nombre,
        "perfil": perfil,
        "interes": interes,
        "fecha": datetime.utcnow().isoformat(),
        "estado": "nuevo",
    }
    logger.info(f"Lead registrado: {nombre} ({perfil}) — {interes}")
    return lead


def calificar_lead(años_experiencia: int, volumen_mensual: int) -> str:
    """
    Evalúa el nivel de un lead según su experiencia y volumen de negocio.
    Retorna: 'alto', 'medio' o 'bajo'
    """
    if años_experiencia >= 3 and volumen_mensual >= 3:
        return "alto"
    elif años_experiencia >= 1 or volumen_mensual >= 1:
        return "medio"
    return "bajo"


# ── Agenda de reuniones ────────────────────────────────────────────────────

def solicitar_reunion(telefono: str, nombre: str, disponibilidad: str) -> dict:
    """
    Registra una solicitud de reunión de diagnóstico gratuita.
    disponibilidad: texto libre con días/horarios disponibles del lead
    """
    solicitud = {
        "telefono": telefono,
        "nombre": nombre,
        "disponibilidad": disponibilidad,
        "tipo": "diagnostico_gratuito",
        "fecha_solicitud": datetime.utcnow().isoformat(),
        "estado": "pendiente",
    }
    logger.info(f"Reunión solicitada por {nombre} — disponibilidad: {disponibilidad}")
    return solicitud
