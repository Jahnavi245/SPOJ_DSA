import {
  compactNumber,
  difficultyClass,
  findQuestionByCode,
  fullNumber,
  getTheme,
  loadDataset,
  loadTopics,
  questionSearchIndex,
  setTheme,
  sortQuestions,
} from './data-utils.js';

const state = {
  allQuestions: [],
  filteredQuestions: [],
  topics: [],
  search: '',
  difficulty: 'All',
  topic: 'All',
  status: 'All',
  sort: 'question_id',
  page: 1,
  pageSize: 24,
};

const elements = {
  themeButton: document.querySelector('[data-theme-toggle]'),
  searchInput: document.querySelector('#searchInput'),
  openCodeInput: document.querySelector('#openCodeInput'),
  openCodeButton: document.querySelector('#openCodeButton'),
  openCodeStatus: document.querySelector('#openCodeStatus'),
  difficultyFilter: document.querySelector('#difficultyFilter'),
  topicFilter: document.querySelector('#topicFilter'),
  statusFilter: document.querySelector('#statusFilter'),
  sortFilter: document.querySelector('#sortFilter'),
  pageSizeFilter: document.querySelector('#pageSizeFilter'),
  totalQuestions: document.querySelector('#totalQuestions'),
  solvedCount: document.querySelector('#solvedCount'),
  solvedPercent: document.querySelector('#solvedPercent'),
  totalTopics: document.querySelector('#totalTopics'),
  insightSummary: document.querySelector('#insightSummary'),
  resultsLabel: document.querySelector('#resultsLabel'),
  questionGrid: document.querySelector('#questionGrid'),
  pagination: document.querySelector('#pagination'),
  topicBars: document.querySelector('#topicBars'),
  difficultyBreakdown: document.querySelector('#difficultyBreakdown'),
  emptyState: document.querySelector('#emptyState'),
  lastGenerated: document.querySelector('#lastGenerated'),
};

function getProgress() {
  try {
    return JSON.parse(localStorage.getItem('spoj-dsa-status')) || {};
  } catch (e) {
    return {};
  }
}

function getNotes() {
  try {
    return JSON.parse(localStorage.getItem('spoj-dsa-notes')) || {};
  } catch (e) {
    return {};
  }
}

function hydrateTheme() {
  setTheme(getTheme());
  
  const updateThemeButtonText = () => {
    const isDark = document.documentElement.dataset.theme === 'dark';
    elements.themeButton.innerHTML = isDark 
      ? `<svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364-6.364l-.707.707M6.343 17.657l-.707.707m0-12.728l.707.707m11.314 11.314l.707.707M12 17a5 5 0 100-10 5 5 0 000 10z"></path></svg><span>Light Mode</span>`
      : `<svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"></path></svg><span>Dark Mode</span>`;
  };

  updateThemeButtonText();
  
  elements.themeButton.addEventListener('click', () => {
    const nextTheme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    setTheme(nextTheme);
    updateThemeButtonText();
  });
}

function populateFilters() {
  for (const topic of state.topics) {
    const option = document.createElement('option');
    option.value = topic.name;
    option.textContent = `${topic.name} (${fullNumber(topic.question_count)})`;
    elements.topicFilter.append(option);
  }
}

function openQuestionByCode() {
  const codeVal = elements.openCodeInput.value.trim();
  if (!codeVal) return;
  
  const question = findQuestionByCode(state.allQuestions, codeVal);

  if (!question) {
    elements.openCodeStatus.textContent = 'Question code not found in the local dataset.';
    elements.openCodeStatus.style.color = 'var(--danger)';
    return;
  }

  elements.openCodeStatus.textContent = `Opening ${question.question_code}...`;
  elements.openCodeStatus.style.color = 'var(--success)';
  window.location.href = `./question.html#${encodeURIComponent(question.question_code)}`;
}

function applyFilters() {
  const search = state.search.trim().toLowerCase();
  const progress = getProgress();

  const filtered = state.allQuestions.filter((question) => {
    if (state.difficulty !== 'All' && question.difficulty !== state.difficulty) {
      return false;
    }

    if (state.topic !== 'All' && question.topic !== state.topic) {
      return false;
    }

    // Progress Status filter
    const status = progress[question.question_code] || 'unsolved';
    if (state.status !== 'All' && status !== state.status) {
      return false;
    }

    if (search && !questionSearchIndex(question).includes(search)) {
      return false;
    }

    return true;
  });

  state.filteredQuestions = sortQuestions(filtered, state.sort);
  state.page = 1;
  render();
}

