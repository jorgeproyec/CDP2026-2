const { JSDOM } = require("jsdom");
const fs = require("fs");
const html = fs.readFileSync("seguimiento_contratacion.html", "utf-8");

const dom = new JSDOM(html, { runScripts: "dangerously", resources: "usable" });
dom.window.onerror = (msg) => console.log("WINDOW ERROR:", msg);

setTimeout(() => {
  const doc = dom.window.document;
  console.log("cards:", doc.querySelectorAll("#cardsRow .card").length);
  console.log("resumen rows:", doc.querySelectorAll("#resumenBody tr").length);
  console.log("main rows:", doc.querySelectorAll("#mainBody tr").length);
  console.log("result count text:", doc.getElementById("resultCount").textContent);
  console.log("programa options:", doc.getElementById("fPrograma").options.length);
  console.log("abogado options:", doc.getElementById("fAbogado").options.length);

  // simulate search
  const searchBox = doc.getElementById("searchBox");
  searchBox.value = "ZOONOSIS";
  searchBox.dispatchEvent(new dom.window.Event("input"));
  console.log("after search ZOONOSIS:", doc.getElementById("resultCount").textContent);

  searchBox.value = "";
  const fEstado = doc.getElementById("fEstado");
  fEstado.value = "VENCIDO";
  fEstado.dispatchEvent(new dom.window.Event("change"));
  console.log("VENCIDO filter:", doc.getElementById("resultCount").textContent);

  fEstado.value = "";
  fEstado.dispatchEvent(new dom.window.Event("change"));
  const fCdp = doc.getElementById("fCdp");
  fCdp.value = "pendiente";
  fCdp.dispatchEvent(new dom.window.Event("change"));
  console.log("CDP pendiente filter:", doc.getElementById("resultCount").textContent);
}, 500);
