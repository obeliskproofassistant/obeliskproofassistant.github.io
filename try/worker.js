/* try/worker.js: runs the checker beside the page, so that the page never waits for it. */
"use strict";
importScripts("checker_host.js", "proof_text.js");

const started = (async () => {
  const get = async (name) => {
    const answer = await fetch(name);
    if (!answer.ok) throw new Error(`${name}: ${answer.status}`);
    return answer;
  };
  const [module, library, about] = await Promise.all([
    get("checker.wasm").then((a) => a.arrayBuffer()).then((b) => WebAssembly.compile(b)),
    get("library.bin.gz").then((a) => new Response(a.body.pipeThrough(new DecompressionStream("gzip"))).arrayBuffer()).then((b) => new Uint8Array(b)),
    get("checker.json").then((a) => a.json())]);
  return new Examiner(() => new CheckerHost(module).restore(library), about);
})();

started.then((examiner) => postMessage({ ready: examiner.about }), (error) => postMessage({ failed: String(error) }));

onmessage = async ({ data: { id, source, cursor } }) => {
  const examiner = await started;
  try {
    postMessage({ id, ...examiner.examine(source, cursor) });
  } catch (error) {
    postMessage({ id, stopped: String(error) });
  }
};