function renderStats() {
  const metadata = window.__datasetMetadata;
  const progress = getProgress();
  
  // Calculate solved counts dynamically
  const solvedCodes = Object.keys(progress).filter(code => progress[code] === 'solved');
  // Only count questions that actually exist in allQuestions
  const solvedInCatalog = solvedCodes.filter(code => 
    state.allQuestions.some(q => q.question_code === code)
  ).length;

  const total = metadata.unique_questions;
  const percent = total > 0 ? Math.round((solvedInCatalog / total) * 100) : 0;

  elements.solvedCount.textContent = fullNumber(solvedInCatalog);
  elements.solvedPercent.textContent = `${percent}% of total curriculum completed`;

  elements.totalQuestions.textContent = fullNumber(total);
  elements.totalTopics.textContent = fullNumber(metadata.topics);
  
  elements.lastGenerated.textContent = `Dataset last built: ${new Date(metadata.generated_at).toLocaleString()}`;

  elements.resultsLabel.textContent = `${fullNumber(state.filteredQuestions.length)} questions matching active filters`;
  elements.insightSummary.textContent = `${compactNumber(metadata.easy)} easy, ${compactNumber(metadata.medium)} medium, ${compactNumber(metadata.hard)} hard.`;

  const breakdown = [
    { label: 'Easy', value: metadata.easy, className: 'easy' },
    { label: 'Medium', value: metadata.medium, className: 'medium' },
    { label: 'Hard', value: metadata.hard, className: 'hard' },
  ];

  elements.difficultyBreakdown.replaceChildren(...breakdown.map((item) => {
    const node = document.createElement('span');
    node.className = `difficulty-badge ${item.className}`;
    node.textContent = `${item.label}: ${fullNumber(item.value)}`;
    return node;
  }));
}

function renderTopicBars() {
  const topTopics = [...state.topics].sort((left, right) => right.question_count - left.question_count).slice(0, 8);
  const maximum = topTopics[0]?.question_count ?? 1;

  elements.topicBars.replaceChildren(...topTopics.map((topic) => {
    const row = document.createElement('div');
    row.className = 'topic-bar';
    row.innerHTML = `
      <div class="topic-bar-header">
        <span class="topic-bar-name">${topic.name}</span>
        <span class="topic-bar-value">${compactNumber(topic.question_count)}</span>
      </div>
      <div class="topic-bar-track">
        <div class="topic-bar-fill" style="width: 0%"></div>
      </div>
    `;
    
    // Trigger animation after append
    setTimeout(() => {
      const fill = row.querySelector('.topic-bar-fill');
      if (fill) {
        fill.style.width = `${Math.max((topic.question_count / maximum) * 100, 6)}%`;
      }
    }, 50);

    return row;
  }));
}

function questionCard(question, progress) {
  const wrapper = document.createElement('article');
  wrapper.className = 'question-card';
  const detailHref = `./question.html#${encodeURIComponent(question.question_code)}`;

  const status = progress[question.question_code] || 'unsolved';
  let badgeText = 'unsolved';
  let badgeClass = 'unsolved';
  if (status === 'solved') {
    badgeText = 'solved';
    badgeClass = 'solved';
  } else if (status === 'in-progress') {
    badgeText = 'in progress';
    badgeClass = 'in-progress';
  }

  wrapper.innerHTML = `
    <div data-label="ID" class="question-id">${question.question_id}</div>
    <div data-label="Code"><span class="question-code-badge">${question.question_code}</span></div>
    <div data-label="Title">
      <a class="question-title" href="${detailHref}">${question.question_name}</a>
    </div>
    <div data-label="Topic" class="question-topic">${question.topic}</div>
    <div data-label="Difficulty">
      <span class="difficulty-badge ${difficultyClass(question.difficulty)}">${question.difficulty}</span>
    </div>
    <div data-label="Status">
      <span class="status-badge ${badgeClass}">${badgeText}</span>
    </div>
    <div data-label="Actions">
      <a class="button-secondary" href="${detailHref}" style="font-size: 0.8rem; padding: 6px 12px;">Details</a>
    </div>
  `;
  return wrapper;
}

function renderQuestions() {
  const progress = getProgress();
  const start = (state.page - 1) * state.pageSize;
  const visibleSlice = state.filteredQuestions.slice(start, start + state.pageSize);
  elements.emptyState.hidden = visibleSlice.length > 0;
  elements.questionGrid.replaceChildren(...visibleSlice.map(q => questionCard(q, progress)));
}

