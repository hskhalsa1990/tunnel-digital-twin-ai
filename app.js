const canvas = document.getElementById("view");
const ctx = canvas.getContext("2d");
let angle = 0.6, dragging = false;

function project(x, y, z) {
  const rx = x * Math.cos(angle) - z * Math.sin(angle);
  const rz = x * Math.sin(angle) + z * Math.cos(angle);
  const s = 260 / (rz + 22);
  return [180 + rx * s, 190 - (y - 1) * s];
}

function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  for (let z = -10; z <= 10; z += 2) {
    ctx.strokeStyle = z === 2 ? "#ff6b6b" : "#4ea1ff";
    ctx.beginPath();
    for (let i = 0; i <= 30; i++) {
      const t = (Math.PI * i) / 30;
      const [px, py] = project(5 * Math.cos(t), 5 * Math.sin(t), z);
      if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
    }
    ctx.stroke();
  }
}

canvas.onpointerdown = () => (dragging = true);
window.onpointerup = () => (dragging = false);
canvas.onpointermove = (e) => { if (dragging) { angle += e.movementX / 100; draw(); } };
draw();

fetch("/api/latest").then((r) => r.json()).then((d) => {
  const el = document.getElementById("status");
  el.textContent = `Strain ${d.strain} ue: ${d.alert ? "CHECK RING" : "normal"}`;
  el.className = d.alert ? "alert" : "";
}).catch(() => {});
