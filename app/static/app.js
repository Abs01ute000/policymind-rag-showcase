const documentsList = document.getElementById('documentsList');
const reindexBtn = document.getElementById('reindexBtn');
const askBtn = document.getElementById('askBtn');
const questionInput = document.getElementById('questionInput');
const answerBlock = document.getElementById('answerBlock');
const fragmentsBlock = document.getElementById('fragmentsBlock');
const sourceDocuments = document.getElementById('sourceDocuments');
const jsonOutput = document.getElementById('jsonOutput');
const statusBadge = document.getElementById('statusBadge');

async function loadDocuments() {
  const res = await fetch('/documents');
  const data = await res.json();
  documentsList.innerHTML = '';
  data.documents.forEach(name => {
    const li = document.createElement('li');
    li.textContent = name;
    documentsList.appendChild(li);
  });
}

async function reindexKnowledgeBase() {
  statusBadge.textContent = 'Indexing...';
  const res = await fetch('/reindex', { method: 'POST' });
  const data = await res.json();
  statusBadge.textContent = `Indexed ${data.chunks_indexed} chunks`;
  jsonOutput.textContent = JSON.stringify(data, null, 2);
  await loadDocuments();
}

async function askQuestion() {
  const question = questionInput.value.trim();
  if (!question) return;

  answerBlock.className = 'answer';
  answerBlock.textContent = 'Searching knowledge base and generating grounded answer...';
  fragmentsBlock.className = 'fragments';
  fragmentsBlock.textContent = 'Retrieving fragments...';
  sourceDocuments.innerHTML = '';

  const res = await fetch('/ask', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question })
  });

  const data = await res.json();
  jsonOutput.textContent = JSON.stringify(data, null, 2);

  answerBlock.textContent = data.answer;

  sourceDocuments.innerHTML = '';
  data.source_documents.forEach(doc => {
    const pill = document.createElement('span');
    pill.className = 'source-pill';
    pill.textContent = doc;
    sourceDocuments.appendChild(pill);
  });

  fragmentsBlock.innerHTML = '';
  data.retrieved_fragments.forEach(fragment => {
    const div = document.createElement('div');
    div.className = 'fragment-item';
    div.innerHTML = `
      <div class="fragment-meta">
        <span>${fragment.document_name}</span>
        <span>score: ${fragment.score}</span>
      </div>
      <div>${fragment.excerpt}</div>
    `;
    fragmentsBlock.appendChild(div);
  });
}

reindexBtn.addEventListener('click', reindexKnowledgeBase);
askBtn.addEventListener('click', askQuestion);

loadDocuments();
