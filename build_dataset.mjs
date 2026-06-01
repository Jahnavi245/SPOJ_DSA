import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import XLSX from 'xlsx';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const root = __dirname;
const dataDir = path.join(root, 'data');
const rootCsvPath = path.join(root, 'spoj_dsa_master_questions.csv');
const rootExcelPath = path.join(root, 'spoj_dsa_master_questions.xlsx');

fs.mkdirSync(dataDir, { recursive: true });

const preferredFiles = [
  'SPOJ_DSA_Complete_Reference.json',
  'SPOJ_DSA_Extended_Problems.json',
  'SPOJ_DSA_More_Problems.json',
];

const partFiles = fs.readdirSync(root)
  .filter((name) => /^SPOJ_DSA_Part\d+_Problems\.json$/i.test(name))
  .sort((left, right) => {
    const leftNumber = Number(left.match(/Part(\d+)_/i)?.[1] ?? '0');
    const rightNumber = Number(right.match(/Part(\d+)_/i)?.[1] ?? '0');
    return leftNumber - rightNumber;
  });

const sourceFiles = [...preferredFiles, ...partFiles]
  .map((name) => path.join(root, name))
  .filter((filePath) => fs.existsSync(filePath));

function asArray(value) {
  return Array.isArray(value) ? value.filter(Boolean) : [];
}

function normalizeDifficulty(value) {
  const text = String(value ?? '').toLowerCase();
  if (text.includes('easy')) return 'Easy';
  if (text.includes('hard')) return 'Hard';
  return 'Medium';
}

function inferTopic(text) {
  const value = text.toLowerCase();

  if (/segment tree|fenwick|binary indexed tree|range query|lazy propagation|sparse table/.test(value)) return 'Segment Trees';
  if (/trie|aho-corasick|prefix tree/.test(value)) return 'Tries';
  if (/binary search|parametric search|search on answer/.test(value)) return 'Binary Search';
  if (/bit manipulation|bitmask|\bxor\b|\band\b|\bor\b|shift/.test(value)) return 'Bit Manipulation';
  if (/number theory|prime|gcd|lcm|totient|mobius|crt|modular|diophantine|sieve/.test(value)) return 'Number Theory';
  if (/geometry|convex|polygon|triangle|circle|line intersection/.test(value)) return 'Geometry';
  if (/dynamic programming|\bdp\b|knapsack|edit distance|lcs|digit dp|interval dp/.test(value)) return 'Dynamic Programming';
  if (/greedy|activity selection|scheduling/.test(value)) return 'Greedy';
  if (/graph|bfs|dfs|dijkstra|topological|scc|bridge|articulation|flow|matching|union-find|dsu/.test(value)) return 'Graphs';
  if (/backtracking|n-queen|sudoku|constraint/.test(value)) return 'Backtracking';
  if (/recursion|divide and conquer|memoization/.test(value)) return 'Recursion';
  if (/hash|rolling hash|unordered/.test(value)) return 'Hashing';
  if (/heap|priority queue/.test(value)) return 'Heaps';
  if (/\bbst\b|binary search tree/.test(value)) return 'BST';
  if (/tree|lca|subtree|reroot|heavy light|link-cut/.test(value)) return 'Trees';
  if (/queue|deque|0-1 bfs/.test(value)) return 'Queues';
  if (/stack|monotonic stack/.test(value)) return 'Stacks';
  if (/linked list/.test(value)) return 'Linked Lists';
  if (/string|kmp|z-function|suffix|palindrome/.test(value)) return 'Strings';
  if (/array|two pointers|sliding window|sorting/.test(value)) return 'Arrays';
  if (/math|combinatorics|probability|matrix|fibonacci/.test(value)) return 'Mathematics';
  return 'Advanced Data Structures';
}

function inferSubtopic(record, topic) {
  if (record.parentTopic && record.parentTopic !== topic) {
    return record.parentTopic;
  }

  for (const item of [...record.tags, ...record.prerequisiteAlgorithms, ...record.prerequisiteStructures]) {
    if (item) {
      return item;
    }
  }

  return topic;
}

function countRichness(record) {
  return [
    record.title,
    record.description,
    record.parentTopic,
    ...record.tags,
    ...record.prerequisiteAlgorithms,
    ...record.prerequisiteStructures,
    ...record.learningRequirements,
    record.difficultyReasoning,
  ].filter(Boolean).length;
}

