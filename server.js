// Small API and static server. Run: node server.js
const http = require("http");
const fs = require("fs");
const types = { "index.html": "text/html", "style.css": "text/css", "app.js": "text/javascript" };

http.createServer((req, res) => {
  if (req.url === "/api/latest") {
    const strain = Math.round(100 + Math.random() * 80);
    res.writeHead(200, { "Content-Type": "application/json" });
    return res.end(JSON.stringify({ strain, alert: strain > 160 }));
  }
  const name = req.url === "/" ? "index.html" : req.url.slice(1);
  if (!Object.hasOwn(types, name)) { res.writeHead(404); return res.end("Not found"); }
  res.writeHead(200, { "Content-Type": types[name] });
  fs.createReadStream(`${__dirname}/${name}`).pipe(res);
}).listen(3000, () => console.log("http://localhost:3000"));
