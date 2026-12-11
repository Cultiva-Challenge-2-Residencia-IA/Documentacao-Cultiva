#!/usr/bin/env python3
"""Gera os diagramas do sistema CULTIVA.

Uso: python3 gerar_diagramas.py <pasta>

Escreve <pasta>/standalone/<Nome>.html (um por diagrama) e <pasta>/project/*.dc.html
(artboards do canvas de revisão). Para exportar o PNG de um diagrama de altura H:

    google-chrome --headless=new --no-sandbox --hide-scrollbars \
      --force-device-scale-factor=2 --window-size=1440,<H+130> \
      --screenshot=<Nome>.png file://<pasta>/standalone/<Nome>.html

e recortar a imagem para 2880 x (2 * H) pixels. Os PNGs publicados ficam em
docs/assets/sistema/, na ordem 01 a 11.
"""
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "diag"
os.makedirs(OUT + "/project", exist_ok=True)
os.makedirs(OUT + "/standalone", exist_ok=True)

INK, TITLE, MUTED, LINE = "#27272A", "#18181B", "#52525B", "#71717A"
CARD, BORDER, GROUND = "#FFFFFF", "#D4D4D8", "#FAFAF9"
ACC, ACC_BG, ACC_INK = "#3B5B7A", "#EAF0F6", "#1F2D3A"
SOFT, SOFT_BORDER = "#F4F4F5", "#A1A1AA"
FONT = "Inter, 'Noto Sans', system-ui, sans-serif"


class Card:
    def __init__(s, x, y, w, h):
        s.x, s.y, s.w, s.h = x, y, w, h

    def r(s, f=0.5):
        return (s.x + s.w, s.y + s.h * f)

    def l(s, f=0.5):
        return (s.x, s.y + s.h * f)

    def t(s, f=0.5):
        return (s.x + s.w * f, s.y)

    def b(s, f=0.5):
        return (s.x + s.w * f, s.y + s.h)


