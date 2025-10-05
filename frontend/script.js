// frontend/script.js
document.getElementById('runBtn').addEventListener('click', runSimulation);
document.getElementById('historyBtn').addEventListener('click', showHistory);

async function runSimulation() {
  const num_processes = parseInt(document.getElementById('processes').value) || 3;
  const num_rounds = parseInt(document.getElementById('rounds').value) || 5;

  const res = await fetch('/simulate', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ num_processes, num_rounds })
  });

  const data = await res.json();
  renderSimulation(data);
}

function renderSimulation(doc) {
  const lanesDiv = document.getElementById('lanes');
  const output = document.getElementById('output');
  const meta = document.getElementById('meta');

  lanesDiv.innerHTML = '';
  output.textContent = JSON.stringify(doc, null, 2);
  meta.innerHTML = `<strong>Simulation ID:</strong> ${doc._id} — <strong>Processes:</strong> ${doc.num_processes}, <strong>Rounds:</strong> ${doc.num_rounds}`;

  const processes = doc.result.processes;
  // Build lanes
  let html = '<div class="lane-container">';
  for (const pname of Object.keys(processes)) {
    html += `<div class="lane"><div class="lane-title">${pname}</div>`;
    const events = processes[pname].events;
    events.forEach(ev => {
      const cls = ev.type;
      const text = `${ev.type} (${ev.lamport_time})`;
      html += `<div class="event ${cls}">${text}</div>`;
    });
    html += `</div>`; // lane
  }
  html += '</div>';
  lanesDiv.innerHTML = html;
}

async function showHistory() {
  const res = await fetch('/history');
  const docs = await res.json();
  const output = document.getElementById('output');
  output.textContent = JSON.stringify(docs, null, 2);
  document.getElementById('meta').innerHTML = `<strong>History:</strong> ${docs.length} saved runs (latest shown)`;
}
