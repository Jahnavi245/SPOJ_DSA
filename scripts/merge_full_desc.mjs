// merge_full_desc.mjs
import fs from 'fs';
const questionsPath = 'C:/Users/JahnaviD/SPOJ_DSA/data/questions.json';
const referencePath = 'C:/Users/JahnaviD/SPOJ_DSA/SPOJ_DSA_Complete_Reference.json';
const questions = JSON.parse(fs.readFileSync(questionsPath, 'utf-8'));
const reference = JSON.parse(fs.readFileSync(referencePath, 'utf-8'));
// Build map code -> description from reference
const codeToDesc = new Map();
for (const topic of reference.topics) {
  for (const prob of topic.problems) {
    if (prob.code) codeToDesc.set(prob.code, prob.description);
  }
}
// Merge
for (const q of questions.questions) {
  const desc = codeToDesc.get(q.question_code);
  if (desc) q.full_description = desc;
}
fs.writeFileSync(questionsPath, JSON.stringify(questions, null, 2), 'utf-8');
console.log('Merged full descriptions into questions.json');
