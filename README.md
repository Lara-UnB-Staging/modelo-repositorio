# Nome do projeto

[![Qualidade LARA](https://github.com/Lara-UnB-Staging/modelo-repositorio/actions/workflows/qualidade.yml/badge.svg)](https://github.com/Lara-UnB-Staging/modelo-repositorio/actions/workflows/qualidade.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/Lara-UnB-Staging/modelo-repositorio/badge)](https://scorecard.dev/viewer/?uri=github.com/Lara-UnB-Staging/modelo-repositorio)

Em duas ou três frases: o que este projeto faz, para quê e para quem. Exemplo: "Lê os dados de um sensor IMU YostLab
3-Space pela USB e publica a orientação em um tópico ROS 2, para uso no controle do triciclo do Projeto EMA."

| | |
|---|---|
| **Contexto no LARA** | projeto, linha de pesquisa ou disciplina a que pertence |
| **Responsável** | nome e contato de quem responde pelo repositório |
| **Situação** | ativo · concluído · arquivado |
| **Trabalho relacionado** | TCC, dissertação, tese ou artigo (link) |

## Como instalar

Do zero, em um computador limpo:

```bash
git clone https://github.com/Lara-UnB-Staging/modelo-repositorio.git
cd modelo-repositorio
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

No Linux ou macOS, troque a ativação por `source .venv/bin/activate`.

## Como rodar

```bash
python src/principal.py --config config/config.example.yaml
```

O que deve aparecer: descreva a saída esperada ou coloque um print.

## Estrutura

| Pasta | O que tem |
|---|---|
| `src/` | código do projeto |
| `tests/` | testes |
| `config/` | arquivos de configuração (só exemplos sem valores reais) |
| `docs/` | documentação extra e registros de decisão (`docs/adr/`) |

## Hardware e interfaces

Equipamentos, conexões, pinagem, portas e tópicos ROS que o projeto usa. Exemplo:

| Item | Detalhe |
|---|---|
| Sensor | IMU YostLab 3-Space, USB |
| Porta | `COM3` no Windows, `/dev/ttyACM0` no Linux |
| Tópico publicado | `/imu/orientacao` (`sensor_msgs/Imu`, 100 Hz) |

## Ambiente testado

Onde o projeto funcionou pela última vez. Atualize sempre que testar de novo: é o que permite rodar o projeto daqui
a alguns anos, mesmo depois que essas versões perderem o suporte.

| Item | Versão |
|---|---|
| Sistema operacional | Ubuntu 24.04 |
| Python | 3.12 |
| ROS | ROS 2 Jazzy (ou "não usa") |
| Placa e firmware | ex.: ESP32 com PlatformIO `espressif32@6.9.0` (ou "não usa") |
| Último teste | dd/mm/aaaa, por quem |

## Como contribuir

Siga o [guia de contribuição do LARA](https://github.com/Lara-UnB-Staging/.github/blob/main/CONTRIBUTING.md). Antes de
juntar na `main`, confira o [checklist](https://github.com/Lara-UnB-Staging/.github/blob/main/CHECKLIST.md).

## Como citar

Use o botão **Cite this repository** (arquivo `CITATION.cff`).

## Licença

[MIT](LICENSE).