function addRecord(target, problem, parentTopic, sourceFile, priorityIndex, sequence) {
  const code = String(problem?.code ?? '').trim();
  if (!code) return;

  const record = {
    code,
    title: String(problem?.title ?? '').trim(),
    link: String(problem?.link ?? '').trim(),
    serial: typeof problem?.serial === 'number' ? problem.serial : null,
    description: String(problem?.description ?? '').trim(),
    independentDifficulty: String(problem?.independent_difficulty ?? '').trim(),
    spojDifficulty: String(problem?.spoj_difficulty ?? '').trim(),
    parentTopic: String(parentTopic ?? '').trim(),
    tags: asArray(problem?.tags).map(String),
    prerequisiteStructures: asArray(problem?.prerequisite_data_structures).map(String),
    prerequisiteAlgorithms: asArray(problem?.prerequisite_algorithms_concepts).map(String),
    learningRequirements: asArray(problem?.learning_requirements).map(String),
    difficultyReasoning: String(problem?.difficulty_reasoning ?? '').trim(),
    sourceFile,
    priorityIndex,
    sequence,
  };

  record.richness = countRichness(record);
  target.push(record);
}

const rawRecords = [];
let sequence = 0;

for (const [priorityIndex, filePath] of sourceFiles.entries()) {
  const source = JSON.parse(fs.readFileSync(filePath, 'utf8'));
  const sourceFile = path.basename(filePath);

  for (const topic of source.topics ?? []) {
    for (const problem of topic.problems ?? []) {
      sequence += 1;
      addRecord(rawRecords, problem, topic.topic, sourceFile, priorityIndex, sequence);
    }
  }

  for (const topic of source.new_topics ?? []) {
    for (const problem of topic.problems ?? []) {
      sequence += 1;
      addRecord(rawRecords, problem, topic.topic, sourceFile, priorityIndex, sequence);
    }
  }

  for (const problem of source.problems ?? []) {
    sequence += 1;
    addRecord(rawRecords, problem, '', sourceFile, priorityIndex, sequence);
  }
}

const groups = new Map();
for (const record of rawRecords) {
  const key = record.code.toUpperCase();
  if (!groups.has(key)) {
    groups.set(key, []);
  }
  groups.get(key).push(record);
}

const uniqueQuestions = [...groups.entries()]
  .sort((left, right) => left[0].localeCompare(right[0]))
  .map(([code, records], index) => {
    const best = [...records].sort((left, right) => {
      if (left.priorityIndex !== right.priorityIndex) return left.priorityIndex - right.priorityIndex;
      if (left.richness !== right.richness) return right.richness - left.richness;
      return left.sequence - right.sequence;
    })[0];

    const searchText = [
      best.parentTopic,
      best.title,
      best.description,
      ...best.tags,
      ...best.prerequisiteStructures,
      ...best.prerequisiteAlgorithms,
      ...best.learningRequirements,
    ].join(' ');

    const topic = inferTopic(searchText);
    const subtopic = inferSubtopic(best, topic);
    const recommendedPrerequisites = [...new Set([
      ...best.prerequisiteStructures,
      ...best.prerequisiteAlgorithms,
      ...best.learningRequirements,
    ].filter(Boolean))];

    return {
      question_id: `SPOJ-${String(index + 1).padStart(5, '0')}`,
      question_name: best.title || code,
      question_code: code,
      difficulty: normalizeDifficulty(best.independentDifficulty || best.spojDifficulty),
      topic,
      subtopic,
      problem_statement_url: best.link || `https://www.spoj.com/problems/${code}/`,
      tags: [...new Set(best.tags)],
      time_limit: null,
      memory_limit: null,
      acceptance_rate: null,
      companies_asked: [],
      similar_problems: [],
      recommended_prerequisites: recommendedPrerequisites,
      solution_availability: false,
      editorial_availability: false,
      description: best.description || best.title || code,
      popularity_score: records.length,
      source_frequency: records.length,
      source_file: best.sourceFile,
      recommended_next_questions: [],
    };
  });

const questionsByTopic = new Map();
for (const question of uniqueQuestions) {
  if (!questionsByTopic.has(question.topic)) {
    questionsByTopic.set(question.topic, []);
  }
  questionsByTopic.get(question.topic).push(question);
}

