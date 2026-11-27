/* Multiplication Lab
 * Three modes: column method (A v), row method (x B), recipe book (A B).
 * All results are computed from the current values - nothing is hard-coded.
 */
"use strict";

const ING = ["Rice", "Paneer", "Veg", "Ingredient 4"];
const ING_C = ["var(--rice)", "var(--paneer)", "var(--veg)", "var(--ing4)"];
const PROP = ["Cost (₹)", "Calories", "Protein (g)", "Property 4"];
const PROP_SHORT = ["cost", "calories", "protein", "property 4"];
const PROP_C = ["var(--cost)", "var(--cal)", "var(--prot)", "var(--prop4)"];
const DISH = ["Rice-Veg Bowl", "Mixed Bowl", "Paneer-Veg Bowl", "Dish 4"];
const MAX = 4;

const DEFAULT = () => ({
  A: [[20, 60, 30], [200, 250, 80], [4, 18, 3]],
  v: [1, 0, 1],
  x: [20, 60, 30],
  B: [[1, 1, 0], [0, 1, 2], [1, 1, 1]],
});

const S = Object.assign({ mode: "col", step: 0, sel: null }, DEFAULT());

/* ---------- maths (generic, dimension-checked) ---------- */
const rows = (M) => M.length;
const cols = (M) => (M[0] ? M[0].length : 0);
const column = (M, j) => M.map((r) => r[j]);
const scaleVec = (c, v) => v.map((t) => c * t);
const addVecs = (vs) => vs[0].map((_, i) => vs.reduce((s, v) => s + v[i], 0));
function matVec(A, v) {               // column method: sum_j v_j * (column j of A)
  if (cols(A) !== v.length) throw new Error("dimension mismatch");
  return addVecs(v.map((c, j) => scaleVec(c, column(A, j))));
}
function vecMat(x, B) {               // row method: sum_i x_i * (row i of B)
  if (x.length !== rows(B)) throw new Error("dimension mismatch");
  return addVecs(x.map((c, i) => scaleVec(c, B[i])));
}
function matMat(A, B) {               // AB = [A b1 | A b2 | ...]
  const p = cols(B);
  const out = [];
  for (let j = 0; j < p; j++) out.push(matVec(A, column(B, j)));
  return A.map((_, i) => out.map((c) => c[i]));
}

function fmt(x) {
  if (!isFinite(x)) return "?";
  const r = Math.round(x * 1000) / 1000;
  return Object.is(r, -0) ? "0" : String(r);
}
const vecStr = (v) => "[" + v.map(fmt).join(", ") + "]";
const resizeM = (M, r, c) => Array.from({ length: r }, (_, i) => Array.from({ length: c }, (_, j) => (M[i] && M[i][j] !== undefined ? M[i][j] : 0)));
const resizeV = (v, n) => Array.from({ length: n }, (_, i) => (v[i] !== undefined ? v[i] : 0));

/* ---------- DOM helpers ---------- */
function el(tag, cls, html) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  if (html !== undefined) e.innerHTML = html;
  return e;
}
const span = (txt, color, cls) => `<span class="${cls || ""}" style="color:${color}">${txt}</span>`;

/**
 * Build a matrix element.
 * o = { editable, onEdit(i,j,val), rowLabels, rowColors, colLabels, colColors,
 *       cellColor(i,j), cellClass(i,j), onCellClick, onRowClick, onColClick, name, hide(i,j) }
 */
