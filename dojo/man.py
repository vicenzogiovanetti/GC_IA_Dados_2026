import requests

ARENA = "https://qz489507-8080.brs.devtunnels.ms"
TEAM_KEY = "CALD"  # 4 a 40 caracteres, única. Guarde!
avatar
HEADERS = {
    "Content-Type": "application/json",
    "X-Team-Key": "CALD",
    "X-Tunnel-Skip-AntiPhishing-Page": "true",
}

equipe = {
    "nome": "caldeirafriends",
    "teamKey": "CALD",
    "lutadores": [
        {
            "nome": "JUNKOOK",
            "elemento": "AR",
            "habilidades": {"FORCA": 85, "VELOCIDADE": 100, "STAMINA": 70,
                            "INTELIGENCIA": 60, "DOMINIO_TECNICA": 50},
            "ordemCombate": ["FORCA", "VELOCIDADE", "STAMINA"],
        },
        {
            "nome": "JIMIN",
            "elemento": "TERRA",
            "habilidades": {"FORCA": 100, "VELOCIDADE": 60, "STAMINA": 85,
                            "INTELIGENCIA": 50, "DOMINIO_TECNICA": 70},
            "ordemCombate": ["INTELIGENCIA", "STAMINA", "DOMINIO_TECNICA"],
        },
        {
            "nome": "MORTEIRO",
            "elemento": "FOGO",
            "habilidades": {"FORCA": 85, "VELOCIDADE": 70, "STAMINA": 100,
                            "INTELIGENCIA": 60, "DOMINIO_TECNICA": 50},
            "ordemCombate": ["STAMINA", "FORCA", "DOMINIO_TECNICA"],
        },
    ],
}


def cadastrar():
    r = requests.post(f"{ARENA}/api/equipes", json=equipe, headers=HEADERS)
    print(r.status_code, r.json())  # anote os ids!


def trocar_ordem(id_lutador, ordem):
    r = requests.put(f"{ARENA}/api/lutadores/{id_lutador}/ordem-combate",
                     json=ordem, headers=HEADERS)
    print(r.status_code, r.json())


def atualizar_lutador(id_lutador, ficha):
    r = requests.put(f"{ARENA}/api/lutadores/{id_lutador}",
                     json=ficha, headers=HEADERS)
    print(r.status_code, r.json())


if __name__ == "__main__":
    cadastrar()
    # depois, com os ids em mãos:
    # trocar_ordem(1, ["INTELIGENCIA", "FORCA", "STAMINA"])
    # atualizar_lutador(1, equipe["lutadores"][0])