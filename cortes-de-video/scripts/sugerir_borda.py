"""Sugere uma borda de corte próxima de uma pausa, sem modificar a mídia."""

import argparse
import json
import math
from pathlib import Path
import re
import subprocess


def sugerir(log, inicio, duracao, alvo, minimo):
    pausas = []
    aberto = None
    for tipo, valor in re.findall(r"silence_(start|end):\s*(-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)", log):
        t = min(duracao, max(0, float(valor)))
        if tipo == "start":
            aberto = t
        elif aberto is not None:
            pausas.append((aberto, t))
            aberto = None
    if aberto is not None:
        pausas.append((aberto, duracao))
    candidatos = [(inicio + a, inicio + b) for a, b in pausas if b - a >= minimo - 1e-6]
    if not candidatos:
        return None
    a, b = min(candidatos, key=lambda par: (abs(sum(par) / 2 - alvo), par[0]))
    return {"inicio_pausa": round(a, 6), "fim_pausa": round(b, 6),
            "sugestao": round((a + b) / 2, 6)}


def executar(cmd):
    retorno = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    if retorno.returncode:
        raise ValueError(retorno.stderr.strip().splitlines()[-1] if retorno.stderr.strip() else "falha de inspeção")
    return retorno


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("midia", type=Path)
    p.add_argument("alvo", type=float)
    p.add_argument("--janela", type=float, default=.35, help="raio em segundos")
    p.add_argument("--limiar-db", type=float, default=-35)
    p.add_argument("--minimo", type=float, default=.08)
    a = p.parse_args()
    if (not all(math.isfinite(v) for v in (a.alvo, a.janela, a.limiar_db, a.minimo))
            or a.alvo < 0 or not 0 < a.janela <= 5 or not -100 <= a.limiar_db < 0
            or not 0 < a.minimo <= 2 * a.janela or not a.midia.is_file()):
        p.exit(2, "Entrada inválida: use arquivo local e limites finitos.\n")
    try:
        fonte = str(a.midia.resolve())
        probe = executar(["ffprobe", "-v", "error", "-select_streams", "a:0",
                          "-show_entries", "stream=index:format=duration", "-of", "json", fonte])
        dados = json.loads(probe.stdout)
        total = float(dados["format"]["duration"])
        if not dados.get("streams") or not math.isfinite(total) or not 0 <= a.alvo < total:
            raise ValueError("mídia sem áudio ou alvo fora do arquivo")
        inicio = max(0, a.alvo - a.janela)
        duracao = min(total, a.alvo + a.janela) - inicio
        cmd = ["ffmpeg", "-nostdin", "-hide_banner", "-ss", str(inicio), "-i", fonte,
               "-map", "0:a:0", "-af",
               f"atrim=duration={duracao},silencedetect=noise={a.limiar_db}dB:d={a.minimo}",
               "-t", str(duracao), "-f", "null", "-"]
        resultado = sugerir(executar(cmd).stderr, inicio, duracao, a.alvo, a.minimo)
    except (OSError, ValueError, KeyError, subprocess.TimeoutExpired) as erro:
        p.exit(2, f"Inspeção indisponível: {erro}\n")
    print(json.dumps({"alvo": a.alvo, "candidato": resultado, "requer_escuta": True}, ensure_ascii=False))
    return 0 if resultado else 1


if __name__ == "__main__":
    raise SystemExit(main())