function mat(data, o = {}) {
  const r = data.length, c = data[0].length;
  const wrap = el("div", "mwrap");
  const grid = el("div");
  grid.style.display = "grid";
  grid.style.gridTemplateColumns = "auto auto";
  grid.style.columnGap = "8px";

  const corner = el("div");
  const cl = el("div", "clabels");
  cl.style.gridTemplateColumns = `repeat(${c}, var(--cw))`;
  cl.style.padding = "0 10px";
  if (o.colLabels) {
    o.colLabels.slice(0, c).forEach((t, j) => {
      const s = el("span", o.onColClick ? "click" : "", t);
      s.style.color = o.colColors ? o.colColors[j] : "var(--muted)";
      if (o.onColClick) s.onclick = () => o.onColClick(j);
      cl.appendChild(s);
    });
  }
  const rl = el("div", "rlabels");
  rl.style.paddingTop = "4px";
  if (o.rowLabels) {
    o.rowLabels.slice(0, r).forEach((t, i) => {
      const s = el("span", o.onRowClick ? "click" : "", t);
      s.style.color = o.rowColors ? o.rowColors[i] : "var(--muted)";
      if (o.onRowClick) s.onclick = () => o.onRowClick(i);
      rl.appendChild(s);
    });
  }
  const m = el("div", "matrix");
  m.style.gridTemplateColumns = `repeat(${c}, var(--cw))`;
  for (let i = 0; i < r; i++) {
    for (let j = 0; j < c; j++) {
      const cell = el("div", "cell " + (o.cellClass ? o.cellClass(i, j) : ""));
      const color = o.cellColor ? o.cellColor(i, j) : "var(--ink)";
      cell.style.color = color;
      if (o.hide && o.hide(i, j)) {
        cell.classList.add("empty");
        cell.style.color = "transparent";
        cell.textContent = "?";
      } else if (o.editable) {
        const inp = document.createElement("input");
        inp.type = "number";
        inp.step = "any";
        inp.value = data[i][j];
        inp.setAttribute("aria-label", `${o.name || "matrix"} row ${i + 1} column ${j + 1}`);
        inp.addEventListener("change", () => {
          const val = parseFloat(inp.value);
          o.onEdit(i, j, isFinite(val) ? val : 0);
        });
        cell.appendChild(inp);
      } else {
        cell.textContent = fmt(data[i][j]);
      }
      if (o.onCellClick) {
        cell.classList.add("click");
        cell.onclick = () => o.onCellClick(i, j);
      }
      m.appendChild(cell);
    }
  }
  grid.append(corner, cl, rl, m);
  wrap.appendChild(grid);
  if (o.name) wrap.appendChild(el("div", "name", o.name));
  return wrap;
}
const opEl = (t) => el("div", "op", t);
const colMat = (v, colors, extra = {}) => mat(v.map((t) => [t]), Object.assign({ cellColor: (i) => (colors ? colors[i] : "var(--ink)") }, extra));
const rowMat = (v, colors, extra = {}) => mat([v], Object.assign({ cellColor: (i, j) => (colors ? colors[j] : "var(--ink)") }, extra));

function select(label, value, onChange) {
  const l = el("label", "", label + " ");
  const s = document.createElement("select");
  for (let k = 1; k <= MAX; k++) {
    const op = document.createElement("option");
    op.value = k;
    op.textContent = k;
    if (k === value) op.selected = true;
    s.appendChild(op);
  }
  s.onchange = () => onChange(parseInt(s.value, 10));
  l.appendChild(s);
  return l;
}

/* ---------- page refs ---------- */
const $ = (id) => document.getElementById(id);
const intro = $("intro"), controls = $("controls"), eqn = $("equation"), work = $("workspace"),
  valid = $("validation"), expl = $("explanation"), stepLabel = $("stepLabel"), details = $("details");

function setStepButtons(maxStep, ok) {
  $("prevBtn").disabled = !ok || S.step <= 0;
  $("nextBtn").disabled = !ok || S.step >= maxStep;
  stepLabel.textContent = ok ? `Step ${S.step} of ${maxStep}` : "Fix the dimensions to continue";
}
function showInvalid(msg) {
  valid.hidden = false;
  valid.innerHTML = msg;
  work.innerHTML = "";
  expl.innerHTML = "The product is not defined for these sizes, so there is nothing to calculate yet. Change a size above.";
}

