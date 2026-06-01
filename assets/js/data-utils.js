export const difficultyOrder = { Easy: 1, Medium: 2, Hard: 3 };

export async function loadDataset() {
  const response = await fetch('./data/questions.json');
  if (!response.ok) {
    throw new Error(`Unable to load dataset: ${response.status}`);
  }

  return response.json();
}

export async function loadTopics() {
  const response = await fetch('./data/topics.json');
  if (!response.ok) {
    throw new Error(`Unable to load topics: ${response.status}`);
  }

  return response.json();
}

export async function loadCompanies() {
  const response = await fetch('./data/companies.json');
  if (!response.ok) {
    throw new Error(`Unable to load companies: ${response.status}`);
  }

  return response.json();
}

export function compactNumber(value) {
  return new Intl.NumberFormat('en-US', { notation: 'compact', maximumFractionDigits: 1 }).format(value ?? 0);
}

export function fullNumber(value) {
  return new Intl.NumberFormat('en-US').format(value ?? 0);
}

export function slugify(value) {
  return String(value ?? '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

export function textIncludes(haystack, needle) {
  return haystack.toLowerCase().includes(needle.toLowerCase());
}

export function questionSearchIndex(question) {
  return [
    question.question_code,
    question.question_name,
    question.topic,
    question.subtopic,
    ...(question.tags ?? []),
    ...(question.recommended_prerequisites ?? []),
    question.description,
  ].join(' ').toLowerCase();
}

export function sortQuestions(questions, sortBy) {
  return [...questions].sort((left, right) => {
    switch (sortBy) {
      case 'question_id':
        return left.question_id.localeCompare(right.question_id);
      case 'code':
        return left.question_code.localeCompare(right.question_code);
      case 'difficulty':
        return difficultyOrder[left.difficulty] - difficultyOrder[right.difficulty] || left.question_name.localeCompare(right.question_name);
      case 'topic':
        return left.topic.localeCompare(right.topic) || left.question_name.localeCompare(right.question_name);
      case 'popularity':
        return right.popularity_score - left.popularity_score || left.question_name.localeCompare(right.question_name);
      case 'name':
      default:
        return left.question_name.localeCompare(right.question_name);
    }
  });
}

export function difficultyClass(value) {
  return String(value ?? 'medium').toLowerCase();
}

export function computeRelatedQuestions(questions, current, limit = 5) {
  const sameTopic = questions.filter((question) => question.question_code !== current.question_code && question.topic === current.topic);

  const similar = sameTopic
    .map((question) => ({
      question,
      overlap: (question.tags ?? []).filter((tag) => (current.tags ?? []).includes(tag)).length,
    }))
    .sort((left, right) => right.overlap - left.overlap || right.question.popularity_score - left.question.popularity_score || left.question.question_name.localeCompare(right.question.question_name))
    .slice(0, limit)
    .map((entry) => entry.question);

  const nextTarget = Math.min((difficultyOrder[current.difficulty] ?? 2) + 1, 3);
  const next = sameTopic
    .filter((question) => (difficultyOrder[question.difficulty] ?? 2) >= nextTarget)
    .sort((left, right) => right.popularity_score - left.popularity_score || left.question_name.localeCompare(right.question_name))
    .slice(0, limit);

  return { similar, next };
}

export function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  localStorage.setItem('spoj-dashboard-theme', theme);
}

export function getTheme() {
  return localStorage.getItem('spoj-dashboard-theme') || 'light';
}