class Diagram:
    def __init__(s, stem, title, w, h, heading):
        s.stem, s.title, s.w, s.h, s.heading = stem, title, w, h, heading
        s.bg, s.lines, s.cards, s.labels = [], [], [], []
        s.n = 0
        s.cardlist = []

    def card(s, x, y, w, h, html, kind="n"):
        assert x >= 64 and y >= 64 and x + w <= s.w - 64 and y + h <= s.h - 64, (s.stem, x, y, w, h)
        for c in s.cardlist:
            assert x >= c.x + c.w or x + w <= c.x or y >= c.y + c.h or y + h <= c.y, ("sobrepoe", s.stem, x, y)
        bg, bd, ink, dash = CARD, BORDER, INK, "solid"
        if kind == "a":
            bg, bd, ink = ACC_BG, ACC, ACC_INK
        elif kind == "s":
            bg, bd, dash = SOFT, SOFT_BORDER, "dashed"
        s.cards.append(
            f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; '
            f'box-sizing: border-box; padding: 10px 12px; display: flex; align-items: center; '
            f'justify-content: center; text-align: center; background: {bg}; border: 1px {dash} {bd}; '
            f'border-radius: 10px; font-size: 14px; line-height: 20px; color: {ink}">'
            f'<span>{html}</span></div>'
        )
        c = Card(x, y, w, h)
        s.cardlist.append(c)
        return c

    def note(s, x, y, w, html, size=14):
        s.labels.append(
            f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-size: {size}px; '
            f'line-height: 20px; color: {MUTED}">{html}</div>'
        )

    def label(s, text, left, top, width, align="center"):
        s.labels.append(
            f'<div style="position: absolute; left: {left}px; top: {top}px; width: {width}px; '
            f'text-align: {align}; font-size: 13px; line-height: 16px; color: {MUTED}">{text}</div>'
        )

    def arrow(s, pts, aria=None, color=LINE, dashed=False, head=True):
        pts = [(int(round(x)), int(round(y))) for x, y in pts]
        if head:
            (x0, y0), (x1, y1) = pts[-2], pts[-1]
            dx = (x1 > x0) - (x1 < x0)
            dy = (y1 > y0) - (y1 < y0)
            pts[-1] = (x1 - dx, y1 - dy)
        for i in range(len(pts) - 1):
            (ax, ay), (bx, by) = pts[i], pts[i + 1]
            last = head and i == len(pts) - 2
            hh = 4 if last else 0
            dash = " stroke-dasharray: 6 6;" if dashed else ""
            mid = ""
            defs = ""
            if last:
                s.n += 1
                mid_id = f"dc-arrow-head-filled-{s.n}"
                defs = (
                    f'<defs><marker id="{mid_id}" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" '
                    f'overflow="visible"><path d="M0 0 L4 2 L0 4 Z" fill="{color}" stroke="none" '
                    f'style="stroke: none; fill: {color}; fill: context-stroke"/></marker></defs>'
                )
                mid = f' marker-end="url(#{mid_id})"'
            if ay == by:  # horizontal
                n = abs(bx - ax)
                if n == 0:
                    continue
                left, top, wd, ht = min(ax, bx), ay - 4, n, 8
                d = f"M 0 4 L {n - hh} 4" if bx > ax else f"M {n} 4 L {hh} 4"
            else:  # vertical
                assert ax == bx, ("segmento torto", s.stem, pts[i], pts[i + 1])
                n = abs(by - ay)
                left, top, wd, ht = ax - 4, min(ay, by), 8, n
                d = f"M 4 0 L 4 {n - hh}" if by > ay else f"M 4 {n} L 4 {hh}"
            if last and aria:
                a11y = f'role="img" aria-label="{aria}"'
            else:
                a11y = 'aria-hidden="true"'
            s.lines.append(
                f'<svg {a11y} width="{wd}" height="{ht}" viewBox="0 0 {wd} {ht}" preserveAspectRatio="none" '
                f'style="position: absolute; left: {left}px; top: {top}px; width: {wd}px; height: {ht}px; '
                f'overflow: visible; fill: none; stroke: {color}; stroke-width: 2; stroke-linecap: round; '
                f'stroke-linejoin: round;{dash}">{defs}<path d="{d}"{mid}></path></svg>'
            )

    def line(s, pts, color=LINE, dashed=False):
        s.arrow(pts, color=color, dashed=dashed, head=False)

    def root(s):
        head = (
            f'<div style="position: absolute; left: 64px; top: 64px; font-size: 26px; line-height: 32px; '
            f'font-weight: 700; color: {TITLE}">{s.heading}</div>'
        )
        body = "\n".join(s.lines + s.cards + s.labels)
        return (
            f'<div style="position: relative; width: {s.w}px; height: {s.h}px; background: {GROUND}; '
            f'font-family: {FONT}">\n{head}\n{body}\n</div>'
        )

    def write(s):
        root = s.root()
        dc = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{s.title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
body {{ margin: 0; }}
</style>
</helmet>
{root}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{s.w},"height":{s.h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
"""
        open(f"{OUT}/project/{s.stem}.dc.html", "w").write(dc)
        sa = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{s.title}</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>body {{ margin: 0; }}</style>
</head>
<body>
{root}
</body>
</html>
"""
        open(f"{OUT}/standalone/{s.stem}.html", "w").write(sa)


def T(titulo, detalhe=None):
    if detalhe is None:
        return f"<b>{titulo}</b>"
    return f'<b>{titulo}</b><br><span style="color: {MUTED}">{detalhe}</span>'


def Ta(titulo, detalhe):
    return f'<b>{titulo}</b><br><span style="color: #3A4A5A">{detalhe}</span>'


boards = []

# ---------------------------------------------------------------- 1. Visão geral
d = Diagram("Main", "Visão geral do CULTIVA em produção", 1440, 736, "Visão geral: o que está no ar")
pessoa = d.card(64, 360, 160, 80, T("Pessoa", "usa o app no celular"))
app = d.card(336, 340, 240, 120, T("App CULTIVA", "Android (APK) e web (PWA), Expo. Hoje, Agentes, Agenda, Registros, Perfil"))
api = d.card(704, 340, 280, 120, Ta("API de IA", "FastAPI em Docker, numa VPS, exposta pelo Tailscale Funnel"), "a")
oll = d.card(1112, 340, 264, 120, T("Ollama (IA do Cultiva)", "PC com GPU, na tailnet. gemma4:e4b, reserva qwen2.5:7b. Nada sai daqui"))
sup = d.card(336, 150, 648, 100, T("Supabase", "Auth por e-mail e código; Postgres com RLS guardando as tabelas do App (check-ins, tarefas, notas, mensagens)"))
d.arrow([pessoa.r(), app.l()], "Da pessoa para o App CULTIVA")
d.label("usa", 260, 372, 40)
d.arrow([app.r(), api.l()], "Do App para a API de IA, com o JWT do Supabase")
d.label("HTTPS, JWT", 596, 372, 88)
d.arrow([api.r(), oll.l()], "Da API de IA para o Ollama, pela tailnet")
d.label("tailnet", 1020, 372, 56)
d.arrow([app.t(), (456, 250)], "Do App para o Supabase, login e dados")
d.label("Auth e dados (RLS)", 468, 287, 144, "left")
d.arrow([api.t(), (844, 250)], "Da API de IA para o Supabase, validação do JWT")
d.label("valida o JWT (JWKS)", 856, 287, 160, "left")
disk = d.card(360, 560, 280, 96, T("Disco da VPS", "SQLite (conversas, fatos, lacunas) e ChromaDB (índice)"))
lf = d.card(704, 560, 280, 96, T("Langfuse Cloud", "metadados dos traces; texto só se a pessoa compartilhar"))
gq = d.card(1048, 560, 280, 112, T("DeepSeek (IA externa)", "se a pessoa escolher, responde no lugar do Ollama; pedido e contexto do App mascarados"), "s")
d.line([api.b(), (844, 520)])
d.line([(500, 520), (1188, 520)])
d.arrow([(500, 520), disk.t()], "Da API de IA para o disco da VPS")
d.arrow([(844, 520), lf.t()], "Da API de IA para o Langfuse")
d.arrow([(1188, 520), gq.t()], "Da API de IA para o DeepSeek, só com a escolha da pessoa", dashed=True)
d.label("grava", 512, 532, 48, "left")
d.label("metadados", 856, 532, 80, "left")
d.label("se escolher", 1200, 532, 120, "left")
d.write()
boards.append(("Main", d))

# ---------------------------------------------------------------- 2. App
d = Diagram("App", "App: abas, Supabase e API de IA", 1440, 796, "App: o que cada aba grava e chama")
d.note(64, 116, 360, f'<b style="letter-spacing: 0.06em">SUPABASE</b>', 13)
d.note(536, 116, 240, f'<b style="letter-spacing: 0.06em">ABA DO APP</b>', 13)
d.note(888, 116, 488, f'<b style="letter-spacing: 0.06em">API DE IA</b>', 13)
linhas = [
    ("Hoje", "check-in do dia e água", "checkins, tasks, events", "check-in do dia; a RPC record_daily_checkin cria tarefas", None, None, "w"),
    ("Agentes", "chat, scanner e importação", "messages, notes, note_files", "respostas do chat, cadernos e arquivos",
     "POST /chat/nutricao e /chat/saude-fisica", "com o modelo escolhido (cultiva ou externo) e o contexto das áreas liberadas; GET /chat/status; e POST /multimodal/...", "w"),
    ("Agenda", "semana, dia e lembretes", "tasks", "tarefas da agenda; o lembrete é local, no aparelho", None, None, "w"),
    ("Registros", "histórico e CSV", "events, tasks, notes", "só leitura, com filtros e exportação em CSV", None, None, "r"),
    ("Perfil", "consentimentos, escolha da IA e conta", "preferences e delete_my_account", "consentimentos, IA padrão, perfil do onboarding e exclusão da conta",
     "PUT /perfil e /memoria; DELETE /chat/usuarios/{id}", "grava o perfil e a memória como fatos; o DELETE apaga histórico, fatos e lacunas", "w"),
]
for i, (aba, abad, lt, ld, rt, rd, dire) in enumerate(linhas):
    y = 156 + 120 * i
    left = d.card(64, y, 360, 96, T(lt, ld))
    tab = d.card(536, y, 240, 96, Ta(aba, abad) if aba == "Agentes" else T(aba, abad), "a" if aba == "Agentes" else "n")
    cy = y + 48
    if dire == "w":
        d.arrow([tab.l(), left.r()], f"Da aba {aba} para o Supabase, grava")
        d.label("grava", 456, cy - 28, 48)
    else:
        d.arrow([left.r(), tab.l()], f"Do Supabase para a aba {aba}, lê")
        d.label("lê", 456, cy - 28, 48)
    if rt:
        right = d.card(888, y, 488, 96, T(rt, rd))
        d.arrow([tab.r(), right.l()], f"Da aba {aba} para a API de IA")
        d.label("chama" if aba == "Agentes" else "envia", 808, cy - 28, 48)
d.write()
boards.append(("App", d))

# ---------------------------------------------------------------- 3. Chat
d = Diagram("Chat", "Caminho de uma mensagem no chat", 1440, 824, "Caminho de uma mensagem no chat")
entry = d.card(64, 272, 200, 88, T("Mensagem", "POST /chat/{chat} com o JWT e o modelo escolhido"))
risco = d.card(344, 272, 200, 88, Ta("1 Portão de risco", "léxico e, depois, LLM da IA escolhida"), "a")
alerta = d.card(624, 272, 200, 88, Ta("2 Sinais de alerta", "sintoma que pede atendimento"), "a")
inj = d.card(904, 272, 200, 88, Ta("3 Prompt injection", "dados pessoais mascarados"), "a")
m1 = d.card(344, 120, 200, 72, T("Acolhimento fixo", "CVV 188, sem busca nem LLM"), "s")
m2 = d.card(624, 120, 200, 72, T("Orientação fixa", "SAMU 192"), "s")
m3 = d.card(904, 120, 200, 72, T("Recusa fixa", "nada segue para os agentes"), "s")
d.arrow([entry.r(), risco.l()], "Da mensagem para o portão de risco")
d.arrow([risco.r(), alerta.l()], "Do portão de risco para os sinais de alerta, se não acionou")
d.arrow([alerta.r(), inj.l()], "Dos sinais de alerta para o prompt injection, se não acionou")
for g, m, nome in ((risco, m1, "risco"), (alerta, m2, "alerta"), (inj, m3, "injeção")):
    d.arrow([g.t(), (g.x + 100, 192)], f"Do portão de {nome} para a mensagem fixa, se acionar", color=ACC, dashed=True)
    d.label("aciona", g.x + 112, 224, 52, "left")
d.note(1184, 272, 192, "Os três portões valem no Chat geral e nos chats de área, antes de qualquer agente.", 13)
d.note(64, 120, 252, "<b>IA escolhida:</b> gemma local (cultiva) ou DeepSeek (externo) em toda etapa com LLM. Busca, TACO e grafo são sempre locais.", 13)
bx = [64 + 192 * i for i in range(7)]
B = []
textos = [
    ("4 Reescrita e intenção", "uma chamada à IA escolhida", "n"),
    ("5 Roteamento", "regras de vocabulário; o LLM só sem termo", "n"),
    ("6 Projetor de contexto", "fatos da pessoa, só com consentimento", "n"),
    ("7 Agentes de área", "Nutrição e Saúde Física em paralelo, com a IA escolhida", "a"),
    ("8 Sincronizador", "junta as respostas ou mostra lado a lado", "n"),
    ("9 Redação final", "só a partir de frases já checadas", "n"),
    ("Resposta", "texto com notas ¹ ² e fontes", "n"),
]
for x, (t_, dt, k) in zip(bx, textos):
    B.append(d.card(x, 480, 144, 128, Ta(t_, dt) if k == "a" else T(t_, dt), k))
d.line([inj.b(), (1004, 420)])
d.line([(1004, 420), (136, 420)])
d.arrow([(136, 420), B[0].t()], "Do portão de prompt injection para a reescrita e intenção")
for i in range(6):
    d.arrow([B[i].r(), B[i + 1].l()], f"De {textos[i][0]} para {textos[i + 1][0]}")
c1 = d.card(64, 688, 280, 72, T("Resposta sem agente", "conversa social, fora do tema, esclarecimento"), "s")
c2 = d.card(560, 688, 300, 72, T("Não sei ou lacuna", "sem base no corpus; a lacuna é registrada"), "s")
d.arrow([B[0].b(), (136, 688)], "Da reescrita para a resposta sem agente", color=ACC, dashed=True)
d.label("sem agente", 148, 640, 80, "left")
d.arrow([B[3].b(), (712, 688)], "Dos agentes de área para o não sei ou lacuna", color=ACC, dashed=True)
d.label("sem base", 724, 640, 64, "left")
d.write()
boards.append(("Chat", d))

# ---------------------------------------------------------------- 4. Nutrição
d = Diagram("Nutricao", "Agente de Nutrição, passo a passo", 1440, 760, "Agente de Nutrição: do pedido à resposta com fonte")
cx = [64 + 272 * i for i in range(5)]
row1 = [
    ("1 Pergunta", "com dados pessoais mascarados", "n"),
    ("2 Guardrail de entrada", "Lei 8.234/1991: pedido individual recebe instrução fixa", "a"),
    ("3 Busca híbrida", "BM25, e5-large, RRF e reranker; fica com 4 Trechos", "n"),
    ("4 Tabela TACO", "composição de alimentos", "n"),
    ("5 Grafo causal", "só vale junto de um Trecho", "n"),
]
row2 = [
    ("6 Não sei", "fora do domínio: resposta fixa, sem LLM", "n"),
    ("7 Filtro de relevância", "só em Saúde Física", "n"),
    ("8 Síntese com citação", "gemma local ou DeepSeek, pela escolha; cada frase cita um Trecho", "a"),
    ("9 Guardrail de saída", "tira quantidades do pedido individual e põe a nota legal", "a"),
    ("10 Resposta", "com fonte, página e link", "n"),
]
R1 = [d.card(x, 128, 200, 104, (Ta if k == "a" else T)(t_, dt), k) for x, (t_, dt, k) in zip(cx, row1)]
R2 = [d.card(x, 392, 200, 112, (Ta if k == "a" else T)(t_, dt), k) for x, (t_, dt, k) in zip(cx, row2)]
for i in range(4):
    d.arrow([R1[i].r(), R1[i + 1].l()], f"De {row1[i][0]} para {row1[i + 1][0]}")
    d.arrow([R2[i].r(), R2[i + 1].l()], f"De {row2[i][0]} para {row2[i + 1][0]}")
d.line([R1[4].b(), (1252, 312)])
d.line([(1252, 312), (164, 312)])
d.arrow([(164, 312), R2[0].t()], "Do grafo causal para o não sei")
r3 = [
    d.card(64, 584, 200, 88, T("Resposta “não sei”", "sem LLM"), "s"),
    d.card(336, 584, 200, 88, T("Lacuna explícita", "registrada para a curadoria"), "s"),
    d.card(608, 584, 200, 88, T("Erro 503", "IA do Cultiva fora do ar; sem reserva automática"), "s"),
]
for i, rot in enumerate(["fora do domínio", "sem Trecho útil", "LLM fora do ar"]):
    cxm = 164 + 272 * i
    d.arrow([R2[i].b(), (cxm, 584)], f"De {row2[i][0]} para {rot}", color=ACC, dashed=True)
    d.label(rot, cxm + 12, 536, 128, "left")
d.note(880, 584, 472, "Saúde Física usa o mesmo subgrafo, sem TACO nem grafo, com o guardrail da Lei 9.696/1998 (treino individual) e o filtro de relevância ligado.", 14)
d.write()
boards.append(("Nutricao", d))

# ---------------------------------------------------------------- 5. Busca híbrida
d = Diagram("Busca", "Busca híbrida", 1440, 688, "Busca híbrida: como o agente acha os Trechos")
q = d.card(64, 252, 200, 96, T("Pergunta", "ou Subpergunta da reescrita"))
bm = d.card(376, 142, 280, 96, T("BM25", "sinônimos clínicos; índice do corpus aprovado"))
dn = d.card(376, 362, 280, 96, T("Busca densa", "e5-large local no ChromaDB, HNSW por cosseno"))
rrf = d.card(768, 252, 220, 96, T("Fusão RRF", "no máximo 2 Trechos por documento"))
rk = d.card(1052, 252, 224, 96, Ta("Reranker", "cross-encoder jina reordena os candidatos"), "a")
top = d.card(1052, 432, 224, 96, T("4 Trechos", "seguem para a síntese"))
d.line([q.r(), (312, 300)])
d.line([(312, 190), (312, 410)])
d.arrow([(312, 190), bm.l()], "Da pergunta para o BM25")
d.arrow([(312, 410), dn.l()], "Da pergunta para a busca densa")
d.line([bm.r(), (704, 190)])
d.line([dn.r(), (704, 410)])
d.line([(704, 190), (704, 410)])
d.arrow([(704, 300), rrf.l()], "Do BM25 e da busca densa para a fusão RRF")
d.arrow([rrf.r(), rk.l()], "Da fusão RRF para o reranker")
d.arrow([rk.b(), top.t()], "Do reranker para os 4 Trechos")
d.label("4 melhores", 1176, 382, 80, "left")
d.note(64, 560, 900, "Os dois índices vêm da ingestão do corpus. Mudar os Trechos, o modelo de embeddings ou os parâmetros do HNSW gera uma coleção nova.", 14)
d.note(64, 616, 900, "A busca roda sempre no servidor da API, com o gemma ou com o DeepSeek: a escolha da IA só muda quem escreve a síntese e as chamadas de LLM.", 14)
d.write()
boards.append(("Busca", d))

# ---------------------------------------------------------------- 6. Multimodal
d = Diagram("Multimodal", "Multimodal com confirmação", 1440, 700, "Multimodal: nada é gravado antes da confirmação")
itens = [
    ("PDF", "texto nativo", "POST /multimodal/pdf/texto", "extrai o texto, sem IA"),
    ("Foto de rótulo", "tabela nutricional", "POST /multimodal/imagem/rotulo", "OCR e visão do gemma; só mostra o valor em que os dois concordam"),
    ("Foto de documento", "transcrição da página", "POST /multimodal/imagem/documento/transcricao", "OCR e visão do gemma"),
    ("Plano alimentar", "texto ou PDF", "POST /multimodal/plano-alimentar", "gemma, depois qwen2.5; DeepSeek só com consentimento"),
]
cys = []
for i, (a, ad, e, ed) in enumerate(itens):
    y = 140 + 120 * i
    inp = d.card(64, y, 220, 88, T(a, ad))
    ep = d.card(348, y, 440, 88, T(e, ed))
    d.arrow([inp.r(), ep.l()], f"De {a} para o endpoint")
    d.line([ep.r(), (836, y + 44)])
    cys.append(y + 44)
d.line([(836, cys[0]), (836, cys[-1])])
mid = (cys[0] + cys[-1]) // 2
mg = d.card(900, mid - 48, 232, 96, Ta("Resposta com requer_confirmacao", "nada é gravado ainda"), "a")
rv = d.card(1196, mid - 48, 180, 96, T("A pessoa revisa", "e corrige na tela"))
sv = d.card(1196, mid - 48 + 168, 180, 96, Ta("Grava no Supabase", "só depois do aceite"), "a")
d.arrow([(836, mid), mg.l()], "Dos endpoints para a resposta que pede confirmação")
d.arrow([mg.r(), rv.l()], "Da resposta para a revisão na tela")
d.arrow([rv.b(), sv.t()], "Da revisão para a gravação no Supabase, depois do aceite")
d.label("confirma", 1298, mid + 48 + 36 - 8, 70, "left")
d.note(64, 628, 960, "Tudo passa pelo JWT e pelo limite por pessoa. O material enviado é lido só em memória e não entra no corpus. Se o gemma está fora, a visão e o plano podem ir ao DeepSeek, só com o aceite da pessoa na hora.", 14)
d.write()
boards.append(("Multimodal", d))

# ---------------------------------------------------------------- 7. Corpus
d = Diagram("Corpus", "Ingestão do corpus", 1440, 624, "Corpus: da fonte ao índice")
xs = [64 + 224 * i for i in range(6)]
ing = [
    ("Coletor de fontes", "Europe PMC e PubMed; só domínios da lista; guarda o SHA&#8209;256", "n"),
    ("Manifesto", "origem, licença e status de cada fonte (manifest.yaml)", "n"),
    ("Conversão", "PDF e HTML viram Markdown, com OCR quando precisa", "n"),
    ("Trechos", "em JSONL, com cabeçalho contextual", "n"),
    ("Embeddings", "e5-large local (fastembed)", "n"),
    ("Índices", "ChromaDB (HNSW) e BM25, só com fontes aprovadas", "a"),
]
I = [d.card(x, 168, 176, 144, (Ta if k == "a" else T)(t_, dt), k) for x, (t_, dt, k) in zip(xs, ing)]
for i in range(5):
    d.arrow([I[i].r(), I[i + 1].l()], f"De {ing[i][0]} para {ing[i + 1][0]}")
ap = d.card(xs[1], 392, 176, 104, Ta("Aprovação humana", "pendente vira aprovado"), "a")
vf = d.card(xs[3], 392, 176, 104, T("Verificação no CI", "hash, integridade e Trechos conferidos"), "s")
pa = d.card(xs[5], 392, 176, 104, T("Por área", "Nutrição e Saúde Física aprovadas; Estudos só com candidatas"), "s")
d.arrow([ap.t(), (xs[1] + 88, 312)], "Da aprovação humana para o manifesto", color=ACC, dashed=True)
d.label("só aprovado entra", xs[1] + 100, 344, 136, "left")
d.arrow([vf.t(), (xs[3] + 88, 312)], "Da verificação no CI para os Trechos", color=ACC, dashed=True)
d.label("confere", xs[3] + 100, 344, 64, "left")
d.arrow([I[5].b(), pa.t()], "Dos índices para o resumo por área", dashed=True)
d.label("por área", xs[5] + 100, 344, 64, "left")
d.note(64, 528, 1000, "O corpus fica no servidor da API. O DeepSeek não o recebe: ele só vê o pedido da pessoa com os Trechos escolhidos pela busca, quando ela escolhe a IA externa.", 14)
d.write()
boards.append(("Corpus", d))

# ---------------------------------------------------------------- 8. Dados
d = Diagram("Dados", "Onde cada dado fica", 1440, 776, "Dados e privacidade: onde cada coisa fica")
app = d.card(64, 150, 280, 110, T("App CULTIVA", "consentimentos no Perfil; compartilhar conversas com a equipe vem desligado"))
api = d.card(520, 150, 340, 110, Ta("API de IA", "valida o JWT do Supabase; cada conversa pertence a uma pessoa"), "a")
sp = d.card(64, 440, 280, 130, T("Supabase", "tabelas do App com RLS: checkins, tasks, notes, messages, events, preferences"))
dk = d.card(520, 440, 340, 130, T("SQLite da API", "conversas, fatos da pessoa, consentimentos e lacunas, com a pergunta mascarada"))
lf = d.card(1056, 110, 320, 100, T("Langfuse Cloud", "só metadados; texto mascarado só se a pessoa compartilhar"))
gq = d.card(1056, 250, 320, 132, T("DeepSeek (IA externa)", "só se a pessoa escolher no chat; recebe mensagem, Trechos, histórico, fatos e contexto do App, com e-mail, CPF, telefone e CEP mascarados"), "s")
d.arrow([app.r(), api.l()], "Do App para a API de IA")
d.label("HTTPS, JWT", 388, 177, 88)
d.arrow([app.b(), (204, 440)], "Do App para o Supabase")
d.label("registros e mensagens", 216, 341, 168, "left")
d.arrow([api.b(), (690, 440)], "Da API de IA para o SQLite")
d.label("grava", 702, 341, 48, "left")
d.line([api.r(), (930, 205)])
d.line([(930, 160), (930, 316)])
d.arrow([(930, 160), lf.l()], "Da API de IA para o Langfuse")
d.label("metadados", 956, 132, 72)
d.arrow([(930, 316), gq.l()], "Da API de IA para o DeepSeek, só com a escolha da pessoa", dashed=True)
d.label("opcional", 964, 272, 64)
d.card(64, 640, 1312, 72, Ta("Apagar conversa ou excluir a conta", "o App apaga no Supabase e chama a API, que apaga o histórico, os fatos e as lacunas do SQLite"), "a")
d.write()
boards.append(("Dados", d))

# ---------------------------------------------------------------- 9. LLMOps
d = Diagram("Llmops", "LLMOps: avaliação e observação", 1440, 744, "LLMOps: medir antes do merge, observar em produção")
d.note(64, 124, 600, '<b>Antes do merge (offline)</b>', 14)
d.note(64, 330, 600, '<b>Em produção</b>', 14)
xs = [64 + 224 * i for i in range(4)]
o1 = [
    ("Golden sets", "casos com Trecho e página esperados: v1 (gate), v2, régua, risco, alerta, prescrição", "n"),
    ("Medição", "benchmarks, régua grande, ablação e comparação gemma x DeepSeek", "n"),
    ("gates.toml", "limite de regressão, guardrail legal sem falhas e recall mínimo no risco", "a"),
    ("CI do PR", "informativo; cache de vetores e do reranker; duas execuções dão o mesmo relatório", "n"),
]
O = [d.card(x, 152, 176, 136, (Ta if k == "a" else T)(t_, dt), k) for x, (t_, dt, k) in zip(xs, o1)]
for i in range(3):
    d.arrow([O[i].r(), O[i + 1].l()], f"De {o1[i][0]} para {o1[i + 1][0]}")
o2 = [
    ("Resposta do chat", "cada resposta leva release, prompt e corpus_version"),
    ("Traces no Langfuse", "scores 0/1 (citações válidas, não sei, risco acionado) e resposta incorreta"),
    ("Painel", "taxas por métrica, versão e modelo (gemma ou DeepSeek)"),
    ("Alertas e drift", "vigia da VPS, monitoramento e drift semanal, com aviso no Telegram"),
]
P = [d.card(x, 362, 176, 128, (Ta if t_ == "Alertas e drift" else T)(t_, dt), "a" if t_ == "Alertas e drift" else "n") for x, (t_, dt) in zip(xs, o2)]
for i in range(3):
    d.arrow([P[i].r(), P[i + 1].l()], f"De {o2[i][0]} para {o2[i + 1][0]}")
o3 = [
    ("Lacunas", "cada não sei vira linha no SQLite, com a pergunta mascarada"),
    ("Curadoria humana", "lê as lacunas; elas não vão para issues nem PRs"),
    ("Novas fontes e casos", "coletor de fontes e golden sets, com aprovação humana"),
]
Q = [d.card(x, 562, 176, 112, T(t_, dt), "s") for x, (t_, dt) in zip(xs, o3)]
d.arrow([P[0].b(), Q[0].t()], "Da resposta do chat para as lacunas, quando é não sei", color=ACC, dashed=True)
d.label("não sei", 176, 510, 48, "left")
for i in range(2):
    d.arrow([Q[i].r(), Q[i + 1].l()], f"De {o3[i][0]} para {o3[i + 1][0]}")
d.write()
boards.append(("Llmops", d))

# ---------------------------------------------------------------- 10. CI e deploy
d = Diagram("Qualidade", "CI e deploy", 1440, 736, "Da mudança à produção")
d.note(64, 124, 600, '<b>Backend</b>', 14)
d.note(64, 332, 600, '<b>App</b>', 14)
xs = [64 + 192 * i for i in range(7)]
la = [
    ("Pull request", "contra a develop", "n"),
    ("CI do PR", "ruff, pytest e integridade do corpus bloqueiam o merge", "a"),
    ("develop", "branch padrão, sem deploy", "n"),
    ("Release", "PR da develop para a main", "n"),
    ("main", "só produção", "n"),
    ("deploy.yml", "vetores e imagem no GHCR, com a tag do commit", "n"),
    ("API no ar", "a VPS só baixa a imagem; volta à tag anterior se o healthcheck falhar", "n"),
]
A = [d.card(x, 152, 144, 136, (Ta if k == "a" else T)(t_, dt), k) for x, (t_, dt, k) in zip(xs, la)]
for i in range(6):
    d.arrow([A[i].r(), A[i + 1].l()], f"De {la[i][0]} para {la[i + 1][0]}")
lb = [
    ("Pull request", "contra a develop"),
    ("Release", "develop para a main"),
    ("APK e PWA", "release-apk.yml e release-web.yml, em paralelo"),
    ("Publicação", "GitHub Release e Cloudflare Pages"),
    ("Instalação", "APK no Android; Tela de Início no iPhone"),
]
Bc = [d.card(x, 362, 144, 112, T(t_, dt)) for x, (t_, dt) in zip(xs, lb)]
for i in range(4):
    d.arrow([Bc[i].r(), Bc[i + 1].l()], f"De {lb[i][0]} para {lb[i + 1][0]}")
d.note(64, 494, 600, '<b>Operação da API</b>', 14)
al = d.card(64, 548, 144, 112, Ta("Alertas", "avisam pelo Telegram e pelo Healthchecks.io"), "a")
ops = [
    ("Vigia na VPS", "API, Ollama, saldo do DeepSeek, disco e memória"),
    ("Monitoramento", "de hora em hora: taxas e p95 do chat no Langfuse"),
    ("Drift", "toda segunda&#8209;feira"),
]
OP = [d.card(256 + 192 * i, 548, 144, 112, T(t_, dt)) for i, (t_, dt) in enumerate(ops)]
for c in OP:
    d.line([c.t(), (c.x + 72, 526)])
d.line([(OP[-1].x + 72, 526), (136, 526)])
d.arrow([(136, 526), al.t()], "Dos controles de operação para os alertas")
d.write()
boards.append(("Qualidade", d))

# ---------------------------------------------------------------- 11. Escolha da IA
d = Diagram("Escolha", "Escolha da IA: gemma local ou DeepSeek", 1440, 792, "Escolha da IA: gemma local ou DeepSeek")
st = d.card(64, 148, 512, 100, T("GET /chat/status", "ia_local diz se o Ollama está no ar; ia_externa: deepseek aparece só quando o servidor oferece a IA externa. Sem ela, o App não mostra a escolha"))
app = d.card(64, 316, 200, 100, T("App", "pergunta uma vez qual IA padrão; a pessoa troca pelo menu (+)"))
msg = d.card(344, 316, 232, 100, T("POST /chat/{chat}", "campo modelo: cultiva ou externo. Sem o campo, nada sai"))
esc = d.card(648, 316, 200, 100, Ta("Escolha da pessoa", "vale como consentimento daquele pedido"), "a")
cul = d.card(940, 148, 436, 112, T("IA do Cultiva: Ollama", "gemma4:e4b, reserva qwen2.5:7b. Nada sai da infraestrutura. Com o Ollama fora, o chat responde 503: não há reserva automática"))
ext = d.card(940, 440, 436, 120, T("IA externa: DeepSeek", "o Ollama nem é tentado. Reescrita, agentes, Sincronizador, redação e a camada LLM dos portões de risco e de alerta vão ao DeepSeek"), "s")
d.arrow([app.t(), (164, 248)], "Do App para o status da IA")
d.label("consulta", 176, 270, 64, "left")
d.arrow([app.r(), msg.l()], "Do App para a mensagem")
d.label("envia", 276, 330, 48, "left")
d.arrow([msg.r(), esc.l()], "Da mensagem para a escolha da pessoa")
d.arrow([esc.t(), (748, 204), cul.l()], "Da escolha para a IA do Cultiva")
d.label("cultiva", 760, 176, 64, "left")
d.arrow([esc.b(), (748, 500), ext.l()], "Da escolha para a IA externa", dashed=True)
d.label("externo", 760, 472, 64, "left")
loc = d.card(64, 608, 620, 100, T("Sempre local, no servidor da API", "portões por regra, busca (BM25, e5-large, reranker), TACO, grafo causal, checagem de citação, histórico e fatos no SQLite"))
out = d.card(740, 608, 636, 100, T("O que vai ao DeepSeek, se a pessoa escolher", "mensagem, Trechos, TACO e grafo, histórico (até 40 mensagens), fatos e contexto do App, com e-mail, CPF, telefone e CEP mascarados; texto livre não é anonimizado"), "s")
d.arrow([ext.b(), (1158, 608)], "Da IA externa para o que sai", dashed=True)
d.label("envia", 1170, 572, 48, "left")
d.note(64, 728, 1312, "O DeepSeek responde mais perguntas e é menos fiel às fontes que o gemma (medição de 11/12/2026): por isso os dois ficam, com a escolha da pessoa.", 14)
d.write()
boards.append(("Escolha", d))

# ---------------------------------------------------------------- canvas.json
y = 0
bd = {}
order = []
for stem, dd in boards:
    bd[f"{stem}.dc.html"] = {"x": 0, "y": y, "w": dd.w, "h": dd.h, "title": dd.title}
    order.append(f"{stem}.dc.html")
    y += dd.h + 120
canvas = {
    "v": 3,
    "createdOnFiles": {"v": 1, "at": "2026-12-07T12:00:00Z"},
    "title": "CULTIVA - Diagramas do sistema em produção",
    "launch": {"view": "canvas"},
    "pages": [],
    "boards": bd,
    "order": order,
    "notes": {},
    "designSystems": [],
}
json.dump(canvas, open(f"{OUT}/project/canvas.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(boards), "diagramas")
