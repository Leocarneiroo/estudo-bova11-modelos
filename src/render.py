#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera a página HTML do estudo (self-contained, sem dependências externas)."""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'web', 'index.html')

COLORS = {
    'arima100': '#2F6BFF',
    'arima200': '#7C3AED',
    'skew_mensal': '#148A63',
    'setar': '#B8720A',
    'baseline': '#8A8F98',
}

TEMPLATE = r"""<!DOCTYPE html>
<html lang="pt-BR" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Estudo BOVA11 — 4 modelos para o pregão seguinte</title>
<style>
  :root{
    --bg:#F5F4F0; --card:#FFFFFF; --text:#23211C; --text2:#6B6960; --line:#E3E0D8;
    --grn:#148A63; --red:#B33530; --yel:#B8720A; --blu:#2F6BFF; --vio:#7C3AED;
  }
  [data-theme="dark"]{
    --bg:#14151A; --card:#1C1E25; --text:#EDEBE6; --text2:#9A9CA5; --line:#2C2F38;
    --grn:#3DDC97; --red:#FF6B6B; --yel:#F0B429; --blu:#6E9BFF; --vio:#B18CFF;
  }
  *{box-sizing:border-box}
  body{margin:0;background:var(--bg);color:var(--text);
       font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
       line-height:1.55;-webkit-font-smoothing:antialiased}
  .wrap{max-width:1080px;margin:0 auto;padding:32px 20px 80px}
  h1{font-size:2.1rem;line-height:1.15;margin:0 0 8px;letter-spacing:-.02em}
  h2{font-size:1.35rem;margin:48px 0 14px;letter-spacing:-.01em}
  h3{font-size:1.05rem;margin:24px 0 8px}
  p{color:var(--text);max-width:78ch}
  .muted{color:var(--text2)}
  .hero{padding:36px 0 8px;border-bottom:1px solid var(--line)}
  .kicker{font-size:.8rem;text-transform:uppercase;letter-spacing:.12em;color:var(--text2);margin-bottom:10px}
  .lead{font-size:1.1rem;color:var(--text2);max-width:70ch}
  #toggle{position:fixed;top:16px;right:16px;z-index:10;border:1px solid var(--line);background:var(--card);
          color:var(--text);border-radius:999px;padding:8px 14px;font-size:.85rem;cursor:pointer}
  .grid{display:grid;gap:16px}
  .g2{grid-template-columns:repeat(2,minmax(0,1fr))}
  .g4{grid-template-columns:repeat(4,minmax(0,1fr))}
  @media(max-width:860px){.g2,.g4{grid-template-columns:1fr}}
  .card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px}
  .card .name{font-weight:650;font-size:1rem;margin-bottom:4px}
  .card .desc{font-size:.86rem;color:var(--text2);min-height:52px}
  .num{font-size:1.9rem;font-weight:700;letter-spacing:-.02em;margin-top:10px}
  .sub{font-size:.8rem;color:var(--text2)}
  table{width:100%;border-collapse:collapse;font-size:.9rem;background:var(--card);
        border:1px solid var(--line);border-radius:12px;overflow:hidden}
  th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:right}
  th:first-child,td:first-child{text-align:left}
  thead th{font-size:.78rem;text-transform:uppercase;letter-spacing:.06em;color:var(--text2);font-weight:600}
  tr:last-child td{border-bottom:none}
  .pos{color:var(--grn)} .neg{color:var(--red)}
  .badge{display:inline-block;font-size:.7rem;padding:2px 8px;border-radius:999px;
         border:1px solid var(--line);color:var(--text2);margin-left:6px}
  .steps{counter-reset:s;display:grid;gap:14px;margin-top:8px}
  .step{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 18px 16px 64px;
        position:relative}
  .step:before{counter-increment:s;content:counter(s);position:absolute;left:18px;top:16px;
               width:30px;height:30px;border-radius:50%;background:var(--blu);color:#fff;
               font-weight:700;display:flex;align-items:center;justify-content:center;font-size:.9rem}
  .step b{display:block;margin-bottom:2px}
  .chartbox{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 10px 6px}
  svg{display:block;width:100%;height:auto}
  .legend{display:flex;flex-wrap:wrap;gap:14px;padding:6px 12px 10px;font-size:.82rem;color:var(--text2)}
  .legend i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:6px}
  details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin-top:10px}
  summary{cursor:pointer;font-weight:600;font-size:.92rem}
  .foot{margin-top:60px;padding-top:20px;border-top:1px solid var(--line);color:var(--text2);font-size:.82rem}
  .tag{font-size:.72rem;color:var(--text2);border:1px solid var(--line);border-radius:999px;padding:2px 8px;margin-right:6px}
  .grid5{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;padding:10px 12px 4px;font-size:.78rem;color:var(--text2)}
  .warn{border-left:3px solid var(--yel);padding:10px 14px;background:var(--card);border-radius:8px;color:var(--text2);font-size:.9rem}
</style>
</head>
<body>
<button id="toggle">☾ escuro</button>
<div class="wrap">

  <div class="hero">
    <div class="kicker">Estudo quantitativo · BOVA11</div>
    <h1>Quatro modelos tentando adivinhar o pregão seguinte</h1>
    <p class="lead">148 pregões de dados reais de opções e do ETF. Cada modelo é testado sempre “para frente”:
    no dia D ele só pode usar o que existia até D. O objetivo não é achar o modelo perfeito — é medir,
    com honestidade, quanto cada ideia realmente entrega.</p>
    <p class="sub">Gerado em __GENERATED__ · janela fora da amostra: __NOOS__ pregões · dados: cadeias B3 + fechamento do BOVA11</p>
  </div>

  <h2>Entenda em 5 passos</h2>
  <div class="steps">
    <div class="step"><b>1. O que está sendo previsto</b>
      O BOVA11 é um ETF que anda junto com o Ibovespa. A pergunta de cada dia é simples: <i>amanhã o preço
      fecha mais alto ou mais baixo?</i> Se o modelo acha que vai cair, ele “vende” (ganha se cair); se acha que
      vai subir, “compra”.</div>
    <div class="step"><b>2. Como o teste evita trapaça</b>
      O modelo é treinado só com o passado e testado no dia seguinte — como um aluno que estuda até ontem e
      faz a prova de hoje. Isso é repetido ao longo de todo o período (walk-forward). Nada de olhar o futuro
      e fingir que sabia.</div>
    <div class="step"><b>3. As duas notas</b>
      <strong>Acerto</strong> é a porcentagem de dias em que a direção prevista aconteceu. <strong>P&amp;L</strong> é o dinheiro:
      quanto renderia comprar/vender 1 real do ETF todo dia. As duas notas podem discordar — acertar muito
      com ganhos pequenos e erros grandes dá prejuízo.</div>
    <div class="step"><b>4. O teste do dia único</b>
      O mercado teve um dia excepcional (23/10, véspera de uma queda de 14,5%). Qualquer modelo que estivesse
      vendido naquele dia parece gênio. Por isso todo resultado é mostrado também <b>sem esse dia</b>: se o
      modelo só funciona por causa dele, não é modelo — é sorte.</div>
    <div class="step"><b>5. O que sobra</b>
      Sobrou pouco: um modelo com acerto acima da média e resultado que sobrevive à remoção do dia excepcional.
      O restante é, na prática, “vender sempre” com outro nome. A página mostra os números e o que fazer com eles.</div>
  </div>

  <h2>Os quatro modelos</h2>
  <div class="grid g4" id="cards"></div>

  <h2>Placar</h2>
  <table id="score"></table>
  <p class="sub">P&amp;L em % do capital, close a close, sem custos. “Sem 23/10” remove o pregão de véspera do crash.</p>

  <details style="margin-top:22px"><summary>Ver a tabela de operações completa (__NOOS__ dias × 5 estratégias)</summary>
    <div id="trades"></div>
  </details>

  <h2>Curva de capital</h2>
  <p>Quanto 1 real investido teria virado, dia a dia, seguindo cada modelo (sem custos). A linha cinza é a
     referência “vender todo dia”.</p>
  <div class="chartbox">
    <div class="legend" id="legend"></div>
    <div id="curve"></div>
  </div>

  <h2>O teste do dia único</h2>
  <p>Barra cheia: resultado com todos os dias. Barra clara: resultado sem 23/10. Se a barra clara for negativa,
     o modelo vivia do acidente.</p>
  <div class="chartbox"><div id="bars"></div></div>

  <h2>Mês a mês</h2>
  <div id="monthly"></div>

  <h2>Como isso viraria uma base operacional</h2>
  <div class="grid g2">
    <div class="card"><div class="name">1. Dados todo dia</div>
      <div class="desc">O runner já baixa e organiza as cadeias de opções. O próximo passo é gerar a tabela de
      features automaticamente após o fechamento (já existe o script no projeto original).</div></div>
    <div class="card"><div class="name">2. Sinal antes da abertura</div>
      <div class="desc">Rodar os quatro modelos com os dados de D e publicar o sinal de D+1 em um painel, com
      horário e versão do modelo.</div></div>
    <div class="card"><div class="name">3. Regras de execução</div>
      <div class="desc">Definir tamanho da posição, stop, custos (emolumentos + spread) e o que fazer quando os
      modelos discordam. Sem isso, o backtest não vira operação.</div></div>
    <div class="card"><div class="name">4. Papel primeiro</div>
      <div class="desc">Registrar 3 meses de sinais em papel, comparar com o backtest e só então considerar
      capital real. O backtest tem 88 dias e um único regime de mercado.</div></div>
  </div>

  <h2>Limitações (leia antes de usar)</h2>
  <div class="warn">
    <p>• A janela fora da amostra tem __NOOS__ pregões e cobre um único ciclo (jun–dez/2026), com queda forte do índice.</p>
    <p>• Sem custos de corretagem, emolumentos ou slippage. Cada operação custa uma fração do retorno médio.</p>
    <p>• Vários modelos foram testados; os melhores foram escolhidos depois de ver os resultados. Isso infla o
    desempenho aparente — a validação honesta é prospectiva.</p>
    <p>• O P&amp;L de quase todos os modelos se concentra em um único dia. Um modelo que depende de um evento
    não é operacional.</p>
  </div>

  <div class="foot">
    Fonte: cadeias de opções B3 em <code>data/</code> do projeto BOVA11 + fechamentos do BOVA11.SA (yfinance).
    Reproduza com <code>python3 src/run_all.py</code>. Este material é estudo, não recomendação de investimento.
  </div>
</div>

<script>
const DATA = __DATA__;

const fmtPct = (v, d=1) => (v>=0?'+':'') + v.toFixed(d) + '%';
const fmtAcc = v => v.toFixed(1) + '%';
const cls = v => v>=0 ? 'pos' : 'neg';

function el(tag, html){ const e=document.createElement(tag); e.innerHTML=html; return e; }

// cards
const cards = document.getElementById('cards');
DATA.models.forEach(m => {
  const cor = __COLORS__[m.key] || '#888';
  cards.appendChild(el('div', `
    <div class="card">
      <div class="name" style="color:${cor}">${m.name}</div>
      <div class="desc">${m.desc}</div>
      <div class="num ${cls(m.pnl)}">${fmtPct(m.pnl)}</div>
      <div class="sub">acerto ${fmtAcc(m.acc)} · ${m.n} operações</div>
      <div class="sub">sem 23/10: <b class="${cls(m.pnl_ex_crash)}">${fmtPct(m.pnl_ex_crash)}</b></div>
    </div>`));
});

// score
const score = document.getElementById('score');
score.innerHTML = `<thead><tr>
  <th>Estratégia</th><th>Acerto</th><th>Acerto sem 23/10</th><th>P&amp;L</th><th>P&amp;L sem 23/10</th>
  <th>P&amp;L/operação</th><th>Máx. drawdown</th><th>% dias comprado</th></tr></thead><tbody>` +
  DATA.models.map(m => `<tr>
    <td><b>${m.name}</b></td>
    <td>${fmtAcc(m.acc)}</td>
    <td>${fmtAcc(m.acc_ex_crash)}</td>
    <td class="${cls(m.pnl)}">${fmtPct(m.pnl)}</td>
    <td class="${cls(m.pnl_ex_crash)}">${fmtPct(m.pnl_ex_crash)}</td>
    <td class="${cls(m.per_trade)}">${fmtPct(m.per_trade,2)}</td>
    <td class="neg">${m.max_dd.toFixed(1)}%</td>
    <td>${m.long_share.toFixed(0)}%</td>
  </tr>`).join('') + `</tbody>`;

// tabela de operações (últimas 12 de cada modelo)
const trades = document.getElementById('trades');
trades.innerHTML = DATA.models.map(m => `
  <h3>${m.name}</h3>
  <table><thead><tr><th>Data</th><th>Posição</th><th>Retorno do dia</th><th>Resultado</th><th>Acerto</th></tr></thead>
  <tbody>${m.trades.slice(-12).map(t => `<tr>
    <td>${t.date}</td><td>${t.pos}</td>
    <td class="${cls(t.ret)}">${fmtPct(t.ret,2)}</td>
    <td class="${cls(t.pnl)}">${fmtPct(t.pnl,2)}</td>
    <td>${t.hit ? '✓' : '✗'}</td></tr>`).join('')}</tbody></table>`).join('');

// legenda
const legend = document.getElementById('legend');
legend.innerHTML = DATA.models.map(m => `<span><i style="background:${__COLORS__[m.key]}"></i>${m.name}</span>`).join('');

// curva de capital em SVG
function lineChart(container, models){
  const W=980,H=340,PL=52,PR=14,PT=14,PB=28;
  const dates=[...new Set(models.flatMap(m=>m.dates))].sort();
  const idx=new Map(dates.map((d,i)=>[d,i]));
  const series=models.map(m=>({m, pts:m.dates.map((d,i)=>[idx.get(d), m.curve[i]])}));
  const vals=series.flatMap(s=>s.pts.map(p=>p[1]));
  let vmin=Math.min(0,...vals), vmax=Math.max(0,...vals);
  const nice=(span)=>{const r=span/5, p=Math.pow(10,Math.floor(Math.log10(r))), n=r/p;
    return (n<=1?1:n<=2?2:n<=5?5:10)*p;};
  const ystep=nice(vmax-vmin);
  const ymin=Math.floor(vmin/ystep)*ystep, ymax=Math.ceil(vmax/ystep)*ystep;
  const x=d=>PL+(W-PL-PR)*(d/(dates.length-1));
  const y=v=>PT+(H-PT-PB)*(1-(v-ymin)/(ymax-ymin));
  let svg=`<svg viewBox="0 0 ${W} ${H}" role="img">`;
  // grid
  for(let v=ymin; v<=ymax+1e-9; v+=ystep){
    const yy=y(v);
    svg+=`<line x1="${PL}" x2="${W-PR}" y1="${yy}" y2="${yy}" stroke="var(--line)" stroke-width="1"/>`;
    svg+=`<text x="${PL-8}" y="${yy+4}" text-anchor="end" font-size="10" fill="var(--text2)">${v.toFixed(0)}%</text>`;
  }
  // zero
  svg+=`<line x1="${PL}" x2="${W-PR}" y1="${y(0)}" y2="${y(0)}" stroke="var(--text2)" stroke-width="1" stroke-dasharray="4 4" opacity=".6"/>`;
  // datas
  const step=Math.ceil(dates.length/6);
  dates.forEach((d,i)=>{ if(i%step===0||i===dates.length-1){
    svg+=`<text x="${x(i)}" y="${H-8}" text-anchor="middle" font-size="10" fill="var(--text2)">${d.slice(5).split('-').reverse().join('/')}</text>`;
  }});
  // linhas
  series.forEach(s=>{
    const path=s.pts.map((p,i)=>`${i?'L':'M'}${x(p[0]).toFixed(1)},${y(p[1]).toFixed(1)}`).join(' ');
    svg+=`<path d="${path}" fill="none" stroke="${__COLORS__[s.m.key]}" stroke-width="${s.m.key==='baseline'?1.6:2.2}" opacity="${s.m.key==='baseline'?0.7:1}"/>`;
  });
  svg+='</svg>';
  container.innerHTML=svg;
}
lineChart(document.getElementById('curve'), DATA.models);

// barras com/sem crash
function bars(container, models){
  const W=980,H=300,PL=52,PR=14,PT=14,PB=44;
  const n=models.length, bw=(W-PL-PR)/n*0.62, gap=(W-PL-PR)/n;
  const vals=models.flatMap(m=>[m.pnl,m.pnl_ex_crash]);
  const ymin=Math.min(0,...vals)-2, ymax=Math.max(0,...vals)+2;
  const y=v=>PT+(H-PT-PB)*(1-(v-ymin)/(ymax-ymin));
  let svg=`<svg viewBox="0 0 ${W} ${H}">`;
  svg+=`<line x1="${PL}" x2="${W-PR}" y1="${y(0)}" y2="${y(0)}" stroke="var(--text2)" stroke-width="1"/>`;
  models.forEach((m,i)=>{
    const cx=PL+gap*(i+0.5);
    const x1=cx-bw/2, x2=cx+bw/2;
    const c=__COLORS__[m.key];
    [[m.pnl,x1,1],[m.pnl_ex_crash,x2,0.35]].forEach(([v,xx,op])=>{
      const y0=y(0), y1=y(v);
      svg+=`<rect x="${xx-bw/4}" y="${Math.min(y0,y1)}" width="${bw/2}" height="${Math.abs(y1-y0)}" rx="3" fill="${c}" opacity="${op}"/>`;
    });
    svg+=`<text x="${cx}" y="${H-24}" text-anchor="middle" font-size="11" fill="var(--text2)">${m.name}</text>`;
    svg+=`<text x="${cx}" y="${y(Math.max(m.pnl,m.pnl_ex_crash))-6}" text-anchor="middle" font-size="10" fill="var(--text2)">${fmtPct(m.pnl)} / ${fmtPct(m.pnl_ex_crash)}</text>`;
  });
  svg+='</svg>';
  container.innerHTML=svg;
}
bars(document.getElementById('bars'), DATA.models);

// mês a mês
const monthly=document.getElementById('monthly');
monthly.innerHTML = DATA.models.map(m => `
  <details><summary>${m.name}</summary>
  <table style="margin-top:10px"><thead><tr><th>Mês</th><th>Operações</th><th>Acerto</th><th>P&amp;L</th></tr></thead>
  <tbody>${m.monthly.map(r=>`<tr><td>${r.m}</td><td>${r.ops}</td><td>${r.acc.toFixed(1)}%</td>
    <td class="${cls(r.pnl)}">${fmtPct(r.pnl,1)}</td></tr>`).join('')}</tbody></table></details>`).join('');

// tema
const btn=document.getElementById('toggle');
const saved=localStorage.getItem('estudo-theme');
if(saved){document.documentElement.dataset.theme=saved; btn.textContent = saved==='dark'?'☀ claro':'☾ escuro';}
btn.onclick=()=>{
  const dark=document.documentElement.dataset.theme!=='dark';
  document.documentElement.dataset.theme=dark?'dark':'light';
  localStorage.setItem('estudo-theme', dark?'dark':'light');
  btn.textContent=dark?'☀ claro':'☾ escuro';
};
</script>
</body>
</html>
"""


def build(payload):
    html = (TEMPLATE
            .replace('__DATA__', json.dumps(payload, ensure_ascii=False))
            .replace('__COLORS__', json.dumps(COLORS))
            .replace('__GENERATED__', payload['generated'])
            .replace('__NOOS__', str(payload['n_oos'])))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as f:
        f.write(html)