/* ---------- MODE 1: column method ---------- */
function renderCol() {
  const A = S.A, v = S.v, m = rows(A), n = cols(A);
  intro.innerHTML = `<b>Column Multiplication.</b> A matrix stores complete ingredient <b>columns</b>. ` +
    `A column vector on its right tells us <b>how much of each complete column</b> to use: ` +
    `A v = v<sub>1</sub>·C<sub>1</sub> + v<sub>2</sub>·C<sub>2</sub> + … Edit any number, then step through.`;
  controls.append(
    select("A rows (properties):", m, (k) => { S.A = resizeM(S.A, k, n); render(); }),
    select("A columns (ingredients):", n, (k) => { S.A = resizeM(S.A, m, k); render(); }),
    select("Recipe vector v length:", v.length, (k) => { S.v = resizeV(S.v, k); render(); }),
  );
  const ok = v.length === n;
  const maxStep = n + 1;
  if (S.step > maxStep) S.step = maxStep;
  const k = S.step;
  const active = ok && k >= 1 && k <= n ? k - 1 : -1;
  const done = ok && k === n + 1;
  const res = ok ? matVec(A, v) : null;

  eqn.append(
    mat(A, {
      editable: true, name: `A  (${m} × ${n})`,
      onEdit: (i, j, val) => { S.A[i][j] = val; render(); },
      rowLabels: PROP, rowColors: PROP_C, colLabels: ING, colColors: ING_C,
      cellColor: (i, j) => ING_C[j],
      cellClass: (i, j) => (active === j ? "hl" : active >= 0 ? "dim" : ""),
    }),
    colMat(v, ING_C, {
      editable: true, name: `v  (${v.length} × 1)`,
      onEdit: (i, j, val) => { S.v[i] = val; render(); },
      cellClass: (i) => (active === i ? "hl" : ""),
    }),
    opEl("="),
    colMat(res || Array(m).fill(0), PROP_C, {
      name: "A v", rowLabels: null,
      hide: () => !done,
    }),
  );
  if (!ok) {
    showInvalid(`<b>Not compatible:</b> A has <b>${n}</b> column${n > 1 ? "s" : ""} (ingredients) but v has <b>${v.length}</b> entr${v.length > 1 ? "ies" : "y"}. ` +
      `The recipe must give exactly one amount for every column of A.`);
    setStepButtons(maxStep, false);
    return;
  }
  valid.hidden = true;

  // workspace
  if (k >= 1 && k <= n) {
    for (let j = 0; j < k; j++) {
      if (j) work.appendChild(opEl("+"));
      const t = el("div", "term");
      t.append(el("span", "coef" + (v[j] === 0 ? " zero" : ""), span(fmt(v[j]), ING_C[j])), opEl("·"),
        colMat(column(A, j), Array(m).fill(ING_C[j]), { name: `C${j + 1}` }));
      work.appendChild(t);
    }
    const c = column(A, k - 1), sc = scaleVec(v[k - 1], c);
    expl.innerHTML = `Column ${k} of A is the complete <b>${ING[k - 1]}</b> profile ${vecStr(c)}. ` +
      `The recipe uses <b>${fmt(v[k - 1])}</b> of it: ${fmt(v[k - 1])} × ${vecStr(c)} = <b>${vecStr(sc)}</b>.` +
      (v[k - 1] === 0 ? " A coefficient of 0 means this whole column contributes <b>nothing</b>." : "");
  } else if (done) {
    const scaled = v.map((c, j) => scaleVec(c, column(A, j)));
    scaled.forEach((sv, j) => {
      if (j) work.appendChild(opEl("+"));
      work.appendChild(colMat(sv, Array(m).fill(ING_C[j]), { name: `${fmt(v[j])}·C${j + 1}` }));
    });
    work.append(opEl("="), colMat(res, PROP_C, { name: "A v" }));
    const lines = res.map((r, i) => `${PROP[i]}: ${scaled.map((sv) => fmt(sv[i])).join(" + ")} = <b>${fmt(r)}</b>`);
    expl.innerHTML = `Add the scaled complete columns entry by entry.<br>${lines.join("<br>")}<br>` +
      `So A v = ${vecStr(res)}: the ${res.map((r, i) => `${PROP_SHORT[i]} ${fmt(r)}`).join(", ")} of this recipe.`;
  } else {
    expl.innerHTML = `A is ${m} × ${n}: ${m} properties (rows) and ${n} ingredients (columns). ` +
      `Each <b>column</b> of A is one ingredient's complete profile. v has ${n} entries: one amount per ingredient. ` +
      `Press <b>Next step</b> to take each complete column in turn.`;
  }
  setStepButtons(maxStep, true);
}

