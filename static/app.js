// chaos-wiki frontend — Q&A submission handler

const form = document.getElementById('ask-form');
const input = document.getElementById('ask-input');
const submit = document.getElementById('ask-submit');
const statusEl = document.getElementById('ask-status');
const answerEl = document.getElementById('ask-answer');
const answerBody = document.getElementById('ask-answer-body');
const permalink = document.getElementById('ask-permalink');
const qaList = document.getElementById('qa-list');

function showStatus(message, isError = false) {
  statusEl.hidden = false;
  statusEl.classList.toggle('error', isError);
  statusEl.innerHTML = message;
}

function showLoading() {
  showStatus('Reading the vault <span class="dot"></span><span class="dot"></span><span class="dot"></span>');
}

function hideStatus() {
  statusEl.hidden = true;
}

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  const question = input.value.trim();
  if (!question) return;

  submit.disabled = true;
  answerEl.hidden = true;
  showLoading();

  try {
    const res = await fetch('/ask', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question }),
    });

    if (!res.ok) {
      const err = await res.json().catch(() => ({}));
      throw new Error(err.error || `HTTP ${res.status}`);
    }

    const data = await res.json();

    // Render the answer in the panel
    answerBody.innerHTML = data.html;
    permalink.href = data.url;
    answerEl.hidden = false;
    hideStatus();

    // Optimistically prepend the new Q&A to the sidebar list
    const li = document.createElement('li');
    li.innerHTML = `<a href="${data.url}" class="nav__link nav__link--qa">${data.title}</a>`;
    li.style.opacity = '0';
    qaList.prepend(li);
    requestAnimationFrame(() => {
      li.style.transition = 'opacity 0.4s ease';
      li.style.opacity = '1';
    });

    // Clear the input for the next question
    input.value = '';

    // Smooth-scroll the answer into view inside the panel
    answerBody.scrollTop = 0;

  } catch (err) {
    showStatus(`Error: ${err.message}`, true);
  } finally {
    submit.disabled = false;
  }
});

// Submit on Cmd/Ctrl+Enter for power users
input.addEventListener('keydown', (e) => {
  if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') {
    form.requestSubmit();
  }
});
