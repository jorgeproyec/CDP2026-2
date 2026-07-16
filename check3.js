const { JSDOM } = require("jsdom");
const fs = require("fs");
const html = fs.readFileSync("seguimiento_contratacion.html", "utf-8");
const dom = new JSDOM(html, { runScripts: "dangerously", resources: "usable" });
setTimeout(() => {
  const doc = dom.window.document;
  const headers = [...doc.querySelectorAll("#mainTable thead th")].map(th => th.textContent.trim());
  console.log("headers:", headers);
  const firstRow = doc.querySelector("#mainBody tr");
  console.log("first row cells:", [...firstRow.children].map(td => td.textContent.trim()));
  console.log("total rows:", doc.querySelectorAll("#mainBody tr").length);
}, 500);