/* ---------- MODE 2: row method ---------- */
function renderRow() {
  const B = S.B, x = S.x, r = rows(B), p = cols(B);
  intro.innerHTML = `<b>Row Multiplication.</b> Place a compatible <b>row vector on the left</b>. ` +
    `Its entries tell us <b>how much of each complete row</b> of B to use: x B = x<sub>1</sub>·(row 1) + x<sub>2</sub>·(row 2) + … ` +
    `Default: x = the <b>cost row</b> of the ingredient matrix (₹ per unit of rice, paneer, veg) and B = the recipe book.`;
  controls.append(
    select("Row vector x length:", x.length, (k) => { S.x = resizeV(S.x, k); render(); }),
    select("B rows (ingredients):", r, (k) => { S.B = resizeM(S.B, k, p); render(); }),
    select("B columns (dishes):", p, (k) => { S.B = resizeM(S.B, r, k); render(); }),
  );
  const ok = x.length === r;
  const maxStep = r + 1;
  if (S.step > maxStep) S.step = maxStep;
  const k = S.step;
  const active = ok && k >= 1 && k <= r ? k - 1 : -1;
  const done = ok && k === r + 1;
  const res = ok ? vecMat(x, B) : null;
  const dishLabels = DISH.map((_, j) => `D${j + 1}`);

  eqn.append(
    rowMat(x, ING_C, {
      editable: true, name: `x  (1 × ${x.length})`, colLabels: ING, colColors: ING_C,
      onEdit: (i, j, val) => { S.x[j] = val; render(); },
      cellClass: (i, j) => (active === j ? "hl" : ""),
    }),
    mat(B, {
      editable: true, name: `B  (${r} × ${p})`,
      onEdit: (i, j, val) => { S.B[i][j] = val; render(); },
      rowLabels: ING, rowColors: ING_C, colLabels: dishLabels, colColors: Array(MAX).fill("var(--accent)"),
      cellColor: (i) => ING_C[i],
      cellClass: (i) => (active === i ? "hl" : active >= 0 ? "dim" : ""),
    }),
    opEl("="),
    rowMat(res || Array(p).fill(0), Array(p).fill("var(--cost)"), { name: "x B", colLabels: dishLabels,
      colColors: Array(MAX).fill("var(--accent)"), hide: () => !done }),
  );
  if (!ok) {
    showInvalid(`<b>Not compatible:</b> x has <b>${x.length}</b> entr${x.length > 1 ? "ies" : "y"} but B has <b>${r}</b> row${r > 1 ? "s" : ""}. ` +
      `A row vector on the left needs exactly one weight for every row of B.`);
    setStepButtons(maxStep, false);
    return;
  }
  valid.hidden = true;

  if (k >= 1 && k <= r) {
    for (let i = 0; i < k; i++) {
      if (i) work.appendChild(opEl("+"));
      const t = el("div", "term");
      t.append(el("span", "coef" + (x[i] === 0 ? " zero" : ""), span(fmt(x[i]), ING_C[i])), opEl("·"),
        rowMat(B[i], Array(p).fill(ING_C[i]), { name: `row ${i + 1} (${ING[i]})` }));
      work.appendChild(t);
    }
    const row = B[k - 1], sc = scaleVec(x[k - 1], row);
    expl.innerHTML = `Row ${k} of B says how many units of <b>${ING[k - 1]}</b> each dish uses: ${vecStr(row)}. ` +
      `Multiply this whole row by x<sub>${k}</sub> = <b>${fmt(x[k - 1])}</b>: ${fmt(x[k - 1])} × ${vecStr(row)} = <b>${vecStr(sc)}</b>.` +
      (x[k - 1] === 0 ? " A weight of 0 means this row contributes <b>nothing</b>." : "");
  } else if (done) {
    const scaled = x.map((c, i) => scaleVec(c, B[i]));
    scaled.forEach((sv, i) => {
      if (i) work.appendChild(opEl("+"));
      work.appendChild(rowMat(sv, Array(p).fill(ING_C[i]), { name: `${fmt(x[i])}·row ${i + 1}` }));
    });
    work.append(opEl("="), rowMat(res, Array(p).fill("var(--cost)"), { name: "x B" }));
    const lines = res.map((t, j) => `${DISH[j]}: ${scaled.map((sv) => fmt(sv[j])).join(" + ")} = <b>${fmt(t)}</b>`);
    expl.innerHTML = `Add the scaled complete rows entry by entry.<br>${lines.join("<br>")}<br>` +
      `So x B = ${vecStr(res)}: <b>one number for every dish</b>. If x holds the cost of one unit of each ingredient, ` +
      `x B is the cost of every dish at once (one property across the whole menu).`;
  } else {
    expl.innerHTML = `B is the recipe book: ${r} ingredient rows, ${p} dish columns. x has ${r} entries, one weight per row of B. ` +
      `Press <b>Next step</b> to scale each complete row of B.`;
  }
  setStepButtons(maxStep, true);
}

