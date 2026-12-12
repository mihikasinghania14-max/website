/* Very quiet, very short interface sounds, synthesised in the browser (no audio files).
   Off by default. The round sound button in the header turns them on; the choice is remembered
   across pages (localStorage). Browsers only allow sound after a click/tap/key on the page, so the
   first sound on a page plays after the visitor's first interaction.

   Where they play:
     shelf books, binders, pencils, easel (hover)  soft wooden tick
     chess knight (hover, shelf) / Chess page      chess move: a piece set down on a board
     gumball trophy (hover)                        tiny rattle
     race bib (hover)                              two soft start beeps
     Index folder tab (click)                      paper flick
     Gallery: open / next / previous / close       soft click
     sound button turned on                        one short confirmation chirp           */
(function () {
  'use strict';
  var KEY = 'ms-sound', ctx = null, master = null, last = 0;
  window.__sfx = { played: [] };

  function on() {
    var b = document.querySelector('button[aria-pressed]');
    return !!b && b.getAttribute('aria-pressed') === 'true';
  }
  function audio() {
    if (!ctx) {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      ctx = new AC();
      master = ctx.createGain();
      master.gain.value = 0.55;          // overall level: keep it subtle
      master.connect(ctx.destination);
    }
    if (ctx.state === 'suspended') ctx.resume().catch(function () {});
    return ctx;
  }
  function noise(dur) {
    var len = Math.max(1, Math.floor(ctx.sampleRate * dur));
    var buf = ctx.createBuffer(1, len, ctx.sampleRate), d = buf.getChannelData(0);
    for (var i = 0; i < len; i++) d[i] = Math.random() * 2 - 1;
    var src = ctx.createBufferSource();
    src.buffer = buf;
    return src;
  }
  function env(g, t, peak, attack, decay) {
    g.gain.setValueAtTime(0.0001, t);
    g.gain.exponentialRampToValueAtTime(peak, t + attack);
    g.gain.exponentialRampToValueAtTime(0.0001, t + attack + decay);
  }
  function knock(t, freq, q, peak, decay, body) {
    var n = noise(decay + 0.02), f = ctx.createBiquadFilter(), g = ctx.createGain();
    f.type = 'bandpass'; f.frequency.value = freq; f.Q.value = q;
    n.connect(f); f.connect(g); g.connect(master);
    env(g, t, peak, 0.002, decay);
    n.start(t); n.stop(t + decay + 0.03);
    if (body) {
      var o = ctx.createOscillator(), og = ctx.createGain();
      o.type = 'sine'; o.frequency.setValueAtTime(body, t); o.frequency.exponentialRampToValueAtTime(body * 0.6, t + 0.06);
      o.connect(og); og.connect(master);
      env(og, t, peak * 0.9, 0.002, 0.07);
      o.start(t); o.stop(t + 0.1);
    }
  }
  function tone(t, freq, dur, peak, type) {
    var o = ctx.createOscillator(), g = ctx.createGain();
    o.type = type || 'sine'; o.frequency.value = freq;
    o.connect(g); g.connect(master);
    env(g, t, peak, 0.004, dur);
    o.start(t); o.stop(t + dur + 0.02);
  }
  var SOUNDS = {
    tick: function (t) { knock(t, 2600, 6, 0.05, 0.035); },
    chess: function (t) { knock(t, 1500, 3.5, 0.16, 0.06, 210); knock(t + 0.012, 3200, 8, 0.05, 0.03); },
    rattle: function (t) { for (var i = 0; i < 4; i++) knock(t + i * 0.028 + Math.random() * 0.008, 3800 + i * 300, 9, 0.035, 0.02); },
    beeps: function (t) { tone(t, 660, 0.05, 0.035, 'triangle'); tone(t + 0.11, 990, 0.07, 0.035, 'triangle'); },
    paper: function (t) {
      var n = noise(0.09), f = ctx.createBiquadFilter(), g = ctx.createGain();
      f.type = 'highpass'; f.frequency.setValueAtTime(1800, t); f.frequency.linearRampToValueAtTime(4200, t + 0.08);
      n.connect(f); f.connect(g); g.connect(master);
      env(g, t, 0.05, 0.01, 0.07); n.start(t); n.stop(t + 0.1);
    },
    click: function (t) { knock(t, 2000, 5, 0.06, 0.025); },
    chirp: function (t) { tone(t, 880, 0.05, 0.04, 'sine'); tone(t + 0.06, 1320, 0.06, 0.035, 'sine'); }
  };
  function play(name, force) {
    if (!force && !on()) return;
    var now = performance.now();
    if (now - last < 45) return;          // never stack sounds when sweeping across the shelf
    last = now;
    var c = audio();
    if (!c) return;
    var go = function () { try { SOUNDS[name](c.currentTime + 0.005); window.__sfx.played.push(name); } catch (e) {} };
    if (c.state === 'running') { go(); return; }
    // A new audio context starts paused and resumes a moment later: wait for it instead of dropping the sound.
    // If the browser still blocks sound (no click on the site yet), it stays silent until the first click.
    var t0 = performance.now();
    c.resume().then(function () {
      if (c.state === 'running' && performance.now() - t0 < 400) go();
      else window.__sfx.played.push(name + ':late');
    }, function () { window.__sfx.played.push(name + ':locked'); });
  }
  window.__sfx.play = play;

  function closest(el, sel) { return el && el.closest ? el.closest(sel) : null; }
  // hover sounds (mouse only; touch screens skip them)
  document.addEventListener('pointerover', function (e) {
    if (e.pointerType && e.pointerType !== 'mouse') return;
    var t = e.target, from = e.relatedTarget, hit;
    var pick = [['.knight', 'chess'], ['.trophy', 'rattle'], ['.bib', 'beeps'], ['.sp', 'tick']];
    for (var i = 0; i < pick.length; i++) {
      hit = closest(t, pick[i][0]);
      if (hit && !(from && hit.contains(from))) { play(pick[i][1]); return; }
    }
  }, true);
  // click sounds
  document.addEventListener('click', function (e) {
    var t = e.target;
    var btn = closest(t, 'button[aria-pressed]');
    if (btn) {
      // the page's own handler flips the state just after this; read it once it has
      setTimeout(function () {
        var nowOn = on();
        try { localStorage.setItem(KEY, nowOn ? '1' : '0'); } catch (err) {}
        if (nowOn) { audio(); play('chirp', true); }
      }, 30);
      return;
    }
    audio();  // any click unlocks audio for later hover sounds
    if (closest(t, '.tab')) play('paper');
    else if (closest(t, '.art') || closest(t, '.ov')) play('click');
  }, true);
  document.addEventListener('keydown', function () { if (on()) audio(); }, true);
  document.addEventListener('pointerdown', function () { if (on()) audio(); }, true);
  document.addEventListener('touchstart', function () { if (on()) audio(); }, { capture: true, passive: true });

  // restore the visitor's choice from the previous page
  function restore() {
    var want = false;
    try { want = localStorage.getItem(KEY) === '1'; } catch (err) {}
    var b = document.querySelector('button[aria-pressed]');
    if (want && b && b.getAttribute('aria-pressed') !== 'true' && b.onclick) b.onclick.call(b, new Event('click'));
    if (want) audio();   // after a click-through from another page of the site, browsers let this start right away
    // the Chess page greets with a single move once sound is available
    if (document.body.getAttribute('data-page') === 'Chess') {
      var done = false;
      var greet = function () { if (!done && on()) { done = true; audio(); setTimeout(function () { play('chess'); }, 60); } };
      document.addEventListener('pointerdown', greet, { once: true, capture: true });
      if (want) setTimeout(greet, 300);
    }
  }
  if (document.documentElement.classList.contains('dc-ready')) restore();
  else window.addEventListener('load', restore);
})();
