import {
  computeRelatedQuestions,
  difficultyClass,
  getTheme,
  loadDataset,
  setTheme,
} from './data-utils.js';

// Retrieve question code from URL search param or URL hash
const getQuestionCode = () => {
  return new URLSearchParams(window.location.search).get('code') || window.location.hash.replace(/^#/, '');
};

const elements = {
  themeButton: document.querySelector('[data-theme-toggle]'),
  title: document.querySelector('#detailTitle'),
  code: document.querySelector('#detailCode'),
  description: document.querySelector('#detailDescription'),
  difficulty: document.querySelector('#detailDifficulty'),
  topic: document.querySelector('#detailTopic'),
  subtopic: document.querySelector('#detailSubtopic'),
  popularity: document.querySelector('#detailPopularity'),
  sourceFile: document.querySelector('#detailSourceFile'),
  tags: document.querySelector('#detailTags'),
  prerequisites: document.querySelector('#detailPrerequisites'),
  companies: document.querySelector('#detailCompanies'),
  companySection: document.querySelector('#companySection'),
  similar: document.querySelector('#similarQuestions'),
  next: document.querySelector('#nextQuestions'),
  metadataFlags: document.querySelector('#detailFlags'),
  errorState: document.querySelector('#detailError'),
  fullDescription: document.querySelector('#fullDescriptionContent'),
  fullDescriptionPanel: document.querySelector('#fullDescriptionPanel'),
};

/**
 * Render the structured full_description markdown into styled HTML sections.
 */
function renderFullDescription(fullDesc) {
  if (!fullDesc || !elements.fullDescription) {
    if (elements.fullDescriptionPanel) elements.fullDescriptionPanel.hidden = true;
    return;
  }

  const lines = fullDesc.split('\n');
  let html = '';
  let inList = false;
  let currentSectionTitle = '';

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed) {
      if (inList) { html += '</ul>'; inList = false; }
      continue;
    }

    // ## Heading → title (skip, already shown in hero)
    if (trimmed.startsWith('## ')) continue;

    // **Problem:** ...
    if (trimmed.startsWith('**Problem:**')) {
      if (inList) { html += '</ul>'; inList = false; }
      const text = trimmed.replace('**Problem:**', '').trim();
      html += `<div class="problem-statement">${text}</div>`;
      continue;
    }

    // **Difficulty:** ...
    if (trimmed.startsWith('**Difficulty:**')) {
      if (inList) { html += '</ul>'; inList = false; }
      const text = trimmed.replace('**Difficulty:**', '').trim();
      html += `<div style="margin-bottom:12px;"><strong>Difficulty Level:</strong> <span class="chip">${text}</span></div>`;
      continue;
    }

    // **Difficulty Reasoning:** ...
    if (trimmed.startsWith('**Difficulty Reasoning:**')) {
      if (inList) { html += '</ul>'; inList = false; }
      const text = trimmed.replace('**Difficulty Reasoning:**', '').trim();
      html += `<div class="desc-section"><div class="desc-section-title">💡 Difficulty Reasoning</div><p class="difficulty-reasoning">${text}</p></div>`;
      continue;
    }

    // **Tags:** ...
    if (trimmed.startsWith('**Tags:**')) {
      if (inList) { html += '</ul>'; inList = false; }
      const text = trimmed.replace('**Tags:**', '').trim();
      const tags = text.split(',').map(t => t.trim()).filter(Boolean);
      html += `<div class="desc-section"><div class="desc-section-title">🏷️ Tags</div><div class="tag-row">`;
      for (const tag of tags) {
        html += `<span class="chip">${tag}</span>`;
      }
      html += `</div></div>`;
      continue;
    }

    // **Section Title:** (e.g. Data Structures Required, Algorithms & Concepts, Learning Requirements)
    const sectionMatch = trimmed.match(/^\*\*(.+?):\*\*$/);
    if (sectionMatch) {
      if (inList) { html += '</ul>'; inList = false; }
      currentSectionTitle = sectionMatch[1];
      // Map section titles to icons
      const icons = {
        'Data Structures Required': '🗂️',
        'Algorithms & Concepts': '⚙️',
        'Learning Requirements': '📚',
      };
      const icon = icons[currentSectionTitle] || '📌';
      html += `<div class="desc-section"><div class="desc-section-title">${icon} ${currentSectionTitle}</div>`;
      continue;
    }

    // - List items
    if (trimmed.startsWith('- ')) {
      if (!inList) { html += '<ul>'; inList = true; }
      const text = trimmed.substring(2);
      html += `<li>${text}</li>`;
      continue;
    }

    // Fallback: plain paragraph
    if (inList) { html += '</ul>'; inList = false; }
    html += `<p>${trimmed}</p>`;
  }

  if (inList) html += '</ul>';
  // Close any open desc-section
  const openSections = (html.match(/<div class="desc-section">/g) || []).length;
  const closeSections = (html.match(/<\/div><\/div>/g) || []).length;
  // Add closing divs for sections that ended with lists
  html = html.replace(/<\/ul>(?=\s*<div class="desc-section">|\s*$)/g, '</ul></div>');

  elements.fullDescription.innerHTML = html;
  elements.fullDescriptionPanel.hidden = false;
}

function hydrateTheme() {
  setTheme(getTheme());
  
  const updateText = () => {
    elements.themeButton.textContent = document.documentElement.dataset.theme === 'dark' ? 'Light Mode' : 'Dark Mode';
  };
  
  updateText();
  elements.themeButton.addEventListener('click', () => {
    const nextTheme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    setTheme(nextTheme);
    updateText();
  });
}