const topicCounts = [...questionsByTopic.entries()]
  .map(([name, topicQuestions]) => ({
    name,
    question_count: topicQuestions.length,
  }))
  .sort((left, right) => left.name.localeCompare(right.name));

const topics = topicCounts;

const categories = topics.map((topic) => ({
  category: topic.name,
  question_count: topic.question_count,
  subtopics: [...new Map((questionsByTopic.get(topic.name) ?? [])
    .map((question) => [question.subtopic, 0]))
    .keys()]
    .sort((left, right) => left.localeCompare(right))
    .map((name) => ({
      name,
      question_count: (questionsByTopic.get(topic.name) ?? []).filter((question) => question.subtopic === name).length,
    })),
}));

const companies = [];

const metadata = {
  generated_at: new Date().toISOString(),
  source_rows: rawRecords.length,
  unique_questions: uniqueQuestions.length,
  topics: topics.length,
  companies: companies.length,
  easy: uniqueQuestions.filter((question) => question.difficulty === 'Easy').length,
  medium: uniqueQuestions.filter((question) => question.difficulty === 'Medium').length,
  hard: uniqueQuestions.filter((question) => question.difficulty === 'Hard').length,
};

fs.writeFileSync(
  path.join(dataDir, 'questions.json'),
  JSON.stringify({ metadata, questions: uniqueQuestions }, null, 2),
  'utf8',
);

const csvHeaders = [
  'question_id',
  'question_name',
  'question_code',
  'difficulty',
  'topic',
  'subtopic',
  'problem_statement_url',
  'tags',
  'time_limit',
  'memory_limit',
  'acceptance_rate',
  'companies_asked',
  'similar_problems',
  'recommended_prerequisites',
  'solution_availability',
  'editorial_availability',
  'description',
  'popularity_score',
  'source_frequency',
  'recommended_next_questions',
];

function csvEscape(value) {
  const text = Array.isArray(value) ? value.join('|') : String(value ?? '');
  return /[",\n]/.test(text) ? `"${text.replace(/"/g, '""')}"` : text;
}

const csvBody = [csvHeaders.join(',')]
  .concat(uniqueQuestions.map((question) => csvHeaders.map((header) => csvEscape(question[header])).join(',')))
  .join('\n');

fs.writeFileSync(path.join(dataDir, 'questions.csv'), csvBody, 'utf8');
fs.writeFileSync(rootCsvPath, csvBody, 'utf8');
fs.writeFileSync(path.join(dataDir, 'categories.json'), JSON.stringify(categories, null, 2), 'utf8');
fs.writeFileSync(path.join(dataDir, 'topics.json'), JSON.stringify(topics, null, 2), 'utf8');
fs.writeFileSync(path.join(dataDir, 'companies.json'), JSON.stringify(companies, null, 2), 'utf8');

const worksheetRows = uniqueQuestions.map((question) => ({
  question_id: question.question_id,
  question_name: question.question_name,
  question_code: question.question_code,
  difficulty: question.difficulty,
  topic: question.topic,
  subtopic: question.subtopic,
  problem_statement_url: question.problem_statement_url,
  tags: question.tags.join('|'),
  time_limit: question.time_limit ?? '',
  memory_limit: question.memory_limit ?? '',
  acceptance_rate: question.acceptance_rate ?? '',
  companies_asked: question.companies_asked.join('|'),
  similar_problems: question.similar_problems.join('|'),
  recommended_prerequisites: question.recommended_prerequisites.join('|'),
  solution_availability: question.solution_availability,
  editorial_availability: question.editorial_availability,
  description: question.description,
  popularity_score: question.popularity_score,
  source_frequency: question.source_frequency,
  recommended_next_questions: question.recommended_next_questions.join('|'),
  source_file: question.source_file,
}));

const workbook = XLSX.utils.book_new();
XLSX.utils.book_append_sheet(workbook, XLSX.utils.json_to_sheet(worksheetRows), 'Questions');
XLSX.writeFile(workbook, rootExcelPath);

console.log(JSON.stringify({
  source_rows: rawRecords.length,
  unique_questions: uniqueQuestions.length,
  topics: topics.length,
  output: [
    'data/questions.json',
    'data/questions.csv',
    'data/categories.json',
    'data/topics.json',
    'data/companies.json',
    'spoj_dsa_master_questions.csv',
    'spoj_dsa_master_questions.xlsx',
  ],
}, null, 2));