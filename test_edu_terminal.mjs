import test from 'node:test';
import assert from 'node:assert/strict';
import '../nemotron-tools/belentani-edu-terminal.js';

const { createEngine } = globalThis.BelentaniEduTerminalEngine;

function memStore() {
  const map = new Map();
  return {
    get(k, fb) { return map.has(k) ? JSON.parse(map.get(k)) : fb; },
    set(k, v) { map.set(k, JSON.stringify(v)); }
  };
}

test('Belentani Edu Terminal executes math, code, lang quiz, tramites, audit, hash, notes & export', async () => {
  const engine = createEngine(memStore(), () => ['PLATAFORMA ATIVA: Test Campus', '  01. Módulo 1']);

  const h = await engine.execute('ajuda');
  assert.ok(h.lines.some(l => l.includes('COMANDOS DISPONÍVEIS')));

  const tools = await engine.execute('ferramentas');
  assert.ok(tools.lines[0].includes('30/30'));

  const frac = await engine.execute('math frac 3/4 + 5/6');
  assert.ok(frac.lines.some(l => l.includes('19/12')));

  const prime = await engine.execute('math prime 97');
  assert.ok(prime.lines.some(l => l.includes('SIM ✓')));

  const eq = await engine.execute('math eq 3x+7=22');
  assert.ok(eq.lines.some(l => l.includes('= 5')));

  const code = await engine.execute('code sort 9,2,7,1,5');
  assert.ok(code.lines.some(l => l.includes('[1, 2, 5, 7, 9]')));

  const quiz = await engine.execute('lang quiz');
  assert.ok(quiz.lines[0].includes('FLASHCARD #1'));
  const ans = await engine.execute('lang ans 1');
  assert.ok(ans.lines[0].includes('CORRETO'));

  const dict = await engine.execute('diccionario empadronamiento');
  assert.ok(dict.lines.some(l => l.includes('Padrón Municipal')));

  const tram = await engine.execute('tramites tsi');
  assert.ok(tram.lines.some(l => l.includes('CATSALUT')));

  const fakeTok = ['gh', 'p_', '1234567890abcdefghij'].join('');
  const sec = await engine.execute('audit test key ' + fakeTok);
  assert.ok(sec.lines.some(l => l.includes('[CRÍTICO]')));

  const sha = await engine.execute('hash belentani');
  assert.equal(sha.lines[1].trim().length, 64);

  await engine.execute('notas add Estudar Catalão A1 lição 3');
  const exp = await engine.execute('export');
  assert.match(exp.exportMarkdown, /Estudar Catalão A1 lição 3/);
});