function createPageButton(label, page, active = false) {
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = label;
  button.className = active ? 'is-active' : 'button-secondary';
  button.addEventListener('click', () => {
    state.page = page;
    renderQuestions();
    renderPagination();
    // Scroll explorer panel back to top
    const explorerEl = document.querySelector('.explorer-panel');
    if (explorerEl) {
      explorerEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  });
  return button;
}

function renderPagination() {
  const totalPages = Math.max(Math.ceil(state.filteredQuestions.length / state.pageSize), 1);
  const pages = new Set([1, totalPages, state.page - 1, state.page, state.page + 1].filter((page) => page >= 1 && page <= totalPages));
  const nodes = [];

  nodes.push(createPageButton('Prev', Math.max(1, state.page - 1)));

  let previousPage = 0;
  for (const page of [...pages].sort((left, right) => left - right)) {
    if (page - previousPage > 1) {
      const gap = document.createElement('span');
      gap.className = 'empty-note';
      gap.textContent = '...';
      nodes.push(gap);
    }
    nodes.push(createPageButton(String(page), page, page === state.page));
    previousPage = page;
  }

  nodes.push(createPageButton('Next', Math.min(totalPages, state.page + 1)));
  elements.pagination.replaceChildren(...nodes);
}

function renderNotesView() {
  const notes = getNotes();
  const progress = getProgress();
  
  // Find all questions that have saved notes/code
  const questionsWithNotes = state.allQuestions.filter(q => {
    return notes[q.question_code] && notes[q.question_code].trim() !== '';
  });
  
  const container = document.getElementById('notesQuestionGrid');
  const emptyState = document.getElementById('notesEmptyState');
  
  container.replaceChildren();
  
  if (questionsWithNotes.length === 0) {
    emptyState.style.display = 'flex';
    return;
  }
  
  emptyState.style.display = 'none';
  
  const elementsList = questionsWithNotes.map(q => {
    return questionCard(q, progress);
  });
  container.append(...elementsList);
}

function render() {
  renderStats();
  renderTopicBars();
  renderQuestions();
  renderPagination();
}

function setupSidebarNavigation() {
  const menuItems = document.querySelectorAll('.sidebar-menu-item');
  menuItems.forEach(item => {
    item.addEventListener('click', () => {
      const target = item.dataset.viewTarget;
      
      // Update active menu class
      menuItems.forEach(mi => mi.classList.remove('active'));
      item.classList.add('active');
      
      // Switch view panel
      document.querySelectorAll('.view-panel').forEach(panel => {
        panel.classList.remove('active');
      });
      document.getElementById(`${target}View`).classList.add('active');

      if (target === 'notes') {
        renderNotesView();
      } else if (target === 'dashboard') {
        // Refresh stats on return to dashboard
        renderStats();
        renderTopicBars();
      }
    });
  });
}

function bindEvents() {
  elements.searchInput.addEventListener('input', (event) => {
    state.search = event.target.value;
    applyFilters();
  });

  elements.openCodeButton.addEventListener('click', () => {
    openQuestionByCode();
  });

  elements.openCodeInput.addEventListener('keydown', (event) => {
    if (event.key === 'Enter') {
      event.preventDefault();
      openQuestionByCode();
    }
  });

  elements.difficultyFilter.addEventListener('change', (event) => {
    state.difficulty = event.target.value;
    applyFilters();
  });

  elements.topicFilter.addEventListener('change', (event) => {
    state.topic = event.target.value;
    applyFilters();
  });

  elements.statusFilter.addEventListener('change', (event) => {
    state.status = event.target.value;
    applyFilters();
  });

  elements.sortFilter.addEventListener('change', (event) => {
    state.sort = event.target.value;
    state.filteredQuestions = sortQuestions(state.filteredQuestions, state.sort);
    render();
  });

  elements.pageSizeFilter.addEventListener('change', (event) => {
    state.pageSize = Number(event.target.value);
    state.page = 1;
    renderQuestions();
    renderPagination();
  });
}

async function init() {
  hydrateTheme();
  const [dataset, topics] = await Promise.all([loadDataset(), loadTopics()]);
  window.__datasetMetadata = dataset.metadata;
  state.allQuestions = dataset.questions;
  state.filteredQuestions = sortQuestions(dataset.questions, state.sort);
  state.topics = topics;
  
  populateFilters();
  setupSidebarNavigation();
  bindEvents();
  render();
}

init().catch((error) => {
  elements.emptyState.hidden = false;
  elements.emptyState.innerHTML = `<strong>Unable to load the dashboard.</strong><div class="subcopy">${error.message}</div>`;
});