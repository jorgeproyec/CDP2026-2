import json

with open('data.json', encoding='utf-8') as f:
    DATA = json.load(f)

DATA_JSON = json.dumps(DATA, ensure_ascii=False)

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Seguimiento de Contratación - Salud Pública Caquetá</title>
<style>
  :root{
    --azul:#0b3d66; --azul2:#1565a8; --verde:#1a8f4c; --verde-bg:#e6f6ec;
    --rojo:#c62828; --rojo-bg:#fdecea; --naranja:#e08600; --naranja-bg:#fff3e0;
    --gris:#616161; --gris-bg:#f0f1f3; --azulclaro-bg:#e8f1fb;
    --borde:#dde2e8; --bg:#f5f7fa; --texto:#1f2937;
  }
  *{box-sizing:border-box;}
  body{
    margin:0; font-family:'Segoe UI',Arial,sans-serif; background:var(--bg); color:var(--texto);
    font-size:14px;
  }
  header{
    background:linear-gradient(135deg,var(--azul),var(--azul2)); color:#fff; padding:22px 28px;
    position:sticky; top:0; z-index:50; box-shadow:0 2px 8px rgba(0,0,0,.15);
  }
  header h1{margin:0; font-size:22px; font-weight:600;}
  header p{margin:4px 0 0; font-size:13px; opacity:.9;}
  .wrap{max-width:1400px; margin:0 auto; padding:22px 24px 60px;}

  .cards{display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; margin-bottom:24px;}
  .card{background:#fff; border:1px solid var(--borde); border-radius:10px; padding:14px 16px; text-align:left;}
  .card .num{font-size:26px; font-weight:700; line-height:1;}
  .card .lbl{font-size:12px; color:var(--gris); margin-top:6px;}
  .card.verde .num{color:var(--verde);}
  .card.rojo .num{color:var(--rojo);}
  .card.naranja .num{color:var(--naranja);}
  .card.azul .num{color:var(--azul2);}
  .card.gris .num{color:var(--gris);}

  h2.section-title{font-size:16px; color:var(--azul); margin:28px 0 12px; border-bottom:2px solid var(--borde); padding-bottom:6px;}

  table.resumen{width:100%; border-collapse:collapse; background:#fff; border-radius:10px; overflow:hidden; box-shadow:0 1px 3px rgba(0,0,0,.06);}
  table.resumen th, table.resumen td{padding:9px 12px; text-align:left; border-bottom:1px solid var(--borde); font-size:13px;}
  table.resumen th{background:#eef2f6; color:var(--azul); font-weight:600; text-transform:uppercase; font-size:11px; letter-spacing:.03em;}
  table.resumen tbody tr{cursor:pointer;}
  table.resumen tbody tr:hover{background:#f4f8fc;}
  table.resumen tbody tr.active-row{background:var(--azulclaro-bg);}

  .pill{display:inline-block; padding:2px 9px; border-radius:20px; font-size:11px; font-weight:600; white-space:nowrap;}
  .pill.solicitado{background:var(--verde-bg); color:var(--verde);}
  .pill.pendiente{background:var(--rojo-bg); color:var(--rojo);}
  .pill.na{background:var(--gris-bg); color:var(--gris);}

  .badge{display:inline-block; padding:3px 10px; border-radius:20px; font-size:11px; font-weight:700; white-space:nowrap;}
  .badge.green{background:var(--verde-bg); color:var(--verde);}
  .badge.red{background:var(--rojo-bg); color:var(--rojo);}
  .badge.orange{background:var(--naranja-bg); color:var(--naranja);}
  .badge.blue{background:var(--azulclaro-bg); color:var(--azul2);}
  .badge.gray{background:var(--gris-bg); color:var(--gris);}

  .controls{display:flex; flex-wrap:wrap; gap:10px; align-items:center; margin-bottom:14px; background:#fff; padding:14px; border-radius:10px; border:1px solid var(--borde);}
  .controls input[type=text]{flex:1; min-width:220px; padding:9px 12px; border:1px solid var(--borde); border-radius:8px; font-size:14px;}
  .controls select{padding:9px 10px; border:1px solid var(--borde); border-radius:8px; font-size:13px; background:#fff;}
  .controls button{padding:9px 14px; border:1px solid var(--borde); border-radius:8px; background:#fff; cursor:pointer; font-size:13px; color:var(--azul2); font-weight:600;}
  .controls button:hover{background:var(--azulclaro-bg);}
  .result-count{font-size:12.5px; color:var(--gris); margin-bottom:10px;}

  .table-scroll{max-height:68vh; overflow:auto; border-radius:10px; box-shadow:0 1px 3px rgba(0,0,0,.06); background:#fff; border:1px solid var(--borde);}
  table.main{width:100%; border-collapse:collapse; background:#fff;}
  table.main th, table.main td{padding:9px 10px; text-align:left; border-bottom:1px solid var(--borde); font-size:12.5px; vertical-align:top;}
  table.main th{background:#eef2f6; color:var(--azul); font-weight:600; position:sticky; top:0; z-index:5; box-shadow:0 2px 3px rgba(0,0,0,.08); cursor:pointer; user-select:none; font-size:11px; text-transform:uppercase; letter-spacing:.02em;}
  table.main th:hover{background:#e2e9f0;}
  table.main tbody tr:hover{background:#f9fbfd;}
  .contratista{font-weight:600;}
  .objeto-cell{max-width:280px;}
  .objeto-short{display:block;}
  .objeto-full{display:none; margin-top:4px; color:#333;}
  .ver-mas{color:var(--azul2); cursor:pointer; font-size:11px; font-weight:600; margin-left:4px;}
  .money{white-space:nowrap; font-variant-numeric:tabular-nums;}
  .no-results{padding:30px; text-align:center; color:var(--gris);}

  footer{max-width:1400px; margin:20px auto 40px; padding:0 24px; color:var(--gris); font-size:12px; text-align:center;}

  @media print{
    .controls, header{position:static;}
    table.main th{position:static;}
    .table-scroll{max-height:none; overflow:visible;}
  }
</style>
</head>
<body>

<header>
  <h1>Seguimiento de Contratación &mdash; Salud Pública Departamental del Caquetá</h1>
  <p>Segundo semestre 2026 &middot; Generado el <span id="genDate"></span> a partir de "CONTRATACION SP-5.xlsx"</p>
</header>

<div class="wrap">

  <div class="cards" id="cardsRow"></div>

  <h2 class="section-title">Resumen por programa</h2>
  <div style="overflow-x:auto;">
  <table class="resumen" id="resumenTable">
    <thead>
      <tr>
        <th>Programa</th><th>Abogado</th><th>Total 2° sem.</th>
        <th>Inicia julio</th><th>Inicia agosto</th><th>Inicia septiembre</th>
      </tr>
    </thead>
    <tbody id="resumenBody"></tbody>
  </table>
  </div>

  <h2 class="section-title">Listado de contratistas</h2>
  <div class="controls">
    <input type="text" id="searchBox" placeholder="Buscar por contratista, perfil, objeto o programa...">
    <select id="fPrograma"><option value="">Todos los programas</option></select>
    <select id="fAbogado"><option value="">Todos los abogados</option></select>
    <select id="fEstado">
      <option value="">Todos los estados</option>
      <option value="VIGENTE">Vigente</option>
      <option value="PRÓXIMO A INICIAR">Próximo a iniciar</option>
      <option value="PRÓXIMO A VENCER">Próximo a vencer</option>
      <option value="VENCIDO">Vencido</option>
      <option value="SIN PROGRAMACIÓN">Sin programación 2° sem.</option>
    </select>
    <select id="fCdp">
      <option value="">CDP: todos</option>
      <option value="solicitado">Solicitado</option>
      <option value="pendiente">Pendiente</option>
    </select>
    <button id="btnReset">Limpiar filtros</button>
  </div>
  <div class="result-count" id="resultCount"></div>

  <div class="table-scroll">
  <table class="main" id="mainTable">
    <thead>
      <tr>
        <th data-k="programa">Programa</th>
        <th data-k="contratista">Contratista</th>
        <th data-k="perfil">Perfil</th>
        <th data-k="objeto">Objeto contractual</th>
        <th data-k="abogado">Abogado</th>
        <th data-k="valor_producto">Valor mensual</th>
        <th data-k="productos_2sem">N&deg; productos</th>
        <th data-k="valor_cdp">Valor CDP</th>
        <th data-k="inicia_2sem_num">Inicia 2° sem.</th>
        <th data-k="finaliza_2sem_num">Finaliza 2° sem.</th>
        <th data-k="estado_orden">Estado contrato</th>
        <th data-k="cdp_estado">CDP</th>
      </tr>
    </thead>
    <tbody id="mainBody"></tbody>
  </table>
  </div>
  <div class="no-results" id="noResults" style="display:none;">No se encontraron contratos con los filtros aplicados.</div>

</div>

<footer>
  Herramienta de apoyo generada a partir del archivo Excel de contratación. El estado del contrato se calcula automáticamente
  comparando la fecha actual con el mes de inicio/fin del segundo semestre. INSUMOS y renglones sin contratista (rubros de bienes/servicios)
  no se incluyen por no corresponder a personas contratistas.
</footer>

<script>
const DATA = __DATA_JSON__;
const MESES = ["ENERO","FEBRERO","MARZO","ABRIL","MAYO","JUNIO","JULIO","AGOSTO","SEPTIEMBRE","OCTUBRE","NOVIEMBRE","DICIEMBRE"];
function mesNum(m){ if(!m) return null; const i = MESES.indexOf(String(m).toUpperCase()); return i===-1?null:i+1; }

const now = new Date();
const CURRENT_MONTH = now.getMonth()+1;
document.getElementById('genDate').textContent = now.toLocaleDateString('es-CO', {year:'numeric', month:'long', day:'numeric'});

function estadoContrato(inicia, finaliza){
  const i = mesNum(inicia), f = mesNum(finaliza);
  if(!i || !f) return {label:'SIN PROGRAMACIÓN', cls:'gray', orden:5};
  if(CURRENT_MONTH < i) return {label:'PRÓXIMO A INICIAR', cls:'blue', orden:2};
  if(CURRENT_MONTH > f) return {label:'VENCIDO', cls:'red', orden:4};
  if(CURRENT_MONTH === f) return {label:'PRÓXIMO A VENCER', cls:'orange', orden:3};
  return {label:'VIGENTE', cls:'green', orden:1};
}

function fmtMoney(v){
  if(v===null || v===undefined || v==='') return '—';
  return '$ ' + Number(v).toLocaleString('es-CO', {maximumFractionDigits:0});
}

// Precompute derived fields
const rows = DATA.contratistas.map(c => {
  const est = estadoContrato(c.inicia_2sem, c.finaliza_2sem);
  return Object.assign({}, c, {
    estado_label: est.label, estado_cls: est.cls, estado_orden: est.orden,
    inicia_2sem_num: mesNum(c.inicia_2sem) || 99,
    finaliza_2sem_num: mesNum(c.finaliza_2sem) || 99,
  });
});

// ---- Summary cards ----
const total = rows.length;
const vigentes = rows.filter(r=>r.estado_label==='VIGENTE').length;
const proximos = rows.filter(r=>r.estado_label==='PRÓXIMO A INICIAR').length;
const porVencer = rows.filter(r=>r.estado_label==='PRÓXIMO A VENCER').length;
const vencidos = rows.filter(r=>r.estado_label==='VENCIDO').length;
const sinProg = rows.filter(r=>r.estado_label==='SIN PROGRAMACIÓN').length;
const cdpPendiente = rows.filter(r=>r.cdp_estado==='pendiente').length;
const cdpSolicitado = rows.filter(r=>r.cdp_estado==='solicitado').length;

const cards = [
  {num: total, lbl:'Total contratistas', cls:''},
  {num: vigentes, lbl:'Vigentes', cls:'verde'},
  {num: proximos, lbl:'Próximos a iniciar', cls:'azul'},
  {num: porVencer, lbl:'Próximos a vencer (este mes)', cls:'naranja'},
  {num: vencidos, lbl:'Vencidos', cls:'rojo'},
  {num: sinProg, lbl:'Sin programación 2° sem.', cls:'gris'},
  {num: cdpPendiente, lbl:'Con CDP pendiente*', cls:'rojo'},
  {num: cdpSolicitado, lbl:'Con CDP solicitado*', cls:'verde'},
];
document.getElementById('cardsRow').innerHTML = cards.map(c=>
  `<div class="card ${c.cls}"><div class="num">${c.num}</div><div class="lbl">${c.lbl}</div></div>`
).join('');

// ---- Resumen por programa table ----
const resumenBody = document.getElementById('resumenBody');
const programas = Object.keys(DATA.resumen).filter(p => p!=='INSUMOS');
function pillHtml(v){
  if(v==='na') return '<span class="pill na">N/A</span>';
  if(v==='solicitado') return '<span class="pill solicitado">Solicitado</span>';
  return '<span class="pill pendiente">Pendiente</span>';
}
resumenBody.innerHTML = programas.map(p=>{
  const info = DATA.resumen[p];
  const totalProg = rows.filter(r=>r.programa===p).length;
  return `<tr data-programa="${p}">
    <td><strong>${p}</strong></td>
    <td>${info.abogado || '<span style=\\"color:#999\\">Sin asignar</span>'}</td>
    <td>${totalProg}</td>
    <td>${pillHtml(info.cdp.JULIO)}</td>
    <td>${pillHtml(info.cdp.AGOSTO)}</td>
    <td>${pillHtml(info.cdp.SEPTIEMBRE)}</td>
  </tr>`;
}).join('');

// ---- Filters setup ----
const fPrograma = document.getElementById('fPrograma');
const fAbogado = document.getElementById('fAbogado');
[...new Set(rows.map(r=>r.programa))].sort().forEach(p=>{
  const o = document.createElement('option'); o.value=p; o.textContent=p; fPrograma.appendChild(o);
});
[...new Set(rows.map(r=>r.abogado).filter(Boolean))].sort().forEach(a=>{
  const o = document.createElement('option'); o.value=a; o.textContent=a; fAbogado.appendChild(o);
});

let sortKey = null, sortDir = 1;

function render(){
  const q = document.getElementById('searchBox').value.trim().toUpperCase();
  const fp = fPrograma.value, fa = fAbogado.value, fe = document.getElementById('fEstado').value, fc = document.getElementById('fCdp').value;

  let filtered = rows.filter(r=>{
    if(fp && r.programa!==fp) return false;
    if(fa && r.abogado!==fa) return false;
    if(fe && r.estado_label!==fe) return false;
    if(fc && r.cdp_estado!==fc) return false;
    if(q){
      const hay = (r.contratista+' '+r.perfil+' '+(r.objeto||'')+' '+r.programa).toUpperCase();
      if(!hay.includes(q)) return false;
    }
    return true;
  });

  if(sortKey){
    filtered.sort((a,b)=>{
      let va=a[sortKey], vb=b[sortKey];
      if(typeof va==='string') va=va.toUpperCase();
      if(typeof vb==='string') vb=vb.toUpperCase();
      if(va<vb) return -1*sortDir;
      if(va>vb) return 1*sortDir;
      return 0;
    });
  }

  document.getElementById('resultCount').textContent = `${filtered.length} de ${rows.length} contratos`;
  const body = document.getElementById('mainBody');
  const noRes = document.getElementById('noResults');
  if(filtered.length===0){
    body.innerHTML=''; noRes.style.display='block';
  } else {
    noRes.style.display='none';
    body.innerHTML = filtered.map(r=>{
      const objetoShort = (r.objeto||'').length>110 ? r.objeto.slice(0,110)+'…' : (r.objeto||'—');
      const needsExpand = (r.objeto||'').length>110;
      return `<tr>
        <td>${r.programa}</td>
        <td class="contratista">${r.contratista}</td>
        <td>${r.perfil||'—'}</td>
        <td class="objeto-cell">
          <span class="objeto-short">${objetoShort}</span>
          ${needsExpand? `<span class="ver-mas" onclick="this.parentNode.querySelector('.objeto-full').style.display='block'; this.parentNode.querySelector('.objeto-short').style.display='none'; this.style.display='none';">Ver más</span><span class="objeto-full">${r.objeto}</span>`:''}
        </td>
        <td>${r.abogado||'—'}</td>
        <td class="money">${fmtMoney(r.valor_producto)}</td>
        <td style="text-align:center;">${r.productos_2sem ?? '—'}</td>
        <td class="money">${fmtMoney(r.valor_cdp)}</td>
        <td>${r.inicia_2sem||'—'}</td>
        <td>${r.finaliza_2sem||'—'}</td>
        <td><span class="badge ${r.estado_cls}">${r.estado_label}</span></td>
        <td>${r.cdp_estado==='solicitado'?'<span class="badge green">Solicitado</span>': r.cdp_estado==='pendiente'?'<span class="badge red">Pendiente</span>':'<span class="badge gray">N/A</span>'}</td>
      </tr>`;
    }).join('');
  }
}

document.getElementById('searchBox').addEventListener('input', render);
fPrograma.addEventListener('change', render);
fAbogado.addEventListener('change', render);
document.getElementById('fEstado').addEventListener('change', render);
document.getElementById('fCdp').addEventListener('change', render);
document.getElementById('btnReset').addEventListener('click', ()=>{
  document.getElementById('searchBox').value='';
  fPrograma.value=''; fAbogado.value=''; document.getElementById('fEstado').value=''; document.getElementById('fCdp').value='';
  render();
});

document.querySelectorAll('table.main th[data-k]').forEach(th=>{
  th.addEventListener('click', ()=>{
    const k = th.getAttribute('data-k');
    if(sortKey===k) sortDir*=-1; else {sortKey=k; sortDir=1;}
    render();
  });
});

document.querySelectorAll('#resumenBody tr').forEach(tr=>{
  tr.addEventListener('click', ()=>{
    const p = tr.getAttribute('data-programa');
    document.querySelectorAll('#resumenBody tr').forEach(t=>t.classList.remove('active-row'));
    if(fPrograma.value===p){ fPrograma.value=''; }
    else { fPrograma.value=p; tr.classList.add('active-row'); }
    render();
  });
});

render();
</script>
</body>
</html>
"""

HTML = HTML.replace("__DATA_JSON__", DATA_JSON)

with open('seguimiento_contratacion.html', 'w', encoding='utf-8') as f:
    f.write(HTML)

print("OK, bytes:", len(HTML))
