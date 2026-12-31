import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

test('a failed import stays editable and retries without duplicating the deck', () => {
  const source = readFileSync(new URL('../web/app.mjs', import.meta.url), 'utf8');
  const fields = {'deck-text': {value:'1 Test'}, 'deck-name': {value:'Test'}};
  const messages = [];
  let saved;
  const ctx = {
    importResult:{inputName:'Test', inputText:'1 Test', entries:[{card:{name:'Test'}}]},
    decks:[], game:null, savedGame:null, currentDeckNames:[], report:null, STORE:'test',
    $:id => fields[id] ??= {}, setText:(id,value) => fields[id]={value},
    toast:value => messages.push(value), readConfig(){}, deckOptions(){},
    renderDeckLibrary(){}, previewDeck(){},
    localStorage:{setItem(){throw Error('Storage unavailable')}}
  };
  for (const name of ['persist','saveImportedDeck']) {
    const start = source.indexOf('function '+name+'(');
    runInNewContext(source.slice(start,source.indexOf('\n}',start)+2),ctx);
  }
  ctx.saveImportedDeck();
  assert.ok(ctx.importResult);
  assert.match(fields['import-status'].value,/couldn’t save/);
  assert.equal(messages.length,0);
  const id = ctx.decks[0].id;
  ctx.localStorage.setItem = (_,data) => { saved = JSON.parse(data); };
  ctx.saveImportedDeck();
  assert.deepEqual(saved.decks.map(d=>d.id),[id]);
  assert.equal(ctx.importResult,null);
  assert.match(messages.at(-1),/Deck saved/);
});
