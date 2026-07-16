const { JSDOM } = require("jsdom");
const fs = require("fs");
const html = fs.readFileSync("seguimiento_contratacion.html", "utf-8");
const dom = new JSDOM(html, { runScripts: "dangerously", resources: "usable" });
setTimeout(() => {
  const doc = dom.window.document;
  console.log("main rows:", doc.querySelectorAll("#mainBody tr").length);
  console.log("cards:", [...doc.querySelectorAll("#cardsRow .card .num")].map(e=>e.textContent));
  const searchBox = doc.getElementById("searchBox");
  searchBox.value = "EXPENDIO DE ALIMENTOS";
  searchBox.dispatchEvent(new dom.window.Event("input"));
  console.log("search expendio:", doc.getElementById("resultCount").textContent);
  searchBox.value = "SERGIO DANIEL ORTIZ";
  searchBox.dispatchEvent(new dom.window.Event("input"));
  console.log("search sergio:", doc.getElementById("resultCount").textContent);
  const rows = [...doc.querySelectorAll("#mainBody tr")];
  rows.forEach(r => console.log(r.children[1].textContent, '|', r.children[2].textContent, '|', r.children[5].textContent, '|', r.children[6].textContent, r.children[7].textContent));
}, 500);
