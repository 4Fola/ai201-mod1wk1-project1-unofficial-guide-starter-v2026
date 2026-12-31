// Milestone 4: Safe text-only rendering, with loading and refusal states.
const form = document.querySelector('#ask-form');
const input = document.querySelector('#question');
const button = document.querySelector('#submit');
const status = document.querySelector('#status');
const answer = document.querySelector('#answer');
const sources = document.querySelector('#sources');
const list = document.querySelector('#source-list');

// Milestone 4: Separate cited documents from retrieval candidates.
const retrievedList = document.querySelector('#retrieved-list');

function showSources(target, filenames) {
  target.replaceChildren();

  filenames.forEach(filename => {
    const item = document.createElement('li');
    item.textContent = filename;
    target.appendChild(item);
  });
}
input.addEventListener('input', () => { document.querySelector('#count').textContent = `${input.value.length} / 500`; });
form.addEventListener('submit', async event => {
  event.preventDefault();
  const question = input.value.trim();
  if (!question || question.length > 500) { status.textContent = 'Enter a question of up to 500 characters.'; return; }
  button.disabled = true; status.textContent = 'Searching the guides…'; answer.textContent = '';
  sources.hidden = true; 
  list.replaceChildren();
  retrievedList.replaceChildren();
  try {
    const response = await fetch('/ask', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({question})});
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Request failed.');
    status.textContent = data.refused ? 'Not enough evidence' : 'Based on the city guides';
    answer.textContent = data.answer || 'No answer was returned.';
    // Milestone 4: Display cited and retrieved documents separately.
if (!data.refused) {
  const cited = Array.isArray(data.supporting_sources)
    ? data.supporting_sources
    : [];

  const retrieved = Array.isArray(data.retrieved_sources)
    ? data.retrieved_sources
    : [];

  showSources(list, cited);
  showSources(retrievedList, retrieved);

  sources.hidden = false;

  if (cited.length === 0) {
    const notice = document.createElement('li');
    notice.textContent =
      'No retrieved filename was explicitly cited in the answer.';
    list.appendChild(notice);
  }
}
  } catch (error) { status.textContent = 'Unable to answer'; answer.textContent = error.message; }
  finally { button.disabled = false; }
});