/* ---------- MODE 3: recipe book ---------- */
function renderBook() {
  const A = S.A, B = S.B, m = rows(A), n = cols(A), r = rows(B), p = cols(B);
  intro.innerHTML = `<b>A matrix on the right is a recipe book.</b> Each column of B is one recipe, so ` +
    `AB = [ A·recipe 1 | A·recipe 2 | … ]. After the last step, <b>click a cell, a column label, or a row label of AB</b> to see what it means.`;
  controls.append(
    select("A rows (properties):", m, (k) => { S.A = resizeM(S.A, k, n); S.sel = null; render(); }),
    select("A columns (ingredients):", n, (k) => { S.A = resizeM(S.A, m, k); S.sel = null; render(); }),
    select("B rows (ingredients):", r, (k) => { S.B = resizeM(S.B, k, p); S.sel = null; render(); }),
    select("B columns (dishes):", p, (k) => { S.B = resizeM(S.B, r, k); S.sel = null; render(); }),
  );
  const ok = n === r;
  const maxStep = p + 1;
  if (S.step > maxStep) S.step = maxStep;
  const k = S.step;
  const AB = ok ? matMat(A, B) : null;
  const done = ok && k === p + 1;
  const activeCol = ok && k >= 1 && k <= p ? k - 1 : -1;
  const dishLabels = DISH.map((_, j) => `D${j + 1}`);
  const sel = done ? S.sel : null;
  const selRow = sel && sel.type === "row" ? sel.i : sel && sel.type === "cell" ? sel.i : -1;
  const selCol = sel && sel.type === "col" ? sel.j : sel && sel.type === "cell" ? sel.j : -1;

  eqn.append(
    mat(A, {
      editable: true, name: `A  (${m} × ${n})`,
      onEdit: (i, j, val) => { S.A[i][j] = val; render(); },
      rowLabels: PROP, rowColors: PROP_C, colLabels: ING, colColors: ING_C,
      cellColor: (i, j) => ING_C[j],
      cellClass: (i) => (selRow === i ? "hl" : ""),
    }),
    mat(B, {
      editable: true, name: `B  (${r} × ${p})`,
      onEdit: (i, j, val) => { S.B[i][j] = val; render(); },
      colLabels: dishLabels, colColors: Array(MAX).fill("var(--accent)"),
      cellColor: (i) => ING_C[i],
      cellClass: (i, j) => (activeCol === j || selCol === j ? "hl" : ""),
    }),
    opEl("="),
    mat(AB || resizeM([], m, p), {
      name: ok ? `AB  (${m} × ${p})` : "AB",
      rowLabels: PROP, rowColors: PROP_C, colLabels: dishLabels, colColors: Array(MAX).fill("var(--accent)"),
      cellColor: (i) => PROP_C[i],
      hide: (i, j) => !ok || !(j < k),
      cellClass: (i, j) => {
        if (activeCol === j) return "hl";
        if (!sel) return "";
        if (sel.type === "cell") return sel.i === i && sel.j === j ? "hl" : "";
        if (sel.type === "row") return sel.i === i ? "hl" : "";
        return sel.j === j ? "hl" : "";
      },
      onCellClick: done ? (i, j) => { S.sel = { type: "cell", i, j }; render(); } : null,
      onRowClick: done ? (i) => { S.sel = { type: "row", i }; render(); } : null,
      onColClick: done ? (j) => { S.sel = { type: "col", j }; render(); } : null,
    }),
  );
  if (!ok) {
    showInvalid(`<b>Not compatible:</b> A is ${m} × <b>${n}</b> but B is <b>${r}</b> × ${p}. ` +
      `The inner sizes must match: A has ${n} ingredient column${n > 1 ? "s" : ""}, so every recipe must list ${n} ingredient amount${n > 1 ? "s" : ""}. ` +
      `(m × n)(n × p) = (m × p).`);
    setStepButtons(maxStep, false);
    details.hidden = true;
    return;
  }
  valid.hidden = true;

  if (activeCol >= 0) {
    const j = activeCol, b = column(B, j), out = column(AB, j);
    work.appendChild(el("div", "coef", span(`A × recipe ${j + 1} =`, "var(--accent)")));
    b.forEach((c, t) => {
      if (t) work.appendChild(opEl("+"));
      const term = el("div", "term");
      term.append(el("span", "coef" + (c === 0 ? " zero" : ""), span(fmt(c), ING_C[t])), opEl("·"),
        colMat(column(A, t), Array(m).fill(ING_C[t]), { name: `C${t + 1}` }));
      work.appendChild(term);
    });
    work.append(opEl("="), colMat(out, PROP_C, { name: `column ${j + 1}` }));
    expl.innerHTML = `Column ${j + 1} of B is the recipe for <b>${DISH[j]}</b>: ${vecStr(b)}. ` +
      `Using the column method, A × recipe = ${b.map((c, t) => `${fmt(c)}·C${t + 1}`).join(" + ")} = <b>${vecStr(out)}</b>. ` +
      `That is column ${j + 1} of AB: one complete finished dish.`;
  } else if (done) {
    expl.innerHTML = `AB is complete: ${m} × ${p} = (properties × dishes). <b>Columns</b> of AB are finished dishes; ` +
      `<b>rows</b> of AB are one property across every dish. Click AB to explore.`;
  } else {
    expl.innerHTML = `A is ${m} × ${n} and B is ${r} × ${p}. The inner sizes match (${n} = ${r}): every recipe lists ` +
      `an amount for every ingredient. The answer will be ${m} × ${p}. Press <b>Next step</b> to make one dish (one column of AB) at a time.`;
  }
  setStepButtons(maxStep, true);

  // details panel for the selection
  if (sel) {
    details.hidden = false;
    if (sel.type === "cell") {
      const { i, j } = sel;
      const prods = A[i].map((a, t) => `${fmt(a)}×${fmt(B[t][j])}`);
      details.innerHTML = `<h3>One entry: row ${i + 1}, column ${j + 1}  (entry-by-entry view)</h3>` +
        `(AB)<sub>${i + 1}${j + 1}</sub> = (row ${i + 1} of A) · (column ${j + 1} of B) = <code>${prods.join(" + ")}</code> = <b>${fmt(AB[i][j])}</b>.<br>` +
        `Meaning: the <b>${PROP_SHORT[i]}</b> of <b>${DISH[j]}</b>. Use this view when you need just one number.`;
    } else if (sel.type === "col") {
      const j = sel.j, b = column(B, j), out = column(AB, j);
      details.innerHTML = `<h3>Column ${j + 1}: ${DISH[j]}  (column view)</h3>` +
        `Column ${j + 1} of AB = A × (column ${j + 1} of B) = <code>${b.map((c, t) => `${fmt(c)}·${vecStr(column(A, t))}`).join(" + ")}</code> = <b>${vecStr(out)}</b>.<br>` +
        `Meaning: one complete finished dish: ${out.map((t, i) => `${PROP_SHORT[i]} ${fmt(t)}`).join(", ")}. ` +
        `Use this view when you need one dish but not the others.`;
    } else {
      const i = sel.i, rowA = A[i], out = AB[i];
      details.innerHTML = `<h3>Row ${i + 1}: ${PROP[i]} of every dish  (row view)</h3>` +
        `Row ${i + 1} of AB = (row ${i + 1} of A) × B = <code>${rowA.map((c, t) => `${fmt(c)}·${vecStr(B[t])}`).join(" + ")}</code> = <b>${vecStr(out)}</b>.<br>` +
        `Meaning: the <b>${PROP_SHORT[i]}</b> of each dish: ${out.map((t, j) => `${DISH[j]} ${fmt(t)}`).join(", ")}. ` +
        `Use this view when you need one property across the whole menu.`;
    }
  } else {
    details.hidden = true;
  }
}

