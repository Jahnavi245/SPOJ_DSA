import {
  computeRelatedQuestions,
  difficultyClass,
  getTheme,
  loadDataset,
  setTheme,
} from './data-utils.js';

const code = new URLSearchParams(window.location.search).get('code') || window.location.hash.replace(/^#/, '');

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
  statementLink: document.querySelector('#statementLink'),
  backLinks: document.querySelectorAll('[data-back-home]'),
  tags: document.querySelector('#detailTags'),
  prerequisites: document.querySelector('#detailPrerequisites'),
  companies: document.querySelector('#detailCompanies'),
  similar: document.querySelector('#similarQuestions'),
  next: document.querySelector('#nextQuestions'),
  metadataFlags: document.querySelector('#detailFlags'),
  errorState: document.querySelector('#detailError'),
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
    empty.className = 'empty-note';
    empty.textContent = 'No related questions derived for this item yet.';
    target.append(empty);
    return;
  }

  for (const question of questions) {
    const link = document.createElement('a');
    link.className = 'chip-link chip';
    link.href = `./question.html#${encodeURIComponent(question.question_code)}`;
    link.textContent = `${question.question_code} - ${question.question_name}`;
    target.append(link);
  }
}

async function init() {
  hydrateTheme();

  if (!code) {
    throw new Error('Missing `code` query parameter.');
  }

  const dataset = await loadDataset();
  const questions = dataset.questions;
  const question = questions.find((item) => item.question_code === code.toUpperCase());

  if (!question) {
    throw new Error(`Question code ${code} was not found in data/questions.json.`);
  }

  const related = computeRelatedQuestions(questions, question);

  document.title = `${question.question_code} - ${question.question_name} | SPOJ DSA Dashboard`;
  elements.title.textContent = question.question_name;
  elements.code.textContent = question.question_code;
  elements.description.textContent = question.description || 'No source description is available for this question.';
  elements.difficulty.textContent = question.difficulty;
  elements.difficulty.className = `difficulty-badge ${difficultyClass(question.difficulty)}`;
  elements.topic.textContent = question.topic;
  elements.subtopic.textContent = question.subtopic;
  elements.popularity.textContent = String(question.popularity_score ?? 0);
  elements.sourceFile.textContent = question.source_file ?? 'Unknown source file';
  elements.statementLink.href = question.problem_statement_url;
  elements.statementLink.textContent = 'Open official SPOJ statement';

  for (const link of elements.backLinks) {
    link.href = './index.html';
  }

  chipList(elements.tags, question.tags, 'No tags captured');
  chipList(elements.prerequisites, question.recommended_prerequisites, 'No prerequisites captured');
  chipList(elements.companies, question.companies_asked, 'No company metadata available');
  chipList(elements.metadataFlags, [
    `Solution available: ${question.solution_availability ? 'Yes' : 'No'}`,
    `Editorial available: ${question.editorial_availability ? 'Yes' : 'No'}`,
    `Time limit: ${question.time_limit ?? 'Unavailable'}`,
    `Memory limit: ${question.memory_limit ?? 'Unavailable'}`,
    `Acceptance rate: ${question.acceptance_rate ?? 'Unavailable'}`,
  ], 'Metadata unavailable');
  linkList(elements.similar, related.similar);
  linkList(elements.next, related.next);
}

init().catch((error) => {
  elements.errorState.hidden = false;
  elements.errorState.innerHTML = `<strong>Unable to load question details.</strong><div class="subcopy">${error.message}</div>`;
});