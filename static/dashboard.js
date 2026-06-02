const stateEndpoint = '/api/dashboard/state';
const promptEndpoint = '/api/dashboard/prompt';
const characterEndpointPrefix = '/api/dashboard/characters';

const promptForm = document.getElementById('prompt-form');
const promptInput = document.getElementById('prompt-input');
const resultStatus = document.getElementById('result-status');
const resultText = document.getElementById('result-text');
const managerActiveCommand = document.getElementById('manager-active-command');
const activePartition = document.getElementById('active-partition');
const logStream = document.getElementById('log-stream');
const telemetryCards = document.getElementById('telemetry-cards');
const partitionGrid = document.getElementById('partition-grid');
const characterSelect = document.getElementById('character-select');
const characterName = document.getElementById('character-name');
const characterSex = document.getElementById('character-sex');
const characterHairStyle = document.getElementById('character-hair-style');
const characterHairColor = document.getElementById('character-hair-color');
const saveCharacterButton = document.getElementById('save-character');
const refreshButton = document.getElementById('refresh-button');

let dashboardState = null;

function renderLogEvents(events) {
  if (!logStream) return;
  logStream.innerHTML = '';

  if (!events || events.length === 0) {
    const empty = document.createElement('div');
    empty.className = 'log-entry empty';
    empty.textContent = 'No events yet.';
    logStream.appendChild(empty);
    return;
  }

  events.slice(-8).reverse().forEach((event) => {
    const row = document.createElement('div');
    row.className = 'log-entry';
    const left = document.createElement('span');
    left.textContent = event.kind || event.event || 'event';
    const right = document.createElement('strong');
    right.textContent = event.partition || event.character_id || '-';
    row.append(left, right);
    logStream.appendChild(row);
  });
}

function renderTelemetryMetrics(metrics) {
  if (!telemetryCards) return;
  telemetryCards.innerHTML = '';

  const entries = Object.entries(metrics || {});
  if (entries.length === 0) {
    const empty = document.createElement('article');
    empty.className = 'telemetry-card empty';
    empty.textContent = 'Telemetry snapshot will appear after refresh.';
    telemetryCards.appendChild(empty);
    return;
  }

  entries.forEach(([modelKey, metric]) => {
    const card = document.createElement('article');
    card.className = 'telemetry-card';
    const head = document.createElement('div');
    head.className = 'telemetry-card-head';
    const title = document.createElement('h3');
    title.textContent = metric.model || modelKey;
    const source = document.createElement('span');
    source.textContent = metric.source || 'merged';
    head.append(title, source);
    const count = document.createElement('strong');
    count.textContent = String(metric.request_count ?? 0);
    const meta = document.createElement('p');
    meta.textContent = `${metric.latency_ms ?? 0} ms | ${metric.error_count ?? 0} errors | ${metric.freshness_label || 'fresh'}`;
    card.append(head, count, meta);
    telemetryCards.appendChild(card);
  });
}

function renderPartitions(partitions) {
  if (!partitionGrid) return;
  const currentMarkup = [];
  partitions.forEach((partition) => {
    const occupants = Array.isArray(partition.occupant_ids) && partition.occupant_ids.length > 0
      ? partition.occupant_ids.join(', ')
      : 'No workers assigned';
    currentMarkup.push(`
      <article class="partition-card" data-partition-key="${partition.key}">
        <div class="partition-card-head">
          <h3>${partition.label}</h3>
          <span class="partition-status">${partition.status}</span>
        </div>
        <p class="partition-occupancy">${occupants}</p>
      </article>
    `);
  });
  partitionGrid.innerHTML = currentMarkup.join('');
}

function renderCharacterSelect(characters, selectedCharacterId) {
  if (!characterSelect) return;
  const options = (characters || []).map((character) => {
    const selected = character.character_id === selectedCharacterId ? ' selected' : '';
    return `<option value="${character.character_id}"${selected}>${character.name}</option>`;
  });
  characterSelect.innerHTML = options.join('');
}

function syncCharacterFields(character) {
  if (!character) return;
  if (characterName) characterName.value = character.name || '';
  if (characterSex) characterSex.value = character.sex || 'neutral';
  if (characterHairStyle) characterHairStyle.value = character.hair_style || '';
  if (characterHairColor) characterHairColor.value = character.hair_color || '';
  if (characterSelect && character.character_id) characterSelect.value = character.character_id;
}

function renderState(state) {
  dashboardState = state;

  if (managerActiveCommand) {
    managerActiveCommand.textContent = state.manager?.active_command || 'None';
  }
  if (activePartition) {
    const promptHistory = state.prompt_history || [];
    const latestPartition = promptHistory.length > 0 ? promptHistory[promptHistory.length - 1].partition : 'planning';
    activePartition.textContent = latestPartition;
  }

  renderTelemetryMetrics(state.usage_metrics || {});
  renderLogEvents(state.log_events || []);
  renderPartitions(state.partitions || []);
  renderCharacterSelect(state.characters || [], state.selected_character?.character_id || '');

  const selected = state.selected_character;
  if (selected) {
    syncCharacterFields(selected);
  }
}

async function refreshDashboard() {
  const response = await fetch(stateEndpoint);
  if (!response.ok) {
    if (resultStatus) resultStatus.textContent = 'offline';
    return;
  }

  const state = await response.json();
  renderState(state);
}

async function submitPrompt(prompt) {
  const response = await fetch(promptEndpoint, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ prompt }),
  });
  if (!response.ok) {
    throw new Error('Prompt submission failed');
  }
  return response.json();
}

async function saveCharacter() {
  if (!characterSelect) return;
  const characterId = characterSelect.value;
  const response = await fetch(`${characterEndpointPrefix}/${characterId}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      name: characterName?.value || '',
      sex: characterSex?.value || 'neutral',
      hair_style: characterHairStyle?.value || '',
      hair_color: characterHairColor?.value || '',
    }),
  });
  if (!response.ok) {
    throw new Error('Character update failed');
  }
  return response.json();
}

if (promptForm && promptInput) {
  promptForm.addEventListener('submit', async (event) => {
    event.preventDefault();
    const prompt = promptInput.value.trim();
    if (!prompt) return;

    if (resultStatus) resultStatus.textContent = 'sending';
    try {
      const result = await submitPrompt(prompt);
      if (resultStatus) resultStatus.textContent = 'updated';
      if (resultText) {
        resultText.textContent = `Manager routed the command to ${result.active_partition}.`;
      }
      renderState({
        ...dashboardState,
        manager: result.manager,
        prompt_history: result.prompt_history,
        log_events: result.log_events,
      });
      promptInput.value = '';
    } catch (error) {
      if (resultStatus) resultStatus.textContent = 'error';
      if (resultText) resultText.textContent = 'Unable to submit prompt.';
    }
  });
}

if (saveCharacterButton) {
  saveCharacterButton.addEventListener('click', async () => {
    try {
      await saveCharacter();
      await refreshDashboard();
    } catch (error) {
      if (resultStatus) resultStatus.textContent = 'error';
    }
  });
}

if (refreshButton) {
  refreshButton.addEventListener('click', refreshDashboard);
}

if (characterSelect) {
  characterSelect.addEventListener('change', () => {
    const selected = dashboardState?.characters?.find((character) => character.character_id === characterSelect.value);
    if (selected) syncCharacterFields(selected);
  });
}

refreshDashboard();
setInterval(refreshDashboard, 5000);
