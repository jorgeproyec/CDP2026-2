const { JSDOM } = require("jsdom");
const fs = require("fs");
const html = fs.readFileSync("seguimiento_contratacion.html", "utf-8");
let errored = false;
const dom = new JSDOM(html, { runScripts: "dangerously", resources: "usable" });
dom.window.onerror = (msg) => { errored = true; console.log("WINDOW ERROR:", msg); };
setTimeout(() => {
  const doc = dom.window.document;
  const th = doc.querySelector("table.main th");
  console.log("th inline top style:", th.style.top);
  console.log("errored:", errored);
  console.log("main rows still:", doc.querySelectorAll("#mainBody tr").length);
  dom.window.dispatchEvent(new dom.window.Event("resize"));
  console.log("after resize, no crash. th top:", th.style.top);
}, 500);