function chipList(target, values, fallback) {
  target.replaceChildren();
  const items = values?.length ? values : [fallback];
  for (const value of items) {
    const node = document.createElement('span');
    node.className = 'chip';
    node.textContent = value;
    target.append(node);
  }
}

function linkList(target, questions) {
  target.replaceChildren();
  if (!questions.length) {
    const empty = document.createElement('span');
    empty.className = 'subcopy';
    empty.textContent = 'No related questions derived.';
    target.append(empty);
    return;
  }

  for (const question of questions) {
    const item = document.createElement('a');
    item.className = 'link-list-item';
    item.href = `./question.html#${encodeURIComponent(question.question_code)}`;
    item.innerHTML = `
      <span>${question.question_name}</span>
      <span class="code">${question.question_code}</span>
    `;
    target.append(item);
  }
}

let debounceTimer;
function setupWorkspace(questionCode) {
  const statusButtons = document.querySelectorAll('.status-btn');
  const solutionTextarea = document.getElementById('solutionCode');
  const saveIndicator = document.getElementById('saveIndicator');

  // Load Status
  let statusStore = {};
  try {
    statusStore = JSON.parse(localStorage.getItem('spoj-dsa-status')) || {};
  } catch (e) {
    statusStore = {};
  }
  const currentStatus = statusStore[questionCode] || 'unsolved';
  
  statusButtons.forEach(btn => {
    btn.classList.remove('active');
    if (btn.dataset.status === currentStatus) {
      btn.classList.add('active');
    }
    
    btn.addEventListener('click', () => {
      statusButtons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      
      const newStatus = btn.dataset.status;
      let store = {};
      try {
        store = JSON.parse(localStorage.getItem('spoj-dsa-status')) || {};
      } catch (e) {
        store = {};
      }
      store[questionCode] = newStatus;
      localStorage.setItem('spoj-dsa-status', JSON.stringify(store));
    });
  });

  // Load Notes
  let notesStore = {};
  try {
    notesStore = JSON.parse(localStorage.getItem('spoj-dsa-notes')) || {};
  } catch (e) {
    notesStore = {};
  }
  solutionTextarea.value = notesStore[questionCode] || '';

  // Input Save with Debounce (500ms)
  solutionTextarea.addEventListener('input', () => {
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
      const val = solutionTextarea.value;
      let store = {};
      try {
        store = JSON.parse(localStorage.getItem('spoj-dsa-notes')) || {};
      } catch (e) {
        store = {};
      }
      store[questionCode] = val;
      localStorage.setItem('spoj-dsa-notes', JSON.stringify(store));
      
      // Flash save indicator
      saveIndicator.classList.add('active');
      setTimeout(() => {
        saveIndicator.classList.remove('active');
      }, 1500);
    }, 500);
  });
}

async function init() {
  hydrateTheme();

  const code = getQuestionCode();
  if (!code) {
    throw new Error('Missing question code hash or query parameter (e.g. question.html#PALIN).');
  }

  const dataset = await loadDataset();
  const questions = dataset.questions;
  const question = questions.find((item) => item.question_code === code.toUpperCase());

  if (!question) {
    throw new Error(`Question code "${code}" was not found in the local dataset.`);
  }

  const related = computeRelatedQuestions(questions, question);

  document.title = `${question.question_code} - ${question.question_name} | SPOJ DSA Workspace`;
  elements.title.textContent = question.question_name;
  elements.code.textContent = question.question_code;
  elements.description.textContent = question.description || 'No description summary is available for this question.';
  renderFullDescription(question.full_description);
  elements.difficulty.textContent = question.difficulty;
  elements.difficulty.className = `difficulty-badge ${difficultyClass(question.difficulty)}`;
  elements.topic.textContent = question.topic;
  elements.subtopic.textContent = question.subtopic;
  elements.popularity.textContent = String(question.popularity_score ?? 0);
  elements.sourceFile.textContent = question.source_file ?? 'Unknown source file';

  chipList(elements.tags, question.tags, 'No tags captured');
  chipList(elements.prerequisites, question.recommended_prerequisites, 'No prerequisites captured');
  
  if (question.companies_asked && question.companies_asked.length > 0) {
    elements.companySection.hidden = false;
    chipList(elements.companies, question.companies_asked, 'No company metadata');
  } else {
    elements.companySection.hidden = true;
  }

  chipList(elements.metadataFlags, [
    `Solution available: ${question.solution_availability ? 'Yes' : 'No'}`,
    `Editorial available: ${question.editorial_availability ? 'Yes' : 'No'}`,
    `Time limit: ${question.time_limit ?? 'Unavailable'}`,
    `Memory limit: ${question.memory_limit ?? 'Unavailable'}`,
    `Acceptance rate: ${question.acceptance_rate ?? 'Unavailable'}`,
  ], 'Metadata unavailable');

  linkList(elements.similar, related.similar);
  linkList(elements.next, related.next);

  // Setup the interactive status toggling and text notes auto-saving
  setupWorkspace(question.question_code);
}

// Listen for URL hash changes to handle dynamic updates on clicks
window.addEventListener('hashchange', () => {
  window.location.reload();
});

init().catch((error) => {
  elements.errorState.hidden = false;
  elements.errorState.innerHTML = `<strong>Unable to load question details.</strong><div class="subcopy">${error.message}</div>`;
  // Hide details grid on error
  const layout = document.querySelector('.detail-layout');
  if (layout) layout.style.display = 'none';
  const heroContent = document.querySelector('.detail-hero-content');
  if (heroContent) heroContent.style.display = 'none';
});