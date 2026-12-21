const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const { test } = require("node:test");
const vm = require("node:vm");

function player() {
  const document = Object.assign(new EventTarget(), {
    querySelectorAll: () => [],
    getElementById: () => new EventTarget(),
  });
  const context = vm.createContext({ document, window: new EventTarget(), fetch: () => new Promise(() => {}) });
  const script = readFileSync("xduclassvideodownloader/web/static/app.js", "utf8");
  vm.runInContext(script, context);
  const state = vm.runInContext("state", context);
  const master = Object.assign(new EventTarget(), { currentTime: 2, dataset: {} });
  const follower = Object.assign(new EventTarget(), {
    readyState: 4, duration: 10, dataset: { track: "pptVideo" }, paused: true,
  });
  let time = 0;
  const seeks = [];
  Object.defineProperty(follower, "currentTime", {
    get: () => time,
    set(value) { seeks.push(value); time = Math.min(value, follower.duration); },
  });
  state.activeVideos = [master, follower];
  state.syncSource = master;
  context.wireVideoSync();
  return { state, follower, seeks, sync: context.maintainVideoSync };
}

test("canplay after seeking does not seek again during pause or playback", () => {
  const { state, follower, seeks, sync } = player();
  sync(true);
  follower.dispatchEvent(new Event("canplay"));
  state.desiredPlaying = true;
  follower.paused = false;
  follower.dispatchEvent(new Event("canplay"));
  assert.deepEqual(seeks, [2]);
});

test("sync respects track offset, in-flight seeks and the end of a shorter track", () => {
  const { state, follower, seeks, sync } = player();
  state.desiredPlaying = true;
  follower.paused = false;
  state.pptOffset = 1;
  sync(false);
  state.syncSource.currentTime = 12;
  follower.seeking = true;
  sync(false);
  assert.deepEqual(seeks, [3]);
  follower.seeking = false;
  sync(false);
  sync(false);
  assert.deepEqual(seeks, [3, 10]);
});

test("sync tolerates sub-frame drift and never restarts an ended follower", () => {
  const { state, follower, seeks, sync } = player();
  sync(true);
  state.syncSource.currentTime += 0.005;
  sync(true);
  assert.deepEqual(seeks, [2]);

  state.desiredPlaying = true;
  state.syncSource.currentTime = 12;
  follower.ended = true;
  follower.play = () => assert.fail("ended follower must not restart");
  sync(false);
  assert.deepEqual(seeks, [2, 10]);
});
