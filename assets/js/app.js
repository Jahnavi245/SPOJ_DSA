import {
  compactNumber,
  difficultyClass,
  fullNumber,
  getTheme,
  loadCompanies,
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
  companies: [],
  search: '',
  difficulty: 'All',
  topic: 'All',
  company: 'All',
  sort: 'question_id',
  page: 1,
  pageSize: 24,
};

const elements = {
  themeButton: document.querySelector('[data-theme-toggle]'),
  searchInput: document.querySelector('#searchInput'),
  difficultyFilter: document.querySelector('#difficultyFilter'),
  topicFilter: document.querySelector('#topicFilter'),
  companyFilter: document.querySelector('#companyFilter'),
  sortFilter: document.querySelector('#sortFilter'),
  pageSizeFilter: document.querySelector('#pageSizeFilter'),
  companyFilterNote: document.querySelector('#companyFilterNote'),
  totalQuestions: document.querySelector('#totalQuestions'),
  visibleQuestions: document.querySelector('#visibleQuestions'),
  totalTopics: document.querySelector('#totalTopics'),
  missingMetadata: document.querySelector('#missingMetadata'),
  insightSummary: document.querySelector('#insightSummary'),
  resultsLabel: document.querySelector('#resultsLabel'),
  questionGrid: document.querySelector('#questionGrid'),
  pagination: document.querySelector('#pagination'),
  topicBars: document.querySelector('#topicBars'),
  difficultyBreakdown: document.querySelector('#difficultyBreakdown'),
  emptyState: document.querySelector('#emptyState'),
  lastGenerated: document.querySelector('#lastGenerated'),
};

function hydrateTheme() {
  setTheme(getTheme());
  elements.themeButton.textContent = document.documentElement.dataset.theme === 'dark' ? 'Switch to light' : 'Switch to dark';
  elements.themeButton.addEventListener('click', () => {
    const nextTheme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    setTheme(nextTheme);
    elements.themeButton.textContent = nextTheme === 'dark' ? 'Switch to light' : 'Switch to dark';
  });
}

function populateFilters() {
  for (const topic of state.topics) {
    const option = document.createElement('option');
    option.value = topic.name;
    option.textContent = `${topic.name} (${fullNumber(topic.question_count)})`;
    elements.topicFilter.append(option);
  }

  if (!state.companies.length) {
    elements.companyFilter.disabled = true;
    elements.companyFilter.innerHTML = '<option selected>No company data yet</option>';
    return;
  }

  elements.companyFilterNote.textContent = 'Filter questions by company once company metadata is present in the dataset.';

  for (const company of state.companies) {
    const option = document.createElement('option');
    option.value = company.name;
    option.textContent = `${company.name} (${fullNumber(company.question_count)})`;
    elements.companyFilter.append(option);
  }
}

function applyFilters() {
  const search = state.search.trim().toLowerCase();

  const filtered = state.allQuestions.filter((question) => {
    if (state.difficulty !== 'All' && question.difficulty !== state.difficulty) {
      return false;
    }

    if (state.topic !== 'All' && question.topic !== state.topic) {
      return false;
    }

    if (state.company !== 'All' && !(question.companies_asked ?? []).includes(state.company)) {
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
  elements.totalQuestions.textContent = fullNumber(metadata.unique_questions);
  elements.visibleQuestions.textContent = fullNumber(state.filteredQuestions.length);
  elements.totalTopics.textContent = fullNumber(metadata.topics);
  elements.missingMetadata.textContent = 'Time, memory, acceptance, and company fields stay null unless they exist in the source JSON.';
  elements.lastGenerated.textContent = new Date(metadata.generated_at).toLocaleString();

  const hiddenCount = metadata.unique_questions - state.filteredQuestions.length;
  elements.resultsLabel.textContent = `${fullNumber(state.filteredQuestions.length)} questions visible${hiddenCount > 0 ? `, ${fullNumber(hiddenCount)} hidden by filters` : ''}`;
  elements.insightSummary.textContent = `${compactNumber(metadata.easy)} easy, ${compactNumber(metadata.medium)} medium, ${compactNumber(metadata.hard)} hard. Popularity is derived from duplicate frequency in the source collection.`;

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
      <div>
        <div class="caption">${topic.name}</div>
        <div class="topic-bar-track"><div class="topic-bar-fill" style="width:${Math.max((topic.question_count / maximum) * 100, 6)}%"></div></div>
      </div>
      <div class="topic-bar-value">${compactNumber(topic.question_count)}</div>
    `;
    return row;
  }));
}

function questionCard(question) {
  const wrapper = document.createElement('article');
  wrapper.className = 'question-card';
  const detailHref = `./question.html#${encodeURIComponent(question.question_code)}`;
  wrapper.innerHTML = `
    <div>
      <div class="caption">${question.question_id}</div>
      <div class="code-badge">${question.question_code}</div>
    </div>
    <div>
      <a class="question-title" href="${detailHref}">${question.question_name}</a>
      <div class="subcopy">${question.description}</div>
    </div>
    <div>
      <div class="pill">${question.topic}</div>
      <div class="mini-note">${question.subtopic}</div>
    </div>
    <div>
      <span class="difficulty-badge ${difficultyClass(question.difficulty)}">${question.difficulty}</span>
    </div>
    <div>
      <div class="caption">Popularity</div>
      <div class="topic-bar-value">${fullNumber(question.popularity_score)}</div>
    </div>
    <div class="button-row">
      <a class="button-secondary button-link" href="${question.problem_statement_url}" target="_blank" rel="noreferrer">Open SPOJ</a>
      <a class="button-ghost button-link" href="${detailHref}">Details</a>
    </div>
  `;
  return wrapper;
}

function renderQuestions() {
  const start = (state.page - 1) * state.pageSize;
  const visibleSlice = state.filteredQuestions.slice(start, start + state.pageSize);
  elements.emptyState.hidden = visibleSlice.length > 0;
  elements.questionGrid.replaceChildren(...visibleSlice.map(questionCard));
}

function createPageButton(label, page, active = false) {
  const button = document.createElement('button');
  button.type = 'button';
  button.textContent = label;
  button.className = active ? 'is-active' : '';
  button.addEventListener('click', () => {
    state.page = page;
    renderQuestions();
    renderPagination();
    window.scrollTo({ top: 0, behavior: 'smooth' });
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

function render() {
  renderStats();
  renderTopicBars();
  renderQuestions();
  renderPagination();
}

function bindEvents() {
  elements.searchInput.addEventListener('input', (event) => {
    state.search = event.target.value;
    applyFilters();
  });

  elements.difficultyFilter.addEventListener('change', (event) => {
    state.difficulty = event.target.value;
    applyFilters();
  });

  elements.topicFilter.addEventListener('change', (event) => {
    state.topic = event.target.value;
    applyFilters();
  });

  elements.companyFilter.addEventListener('change', (event) => {
    state.company = event.target.value;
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
  const [dataset, topics, companies] = await Promise.all([loadDataset(), loadTopics(), loadCompanies()]);
  window.__datasetMetadata = dataset.metadata;
  state.allQuestions = dataset.questions;
  state.filteredQuestions = sortQuestions(dataset.questions, state.sort);
  state.topics = topics;
  state.companies = companies;
  populateFilters();
  bindEvents();
  render();
}

init().catch((error) => {
  elements.emptyState.hidden = false;
  elements.emptyState.innerHTML = `<strong>Unable to load the dashboard.</strong><div class="subcopy">${error.message}</div>`;
});