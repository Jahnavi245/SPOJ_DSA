import test from 'node:test';
import assert from 'node:assert/strict';

import {
  computeRelatedQuestions,
  findQuestionByCode,
  hasVerifiedSpojStatement,
  normalizeQuestionCode,
  questionSearchIndex,
  slugify,
  sortQuestions,
} from '../assets/js/data-utils.js';

test('slugify normalizes mixed text into URL-friendly segments', () => {
  assert.equal(slugify(' Segment Tree & Graphs 101 '), 'segment-tree-graphs-101');
  assert.equal(slugify('___Already---Trimmed___'), 'already-trimmed');
});

test('normalizeQuestionCode trims and uppercases codes for lookup', () => {
  assert.equal(normalizeQuestionCode(' palin '), 'PALIN');
  assert.equal(normalizeQuestionCode('abcpath'), 'ABCPATH');
});

test('questionSearchIndex includes searchable fields in lowercase form', () => {
  const searchIndex = questionSearchIndex({
    question_code: 'PALIN',
    question_name: 'The Next Palindrome',
    topic: 'Strings',
    subtopic: 'Palindromes',
    tags: ['math', 'number theory'],
    recommended_prerequisites: ['string basics'],
    description: 'Find the next palindrome number.',
  });

  assert.match(searchIndex, /palin/);
  assert.match(searchIndex, /the next palindrome/);
  assert.match(searchIndex, /strings/);
  assert.match(searchIndex, /number theory/);
  assert.equal(searchIndex, searchIndex.toLowerCase());
});

test('sortQuestions orders by difficulty using the dashboard priority', () => {
  const questions = [
    { question_id: 'SPOJ-00002', question_code: 'B', question_name: 'Beta', difficulty: 'Hard', topic: 'Graphs', popularity_score: 1 },
    { question_id: 'SPOJ-00003', question_code: 'C', question_name: 'Gamma', difficulty: 'Medium', topic: 'Arrays', popularity_score: 2 },
    { question_id: 'SPOJ-00001', question_code: 'A', question_name: 'Alpha', difficulty: 'Easy', topic: 'Strings', popularity_score: 3 },
  ];

  assert.deepEqual(
    sortQuestions(questions, 'difficulty').map((question) => question.question_code),
    ['A', 'C', 'B'],
  );
});

test('sortQuestions orders by popularity descending and breaks ties by name', () => {
  const questions = [
    { question_id: 'SPOJ-00001', question_code: 'BETA', question_name: 'Beta', difficulty: 'Easy', topic: 'Graphs', popularity_score: 4 },
    { question_id: 'SPOJ-00002', question_code: 'ALPHA', question_name: 'Alpha', difficulty: 'Medium', topic: 'Arrays', popularity_score: 4 },
    { question_id: 'SPOJ-00003', question_code: 'GAMMA', question_name: 'Gamma', difficulty: 'Hard', topic: 'Strings', popularity_score: 2 },
  ];

  assert.deepEqual(
    sortQuestions(questions, 'popularity').map((question) => question.question_code),
    ['ALPHA', 'BETA', 'GAMMA'],
  );
});

test('hasVerifiedSpojStatement only trusts curated source files', () => {
  assert.equal(
    hasVerifiedSpojStatement({ source_file: 'SPOJ_DSA_Complete_Reference.json' }),
    true,
  );
  assert.equal(
    hasVerifiedSpojStatement({ source_file: 'SPOJ_DSA_Part20_Problems.json' }),
    false,
  );
});

test('findQuestionByCode matches codes case-insensitively', () => {
  const questions = [
    { question_code: 'PALIN', question_name: 'The Next Palindrome' },
    { question_code: 'ABCPATH', question_name: 'ABC Path' },
  ];

  assert.equal(findQuestionByCode(questions, ' palin ')?.question_name, 'The Next Palindrome');
  assert.equal(findQuestionByCode(questions, 'abcpath')?.question_name, 'ABC Path');
  assert.equal(findQuestionByCode(questions, 'missing'), null);
});

test('computeRelatedQuestions keeps results in-topic and recommends a harder next set', () => {
  const current = {
    question_code: 'PALIN',
    question_name: 'The Next Palindrome',
    difficulty: 'Easy',
    topic: 'Strings',
    tags: ['palindrome', 'math'],
    popularity_score: 5,
  };

  const questions = [
    current,
    {
      question_code: 'AIBOHP',
      question_name: 'Aibohphobia',
      difficulty: 'Medium',
      topic: 'Strings',
      tags: ['palindrome', 'dp'],
      popularity_score: 8,
    },
    {
      question_code: 'ARDA1',
      question_name: 'Pattern Search',
      difficulty: 'Hard',
      topic: 'Strings',
      tags: ['strings'],
      popularity_score: 3,
    },
    {
      question_code: 'BITMAP',
      question_name: 'Bitmap',
      difficulty: 'Medium',
      topic: 'Graphs',
      tags: ['bfs'],
      popularity_score: 10,
    },
  ];

  const related = computeRelatedQuestions(questions, current, 2);

  assert.deepEqual(
    related.similar.map((question) => question.question_code),
    ['AIBOHP', 'ARDA1'],
  );
  assert.deepEqual(
    related.next.map((question) => question.question_code),
    ['AIBOHP', 'ARDA1'],
  );
  assert.ok(related.next.every((question) => question.topic === 'Strings'));
});