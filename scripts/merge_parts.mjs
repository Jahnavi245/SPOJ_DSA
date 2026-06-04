// scripts/merge_parts.mjs
// Merge rich descriptions from SPOJ_DSA_Part*_Problems.json files
// into data/questions.json as `full_description`

import { promises as fs } from 'fs';
import path from 'path';

const ROOT = path.resolve('.');
const QUESTIONS_PATH = path.join(ROOT, 'data', 'questions.json');

async function loadPartFiles() {
  const entries = await fs.readdir(ROOT);
  const partFiles = entries.filter(f => /^SPOJ_DSA_Part\d+_Problems\.json$/i.test(f));
  console.log(`Found ${partFiles.length} part files.`);

  // Also include other reference files
  const refFiles = entries.filter(f =>
    /^SPOJ_DSA_(Complete_Reference|Extended_Problems|More_Problems|Curriculum)\.json$/i.test(f)
  );
  console.log(`Found ${refFiles.length} reference files.`);

  const allFiles = [...partFiles, ...refFiles];
  const codeMap = new Map(); // code -> rich problem object

  for (const file of allFiles) {
    try {
      const raw = await fs.readFile(path.join(ROOT, file), 'utf-8');
      const data = JSON.parse(raw);
      // Extract problems from various structures
      extractProblems(data, codeMap);
    } catch (e) {
      console.warn(`Error reading ${file}: ${e.message}`);
    }
  }

  console.log(`Extracted ${codeMap.size} unique problem codes from part/reference files.`);
  return codeMap;
}

function extractProblems(data, codeMap) {
  // Structure 1: data.new_topics[].problems[] (Part files)
  if (data.new_topics) {
    for (const topic of data.new_topics) {
      if (topic.problems) {
        for (const p of topic.problems) {
          if (p.code) codeMap.set(p.code.toUpperCase(), p);
        }
      }
    }
  }
  // Structure 2: data.topics[].problems[] (Reference/Curriculum files)
  if (data.topics) {
    for (const topic of data.topics) {
      if (topic.problems) {
        for (const p of topic.problems) {
          if (p.code) codeMap.set(p.code.toUpperCase(), p);
        }
      }
    }
  }
  // Structure 3: data.additional_topics[].problems[]
  if (data.additional_topics) {
    for (const topic of data.additional_topics) {
      if (topic.problems) {
        for (const p of topic.problems) {
          if (p.code) codeMap.set(p.code.toUpperCase(), p);
        }
      }
    }
  }
  // Structure 4: data.problems[] (flat list)
  if (data.problems && Array.isArray(data.problems)) {
    for (const p of data.problems) {
      if (p.code) codeMap.set(p.code.toUpperCase(), p);
    }
  }
}

function buildFullDescription(richProblem) {
  const parts = [];

  if (richProblem.title) {
    parts.push(`## ${richProblem.title}`);
  }

  if (richProblem.description) {
    parts.push(`\n**Problem:** ${richProblem.description}`);
  }

  if (richProblem.independent_difficulty) {
    parts.push(`\n**Difficulty:** ${richProblem.independent_difficulty}`);
  }

  if (richProblem.prerequisite_data_structures && richProblem.prerequisite_data_structures.length) {
    parts.push(`\n**Data Structures Required:**`);
    for (const ds of richProblem.prerequisite_data_structures) {
      parts.push(`- ${ds}`);
    }
  }

  if (richProblem.prerequisite_algorithms_concepts && richProblem.prerequisite_algorithms_concepts.length) {
    parts.push(`\n**Algorithms & Concepts:**`);
    for (const alg of richProblem.prerequisite_algorithms_concepts) {
      parts.push(`- ${alg}`);
    }
  }

  if (richProblem.learning_requirements && richProblem.learning_requirements.length) {
    parts.push(`\n**Learning Requirements:**`);
    for (const lr of richProblem.learning_requirements) {
      parts.push(`- ${lr}`);
    }
  }

  if (richProblem.difficulty_reasoning) {
    parts.push(`\n**Difficulty Reasoning:** ${richProblem.difficulty_reasoning}`);
  }

  if (richProblem.tags && richProblem.tags.length) {
    parts.push(`\n**Tags:** ${richProblem.tags.join(', ')}`);
  }

  return parts.join('\n');
}

async function main() {
  console.log('Loading part files...');
  const codeMap = await loadPartFiles();

  console.log('Loading questions.json...');
  const raw = await fs.readFile(QUESTIONS_PATH, 'utf-8');
  const data = JSON.parse(raw);
  const questions = data.questions;

  let enriched = 0;
  let alreadyHad = 0;
  let notFound = 0;

  for (const q of questions) {
    const code = (q.question_code || '').toUpperCase();
    if (!code) continue;

    const richProblem = codeMap.get(code);
    if (richProblem) {
      q.full_description = buildFullDescription(richProblem);
      enriched++;
    } else if (!q.full_description) {
      // Use existing description as fallback
      q.full_description = q.description || '';
      notFound++;
    } else {
      alreadyHad++;
    }
  }

  console.log(`Results:`);
  console.log(`  Enriched from part files: ${enriched}`);
  console.log(`  Already had full_description: ${alreadyHad}`);
  console.log(`  Fallback to short description: ${notFound}`);

  console.log('Writing updated questions.json...');
  await fs.writeFile(QUESTIONS_PATH, JSON.stringify(data, null, 2), 'utf-8');
  console.log('Done!');
}

main().catch(err => console.error('Fatal error:', err));
