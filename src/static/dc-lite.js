/* dc-lite: a small renderer for the site's pages.
   Renders <template id="dc-tpl"> with values from the page's Component class,
   supports {{ holes }}, <sc-if>, <sc-for>, on* event bindings and setState,
   and patches the live DOM in place so nothing reloads or re-animates. */
(function () {
  'use strict';

  function DCLogic(props) {
    this.props = props || {};
    this.state = {};
  }
  DCLogic.prototype.setState = function (update, cb) {
    var patch = typeof update === 'function' ? update(this.state, this.props) : update;
    if (patch) this.state = Object.assign({}, this.state, patch);
    schedule(cb);
  };
  DCLogic.prototype.forceUpdate = function (cb) { schedule(cb); };
  window.DCLogic = DCLogic;

  var HOLE = /\{\{\s*([^}]*?)\s*\}\}/g;
  var WHOLE = /^\s*\{\{\s*([^}]*?)\s*\}\}\s*$/;

  function lookup(expr, scope) {
    if (expr === 'true') return true;
    if (expr === 'false') return false;
    if (expr === 'null') return null;
    if (expr === 'undefined' || expr === '') return undefined;
    if (/^-?\d+(\.\d+)?$/.test(expr)) return Number(expr);
    var q = expr.match(/^(['"])(.*)\1$/);
    if (q) return q[2];
    var parts = expr.split('.');
    var v = scope;
    for (var i = 0; i < parts.length; i++) {
      if (v == null) return undefined;
      v = v[parts[i]];
    }
    return v;
  }
  function str(v) { return v == null || v === false ? '' : String(v); }
  function interp(text, scope) {
    return text.replace(HOLE, function (_, e) { return str(lookup(e, scope)); });
  }

  /* Build a description tree (plain objects) from the template for the current values. */
  function build(node, scope, out) {
    if (node.nodeType === 3) {
      var t = node.nodeValue;
      out.push({ text: t.indexOf('{{') < 0 ? t : interp(t, scope) });
      return;
    }
    if (node.nodeType !== 1) return;
    var tag = node.localName;
    if (tag === 'sc-if') {
      var cond = lookup((node.getAttribute('value') || '').replace(WHOLE, '$1'), scope);
      if (cond) kids(node, scope, out);
      return;
    }
    if (tag === 'sc-for') {
      var list = lookup((node.getAttribute('list') || '').replace(WHOLE, '$1'), scope) || [];
      var as = node.getAttribute('as') || 'item';
      for (var i = 0; i < list.length; i++) {
        var s = Object.create(scope);
        s[as] = list[i];
        s.$index = i;
        kids(node, s, out);
      }
      return;
    }
    var el = { ns: node.namespaceURI, tag: tag, attrs: [], events: {}, kids: [] };
    for (var a = 0; a < node.attributes.length; a++) {
      var at = node.attributes[a];
      var name = at.name, val = at.value;
      if (name.indexOf('hint-') === 0) continue;
      var whole = val.match(WHOLE);
      if (/^on[a-z]+$/.test(name) && whole) {
        var fn = lookup(whole[1], scope);
        if (typeof fn === 'function') el.events[name] = fn;
        continue;
      }
      if (whole) {
        var v = lookup(whole[1], scope);
        if (v == null) continue;
        if (v === false && !/^(aria|data)-/.test(name)) continue;
        if (v === true && !/^(aria|data)-/.test(name)) v = '';
        el.attrs.push([name, String(v)]);
      } else {
        el.attrs.push([name, val.indexOf('{{') < 0 ? val : interp(val, scope)]);
      }
    }
    var src = tag === 'template' ? node.content : node;
    kids(src, scope, el.kids);
    out.push(el);
  }
  function kids(node, scope, out) {
    for (var c = node.firstChild; c; c = c.nextSibling) build(c, scope, out);
  }

  function create(d) {
    if (d.text != null) return document.createTextNode(d.text);
    var el = d.ns && d.ns !== 'http://www.w3.org/1999/xhtml'
      ? document.createElementNS(d.ns, d.tag) : document.createElement(d.tag);
    patch(el, d);
    return el;
  }
  function same(n, d) {
    if (d.text != null) return n.nodeType === 3;
    return n.nodeType === 1 && n.localName === d.tag && (n.namespaceURI || '') === (d.ns || '');
  }
  function patch(el, d) {
    var want = {};
    for (var i = 0; i < d.attrs.length; i++) {
      var k = d.attrs[i][0], v = d.attrs[i][1];
      want[k] = 1;
      if (el.getAttribute(k) !== v) el.setAttribute(k, v);
    }
    for (var j = el.attributes.length - 1; j >= 0; j--) {
      var n = el.attributes[j].name;
      if (!want[n]) el.removeAttribute(n);
    }
    var had = el.__dcEv || {};
    for (var e in had) if (!d.events[e]) el[e] = null;
    for (var e2 in d.events) el[e2] = wrap(d.events[e2]);
    el.__dcEv = d.events;
    morph(el, d.kids);
  }
  function wrap(fn) { return function (ev) { return fn.call(this, ev); }; }
  function morph(parent, list) {
    var i = 0, node = parent.firstChild;
    for (; i < list.length; i++) {
      var d = list[i];
      if (node && same(node, d)) {
        if (d.text != null) { if (node.nodeValue !== d.text) node.nodeValue = d.text; }
        else patch(node, d);
        node = node.nextSibling;
      } else {
        var fresh = create(d);
        parent.insertBefore(fresh, node || null);
      }
    }
    while (node) { var nx = node.nextSibling; parent.removeChild(node); node = nx; }
  }

  var inst, root, tpl, pending = false, cbs = [];
  function render() {
    pending = false;
    var vals = inst.renderVals ? inst.renderVals() : {};
    var out = [];
    kids(tpl.content, vals || {}, out);
    morph(root, out);
    var list = cbs; cbs = [];
    list.forEach(function (f) { try { f(); } catch (e) { console.error(e); } });
  }
  function schedule(cb) {
    if (cb) cbs.push(cb);
    if (!inst || pending) return;
    pending = true;
    var prevState = inst.__prev;
    Promise.resolve().then(function () {
      render();
      if (inst.componentDidUpdate) inst.componentDidUpdate(inst.props, prevState);
      inst.__prev = inst.state;
    });
  }

  window.DCMount = function (Component) {
    root = document.getElementById('dc-root');
    tpl = document.getElementById('dc-tpl');
    if (!root || !tpl) return;
    inst = new Component({});
    if (!inst.state) inst.state = {};
    inst.__prev = inst.state;
    render();
    if (inst.componentDidMount) inst.componentDidMount();
    document.documentElement.classList.add('dc-ready');
  };
})();
