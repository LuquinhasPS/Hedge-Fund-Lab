// Inserted only into served copies of the archived explorers.
const replayParts = new Map();
function readyForTab(tab) {
  if (!['decisions', 'operations', 'dividends'].includes(tab)) return true;
  const params = new URLSearchParams({bundle: bundle.version});
  if (tab === 'decisions') params.set('portfolio', state.portfolio);
  const url = tab + '.json?' + params;
  const panel = document.getElementById(tab);
  if (replayParts.has(url)) {
    const part = replayParts.get(url);
    if (part) Object.assign(data, part);
    else panel.textContent = 'Carregando registros…';
    return Boolean(part);
  }
  panel.textContent = 'Carregando registros…';
  replayParts.set(url, null);
  fetch(url, {cache: 'no-store'})
    .then(response => {
      if (!response.ok) throw Error();
      return response.json();
    })
    .then(part => {
      replayParts.set(url, part);
      if (state.tab === tab) renderDetails();
    })
    .catch(() => {
      replayParts.delete(url);
      if (tab === 'decisions' && params.get('portfolio') !== state.portfolio) return;
      panel.textContent = 'Não foi possível consultar os registros. Recarregue a página para tentar novamente.';
    });
  return false;
}