/* ---------- main render ---------- */
function render() {
  controls.innerHTML = "";
  eqn.innerHTML = "";
  work.innerHTML = "";
  if (S.mode !== "book") details.hidden = true;
  document.querySelectorAll(".tab").forEach((t) => t.classList.toggle("active", t.dataset.mode === S.mode));
  if (S.mode === "col") renderCol();
  else if (S.mode === "row") renderRow();
  else renderBook();
}

document.querySelectorAll(".tab").forEach((t) => {
  t.onclick = () => { S.mode = t.dataset.mode; S.step = 0; S.sel = null; render(); };
});
$("nextBtn").onclick = () => { S.step += 1; render(); };
$("prevBtn").onclick = () => { S.step = Math.max(0, S.step - 1); S.sel = null; render(); };
$("resetBtn").onclick = () => { S.step = 0; S.sel = null; render(); };
$("exampleBtn").onclick = () => { Object.assign(S, DEFAULT(), { step: 0, sel: null }); render(); };

// self-check of the canteen example (logged to the console)
(function selfTest() {
  const d = DEFAULT();
  const AB = matMat(d.A, d.B);
  const expect = [[50, 110, 150], [280, 530, 580], [7, 25, 39]];
  const okAB = JSON.stringify(AB) === JSON.stringify(expect);
  const okCol = JSON.stringify(matVec(d.A, [1, 0, 1])) === JSON.stringify([50, 280, 7]);
  const okRow = JSON.stringify(vecMat(d.x, d.B)) === JSON.stringify([50, 110, 150]);
  console.log("self-test", { okAB, okCol, okRow });
})();

render();
