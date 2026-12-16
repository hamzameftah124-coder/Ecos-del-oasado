// Trabajo final UD7 · "Los samuráis" · 2 integrantes · 15 diapositivas (5 comunes + 5 + 5)
const pptxgen = require("pptxgenjs");
const path = require("path");
const { execSync } = require("child_process");
const { applyTheme } = (() => { try { return require("/root/.claude/skills/synced/18938ee1-5c30-4bdb-a417-235cb79b49ab_ba4cd6e3-880a-4514-9600-e8f2838921c7/pptx/scripts/apply_theme.js"); } catch { return { applyTheme: async () => {} }; } })();

// ======= DATOS DEL GRUPO (cambiar aquí) =======
const P1 = { name: "Nombre Apellido Apellido (Integrante 1)", ini: "I1" };
const P2 = { name: "Nombre Apellido Apellido (Integrante 2)", ini: "I2" };
const CURSO = "1.º SMR · Aplicaciones informáticas";
const OUT = process.argv[2] || path.join(__dirname, "Samurais_Presentaciones.pptx");
const TEMPLATE_MODE = process.argv[3] === "template";
// ==============================================

const IMG = path.join(__dirname, "real");  // imágenes de Wikimedia Commons
const THEME = {
  name: "Samurai", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1: "16161D", lt1: "FFFFFF", dk2: "2B2E35", lt2: "EEF1F0", accent1: "C1272D", accent2: "C9A227", accent3: "3E5C4A", accent4: "5B6168", accent5: "8A1C22", accent6: "D9DED9", hlink: "C1272D", folHlink: "8A1C22" },
};
const INK = "16161D", RED = "C1272D", GOLD = "C9A227", MIST = "EEF1F0", MUTED = "5B6168", WHITE = "FFFFFF", PINK = "F6E3E4";
const W = 13.333, H = 7.5;

// Metadatos de las imágenes (Wikimedia Commons)
const SRC = {
  sam_sword: ["Samurái con armadura y espada", "Felice Beato, c. 1860", "Dominio público"],
  himeji: ["Castillo de Himeji (Japón)", "Nikos Kitsakis, 2015", "CC BY-SA 4.0"],
  himeji_keep: ["Torres del castillo de Himeji", "Reggaeman, 2002", "Dominio público"],
  satsuma: ["Samuráis del clan Satsuma", "Felice Beato, años 1860", "Dominio público"],
  yoritomo: ["Retrato de Minamoto no Yoritomo", "Fujiwara no Takanobu, s. XII", "Dominio público"],
  samurai: ["Samurái con armadura completa", "Felice Beato, años 1860", "Dominio público"],
  musashi: ["Autorretrato de Miyamoto Musashi", "Miyamoto Musashi, s. XVII", "Dominio público"],
  tomoe: ["Tomoe Gozen a caballo", "Autor desconocido", "Dominio público"],
  takeko: ["Nakano Takeko", "Autor desconocido, antes de 1868", "Dominio público"],
  katana: ["Katana en su vaina", "GxAce, 2010", "CC BY-SA 3.0"],
  armour: ["Armaduras de samurái expuestas", "Minxymoggy, 2009", "CC BY-SA 4.0"],
  nagashino: ["Biombo de la batalla de Nagashino", "Autor desconocido, s. XVIII", "Dominio público"],
  nobunaga: ["Retrato de Oda Nobunaga", "Kanō Sōshū, 1583", "Dominio público"],
  ieyasu: ["Retrato de Tokugawa Ieyasu", "Kanō Tan'yū, s. XVII", "Dominio público"],
  saigo: ["Saigō Takamori", "C. Nakagawa", "Dominio público"],
  wave: ["La gran ola de Kanagawa", "Katsushika Hokusai, c. 1831", "Dominio público"],
};
const SIZES = JSON.parse(execSync(`python3 -c "from PIL import Image;import glob,json,os;print(json.dumps({os.path.basename(f)[:-4]:Image.open(f).size for f in glob.glob('${IMG}/*.jpg')}))"`).toString());

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
pres.title = "Los samuráis";
pres.subject = "Trabajo final UD7 · Presentaciones";
pres.author = `${P1.name}; ${P2.name}`;

// ---------- PATRÓN DE DIAPOSITIVAS ----------
const FOOT = { x: 3.6, y: 6.98, w: 6.1, h: 0.35, fontSize: 12, color: MUTED, align: "center", fontFace: "Calibri" };
pres.defineSlideMaster({
  title: "Samurai - Contenido",
  background: { color: WHITE },
  objects: [
    { rect: { x: 12.25, y: 0.38, w: 0.7, h: 0.7, fill: { color: RED }, rectRadius: 0 } },
    { text: { text: "侍", options: { x: 12.25, y: 0.38, w: 0.7, h: 0.7, fontSize: 26, bold: true, color: WHITE, align: "center", valign: "middle", margin: 0, fontFace: "Cambria" } } },
    { text: { text: "Los samuráis · " + CURSO, options: FOOT } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 11.4, h: 0.9, fontFace: "Cambria", fontSize: 36, bold: true, color: INK, valign: "middle", align: "left", margin: 0 }, text: "Título" } },
  ],
  slideNumber: { x: 12.35, y: 6.98, w: 0.6, h: 0.35, fontSize: 12, color: MUTED, align: "right" },
});
pres.defineSlideMaster({
  title: "Samurai - Portada",
  background: { color: INK },
  objects: [
    { rect: { x: 0.6, y: 0.6, w: 0.9, h: 0.9, fill: { color: RED } } },
    { text: { text: "侍", options: { x: 0.6, y: 0.6, w: 0.9, h: 0.9, fontSize: 34, bold: true, color: WHITE, align: "center", valign: "middle", margin: 0, fontFace: "Cambria" } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 1.8, w: 6.8, h: 1.3, fontFace: "Cambria", fontSize: 60, bold: true, color: WHITE, valign: "middle", align: "left", margin: 0 }, text: "Título" } },
  ],
});

// ---------- helpers ----------
function photo(s, name, x, y, w, h, opts = {}) {
  const [iw, ih] = SIZES[name];
  const k = Math.min(w / iw, h / ih); const ww = iw * k, hh = ih * k;
  const xx = x + (w - ww) * (opts.alignX ?? 0.5), yy = y;
  const [alt, author, lic] = SRC[name];
  s.addImage({ path: path.join(IMG, name + ".jpg"), x: xx, y: yy, w: ww, h: hh, altText: `${alt}. Autor: ${author}. Fuente: Wikimedia Commons. Licencia: ${lic}.`, objectName: "img_" + name });
  if (!opts.noCaption) {
    const cw = Math.max(ww, 2.6);
    s.addText(`${author} · ${lic} · Wikimedia Commons`, { x: xx + ww / 2 - cw / 2, y: yy + hh + 0.04, w: cw, h: 0.3, fontSize: 10, italic: true, color: opts.capColor || MUTED, align: "center", margin: 0, isTextBox: true, objectName: "fuente_" + name });
  }
  return { x: xx, y: yy, w: ww, h: hh };
}
function cover(s, name, x, y, w, h) {
  const [alt, author, lic] = SRC[name];
  s.addImage({ path: path.join(IMG, name + ".jpg"), x, y, w, h, sizing: { type: "cover", w, h }, altText: `${alt}. Autor: ${author}. Fuente: Wikimedia Commons. Licencia: ${lic}.`, objectName: "img_" + name });
}
function card(s, x, y, w, h, fill = MIST, name) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.12, fill: { color: fill }, line: { color: fill }, objectName: name });
}
function seal(s, x, y, label, d = 0.7, size = 24) {
  s.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: RED }, line: { color: RED } });
  s.addText(label, { x, y, w: d, h: d, align: "center", valign: "middle", fontFace: "Cambria", bold: true, fontSize: size, color: WHITE, margin: 0, isTextBox: true });
}
function bullets(s, items, x, y, w, h, size = 24) {
  const runs = [];
  items.forEach((it, i) => {
    const [b, rest] = Array.isArray(it) ? it : [it, ""];
    runs.push({ text: b, options: { bold: true, bullet: { indent: 22 }, color: INK, paraSpaceAfter: 14 } });
    runs.push({ text: rest, options: { color: INK, breakLine: i < items.length - 1 } });
  });
  s.addText(runs, { x, y, w, h, fontSize: size, valign: "top", margin: 0, isTextBox: true, objectName: "texto" });
}
function remember(s, txt, x = 0.6, y = 5.95, w = 7.0) {
  card(s, x, y, w, 0.8, PINK, "recordar");
  s.addText([{ text: "Recuerda: ", options: { bold: true, color: RED } }, { text: txt, options: { italic: true, color: INK } }],
    { x: x + 0.2, y, w: w - 0.4, h: 0.8, fontSize: 24, valign: "middle", margin: 0, isTextBox: true });
}
function navIndex(s, dark = false) {
  s.addText([{ text: "⌂ Índice", options: { hyperlink: { slide: 2, tooltip: "Volver al índice" }, color: dark ? WHITE : RED, bold: true } }],
    { x: 10.2, y: 6.95, w: 1.6, h: 0.4, fontSize: 14, align: "center", valign: "middle", margin: 0, isTextBox: true, objectName: "boton_indice" });
}
function author(s, p) {
  s.addText(`Autor: ${p.ini}`, { x: 0.6, y: 6.98, w: 2.5, h: 0.35, fontSize: 12, bold: true, color: RED, margin: 0, isTextBox: true, objectName: "iniciales" });
}
function content(title, section, who) {
  const s = pres.addSlide({ masterName: "Samurai - Contenido", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  if (who) author(s, who);
  navIndex(s);
  return s;
}

if (TEMPLATE_MODE) {
  const a = pres.addSlide({ masterName: "Samurai - Portada" }); a.addText("Título de la presentación", { placeholder: "title" });
  const b = pres.addSlide({ masterName: "Samurai - Contenido" }); b.addText("Título de la diapositiva", { placeholder: "title" });
  b.addText("Texto (mínimo 24 pt)", { x: 0.6, y: 1.6, w: 11, h: 1, fontSize: 24, color: INK, isTextBox: true, margin: 0 });
} else {

// ========== 1. PORTADA (común) ==========
pres.addSection({ title: "Parte común" });
{
  const s = pres.addSlide({ masterName: "Samurai - Portada", sectionTitle: "Parte común" });
  s.addText("Los samuráis", { placeholder: "title" });
  s.addText("Guerreros, mitos y verdades del Japón feudal", { x: 0.6, y: 3.1, w: 6.8, h: 0.9, fontSize: 26, italic: true, color: GOLD, margin: 0, isTextBox: true });
  s.addText([{ text: P1.name, options: { breakLine: true } }, { text: P2.name }], { x: 0.6, y: 4.5, w: 7.0, h: 1.0, fontSize: 24, bold: true, color: WHITE, margin: 0, isTextBox: true, paraSpaceAfter: 4 });
  s.addText(CURSO, { x: 0.6, y: 5.65, w: 7.0, h: 0.5, fontSize: 24, color: "D9DED9", margin: 0, isTextBox: true });
  photo(s, "sam_sword", 8.2, 0.55, 4.5, 5.9, { capColor: "B8BEC4" });
  s.addNotes("Presentamos a los samuráis: los guerreros que dominaron Japón casi 700 años. El símbolo 侍 se lee «samurái» y significa «el que sirve». La foto es real: la hizo Felice Beato hacia 1860.");
}

// ========== 2. ÍNDICE (común) ==========
{
  const s = content("Índice", "Parte común");
  const items = [["Reparto del trabajo", 3, ""], ["Historia y sociedad", 4, P1.ini], ["Guerra y legado", 9, P2.ini], ["Conclusión", 14, ""], ["Fuentes", 15, ""]];
  items.forEach((it, i) => {
    const y = 1.55 + i * 0.95;
    seal(s, 0.6, y, String(i + 1), 0.7, 24);
    s.addText([{ text: it[0], options: { hyperlink: { slide: it[1], tooltip: "Ir a " + it[0] }, color: INK, bold: true } }],
      { x: 1.55, y, w: 5.2, h: 0.7, fontSize: 28, valign: "middle", margin: 0, isTextBox: true });
    s.addText(`diap. ${it[1]}${it[2] ? " · " + it[2] : ""}`, { x: 6.6, y, w: 1.8, h: 0.7, fontSize: 16, color: MUTED, valign: "middle", margin: 0, isTextBox: true });
  });
  photo(s, "himeji", 8.6, 1.55, 4.2, 4.6);
  s.addNotes("Pulsa cada apartado para saltar a él. En todas las diapositivas hay un botón «⌂ Índice» abajo a la derecha para volver aquí.");
}

// ========== 3. REPARTO (común) ==========
{
  const s = content("Reparto del trabajo", "Parte común");
  const hdr = (t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: INK }, fontSize: 24 } });
  const c = (t, o = {}) => ({ text: t, options: Object.assign({ fontSize: 22, color: INK }, o) });
  s.addTable([
    [hdr("Integrante"), hdr("Apartado"), hdr("Diapositivas")],
    [c(`${P1.ini}`, { bold: true, color: RED, fontSize: 24 }), c("Historia y sociedad", { fontSize: 24 }), c("4 – 8", { fontSize: 24 })],
    [c(`${P2.ini}`, { bold: true, color: RED, fontSize: 24 }), c("Guerra y legado", { fontSize: 24 }), c("9 – 13", { fontSize: 24 })],
    [c("Todos", { bold: true, fontSize: 24 }), c("Portada, índice, reparto, conclusión y fuentes", { fontSize: 24 }), c("1 – 3, 14 – 15", { fontSize: 24 })],
  ], { x: 0.6, y: 1.55, w: 8.4, colW: [1.9, 4.3, 2.2], border: { type: "solid", pt: 1, color: "C9CDD2" }, fill: { color: WHITE }, valign: "middle", margin: 0.1, rowH: [0.65, 0.75, 0.75, 1.3], objectName: "tabla_reparto" });
  s.addText([{ text: `${P1.ini} = `, options: { bold: true, color: RED } }, { text: P1.name, options: { breakLine: true } }, { text: `${P2.ini} = `, options: { bold: true, color: RED } }, { text: P2.name }],
    { x: 0.6, y: 5.35, w: 8.4, h: 1.2, fontSize: 20, color: INK, margin: 0, isTextBox: true });
  photo(s, "himeji_keep", 9.4, 1.55, 3.4, 4.5);
  s.addNotes("Cada integrante ha hecho 5 diapositivas. Sus iniciales aparecen abajo a la izquierda en cada una de ellas.");
}

// ========== PARTE 1 · HISTORIA Y SOCIEDAD (P1) ==========
pres.addSection({ title: "Historia y sociedad" });
{ // 4 · Introducción
  const s = content("¿Quién era un samurái?", "Historia y sociedad", P1);
  s.addText([{ text: "Samurái", options: { bold: true, color: RED } }, { text: " = «el que sirve»", options: { bold: true, color: INK } }], { x: 0.6, y: 1.5, w: 6.4, h: 0.7, fontSize: 30, margin: 0, isTextBox: true });
  bullets(s, [["Guerrero ", "al servicio de un señor (daimyō)"], ["Clase noble: ", "se nacía samurái"], ["Dominaron Japón ", "casi 700 años"]], 0.6, 2.5, 6.4, 3.2);
  remember(s, "samurái = «el que sirve»", 0.6, 5.95, 6.4);
  photo(s, "satsuma", 7.3, 1.5, 5.5, 4.8);
  s.addNotes("Introducción. Un samurái no era un soldado cualquiera: era una clase social hereditaria, como la nobleza europea. Servían a un señor llamado daimyō. En la época Edo eran aproximadamente el 6 % de la población. La foto es real: samuráis del clan Satsuma en los años 1860.");
}
{ // 5 · Historia (TABLA)
  const s = content("Su historia en 4 etapas", "Historia y sociedad", P1);
  const hdr = (t) => ({ text: t, options: { bold: true, color: WHITE, fill: { color: RED }, fontSize: 24 } });
  const r = (a, b) => [{ text: a, options: { bold: true, color: RED, fontSize: 24 } }, { text: b, options: { color: INK, fontSize: 24 } }];
  s.addTable([[hdr("Época"), hdr("¿Qué pasó?")], r("Siglo X", "Nacen como guardias"), r("1192", "Primer shōgun"), r("1467 – 1603", "Guerra civil (Sengoku)"), r("1603 – 1868", "250 años de paz (Edo)")],
    { x: 0.6, y: 1.5, w: 8.2, colW: [2.7, 5.5], rowH: 0.78, border: { type: "solid", pt: 1, color: "C9CDD2" }, fill: { color: WHITE }, valign: "middle", margin: 0.12, objectName: "tabla_historia" });
  remember(s, "nacen → mandan → luchan → descansan", 0.6, 5.95, 8.2);
  photo(s, "yoritomo", 9.2, 1.5, 3.6, 4.85);
  s.addNotes("Minamoto no Yoritomo (el del retrato) fue el primer shōgun en 1192: el jefe militar que gobernaba de verdad mientras el emperador quedaba como símbolo. El Sengoku («país en guerra») fue la época de las grandes batallas. Con los Tokugawa llegó una paz tan larga que muchos samuráis acabaron trabajando como funcionarios.");
}
{ // 6 · Bushidō
  const s = content("El bushidō: 7 virtudes", "Historia y sociedad", P1);
  const v = [["義", "Justicia"], ["勇", "Valor"], ["仁", "Compasión"], ["礼", "Respeto"], ["誠", "Sinceridad"], ["名誉", "Honor"], ["忠義", "Lealtad"]];
  v.forEach((it, i) => {
    const col = i % 4, row = Math.floor(i / 4), x = 0.6 + col * 2.2, y = 1.5 + row * 2.05;
    card(s, x, y, 2.0, 1.85, MIST, "virtud");
    s.addText(it[0], { x, y: y + 0.15, w: 2.0, h: 0.9, fontSize: it[0].length > 1 ? 32 : 40, bold: true, color: RED, align: "center", valign: "middle", margin: 0, isTextBox: true });
    s.addText(it[1], { x, y: y + 1.1, w: 2.0, h: 0.6, fontSize: 24, bold: true, color: INK, align: "center", valign: "middle", margin: 0, isTextBox: true });
  });
  remember(s, "«Juan Va Contento Riendo Sin Hacer Líos»", 0.6, 5.95, 8.6);
  photo(s, "samurai", 9.55, 1.5, 3.25, 4.85);
  s.addNotes("Truco de memoria: las iniciales de las 7 virtudes forman «Juan Va Contento Riendo Sin Hacer Líos» (Justicia, Valor, Compasión, Respeto, Sinceridad, Honor, Lealtad). Dato curioso: el bushidō se hizo famoso como código escrito en 1900, con el libro de Inazō Nitobe; en las guerras reales las traiciones eran frecuentes.");
}
{ // 7 · Vida diaria
  const s = content("Pluma y espada", "Historia y sociedad", P1);
  s.addText([{ text: "文武両道", options: { bold: true, color: RED, breakLine: true } }, { text: "«las letras y las armas, en armonía»", options: { italic: true, color: INK, fontSize: 24 } }], { x: 0.6, y: 1.45, w: 7.6, h: 1.3, fontSize: 36, margin: 0, isTextBox: true });
  bullets(s, [["Entrenaban ", "con espada de madera"], ["Escribían ", "poesía y caligrafía"], ["Musashi ", "pintó este autorretrato"]], 0.6, 2.95, 7.4, 2.8);
  remember(s, "un buen samurái también era artista", 0.6, 5.95, 7.4);
  photo(s, "musashi", 8.6, 1.45, 4.2, 4.9);
  s.addNotes("El ideal «bunbu ryōdō» pedía dominar las armas y también las letras. Muchos samuráis escribían poemas antes de una batalla. Miyamoto Musashi, el espadachín más famoso, también fue pintor y calígrafo: este retrato se le atribuye a él mismo.");
}
{ // 8 · Mujeres
  const s = content("Mujeres guerreras", "Historia y sociedad", P1);
  s.addText([{ text: "Onna-bugeisha", options: { bold: true, color: RED } }, { text: ": mujeres samurái", options: { color: INK } }], { x: 0.6, y: 1.5, w: 5.8, h: 0.6, fontSize: 28, margin: 0, isTextBox: true });
  bullets(s, [["Tomoe Gozen: ", "arquera a caballo (s. XII)"], ["Nakano Takeko: ", "luchó con naginata en 1868"]], 0.6, 2.4, 5.6, 3.2);
  remember(s, "ellas también luchaban", 0.6, 5.95, 5.6);
  photo(s, "tomoe", 6.5, 1.5, 3.4, 4.85);
  photo(s, "takeko", 10.05, 1.5, 2.75, 4.85);
  s.addNotes("Las mujeres de familias samuráis aprendían a manejar la naginata (una lanza con hoja curva) para defender la casa y los castillos. Tomoe Gozen aparece en el «Cantar de Heike» como una guerrera «que valía por mil». Nakano Takeko murió en 1868 en la batalla de Aizu, con 21 años.");
}

// ========== PARTE 2 · GUERRA Y LEGADO (P2) ==========
pres.addSection({ title: "Guerra y legado" });
{ // 9 · Katana
  const s = content("La katana: el alma del samurái", "Guerra y legado", P2);
  s.addText([{ text: "Daishō", options: { bold: true, color: RED } }, { text: " = katana + wakizashi", options: { color: INK } }], { x: 0.6, y: 1.5, w: 7.4, h: 0.7, fontSize: 30, margin: 0, isTextBox: true });
  bullets(s, [["Solo los samuráis ", "llevaban dos espadas"], ["Acero plegado: ", "miles de capas"], ["1588: ", "se quitaron las armas a los campesinos"]], 0.6, 2.5, 7.4, 3.2);
  remember(s, "dos espadas = samurái", 0.6, 5.95, 7.4);
  photo(s, "katana", 8.6, 1.5, 4.2, 4.85);
  s.addNotes("La katana (larga) y la wakizashi (corta) formaban el daishō, la marca de la clase samurái. El herrero plegaba el acero muchas veces para quitarle impurezas, creando miles de capas. En 1588 Toyotomi Hideyoshi ordenó la «caza de espadas» para desarmar a los campesinos.");
}
{ // 10 · Armadura (TRES FORMAS ALINEADAS)
  const s = content("La armadura: unos 20 kg", "Guerra y legado", P2);
  const parts = [["兜", "Kabuto", "casco"], ["面頬", "Mempō", "máscara"], ["胴", "Dō", "coraza"]];
  parts.forEach((p, i) => {
    const x = 0.6 + i * 2.75, y = 1.6;
    s.addShape(pres.shapes.OVAL, { x: x + 0.2, y, w: 2.1, h: 2.1, fill: { color: RED }, line: { color: RED }, objectName: "forma_" + (i + 1) });
    s.addText(p[0], { x: x + 0.2, y, w: 2.1, h: 2.1, fontSize: p[0].length > 1 ? 40 : 54, bold: true, color: WHITE, align: "center", valign: "middle", margin: 0, isTextBox: true });
    s.addText(p[1], { x, y: y + 2.25, w: 2.5, h: 0.55, fontSize: 28, bold: true, color: INK, align: "center", margin: 0, isTextBox: true });
    s.addText(p[2], { x, y: y + 2.8, w: 2.5, h: 0.5, fontSize: 24, color: MUTED, align: "center", margin: 0, isTextBox: true });
  });
  remember(s, "casco, máscara y coraza", 0.6, 5.95, 7.9);
  photo(s, "armour", 8.9, 1.5, 3.9, 4.85);
  s.addNotes("Tres partes clave: el kabuto (casco, con adornos para que los aliados te reconocieran), el mempō (máscara que protegía y asustaba al enemigo) y el dō (coraza). Estaba hecha de pequeñas láminas lacadas unidas con cordones de seda, más ligera y flexible que una armadura europea.");
}
{ // 11 · Mito vs realidad
  const s = content("Mito vs. realidad", "Guerra y legado", P2);
  const rows = [["Solo usaban espada", "Arco a caballo y arcabuces"], ["Odiaban la pólvora", "Nagashino (1575): 3.000 arcabuces"]];
  rows.forEach((r, i) => {
    const y = 1.45 + i * 1.05;
    card(s, 0.6, y, 4.6, 0.9, MIST, "mito");
    s.addText("✗ " + r[0], { x: 0.8, y, w: 4.3, h: 0.9, fontSize: 24, color: MUTED, valign: "middle", margin: 0, isTextBox: true });
    card(s, 5.45, y, 7.35, 0.9, PINK, "realidad");
    s.addText("✓ " + r[1], { x: 5.65, y, w: 7.0, h: 0.9, fontSize: 24, bold: true, color: INK, valign: "middle", margin: 0, isTextBox: true });
  });
  photo(s, "nagashino", 0.6, 3.75, 12.2, 2.85);
  s.addNotes("Mito 1: al principio se hablaba del «camino del arco y del caballo», no de la espada. Mito 2: los portugueses trajeron las armas de fuego en 1543 y en pocos años Japón fabricaba miles. En la batalla de Nagashino (1575), que se ve en el biombo, Oda Nobunaga usó filas de arcabuceros que disparaban por turnos.");
}
{ // 12 · Legendarios
  const s = content("Samuráis legendarios", "Guerra y legado", P2);
  card(s, 0.6, 1.5, 3.9, 4.85, MIST, "musashi");
  s.addText("Miyamoto Musashi", { x: 0.8, y: 1.65, w: 3.5, h: 0.5, fontSize: 24, bold: true, color: INK, margin: 0, isTextBox: true });
  s.addText("60", { x: 0.8, y: 2.3, w: 3.5, h: 1.5, fontSize: 96, bold: true, color: RED, align: "center", fontFace: "Cambria", margin: 0, isTextBox: true });
  s.addText("duelos y ninguna derrota", { x: 0.8, y: 3.85, w: 3.5, h: 1.0, fontSize: 24, color: INK, align: "center", margin: 0, isTextBox: true });
  s.addText("(1584 – 1645)", { x: 0.8, y: 5.4, w: 3.5, h: 0.5, fontSize: 20, color: MUTED, align: "center", margin: 0, isTextBox: true });
  const people = [["nobunaga", "Oda Nobunaga", "Empezó a unificar Japón"], ["ieyasu", "Tokugawa Ieyasu", "Shōgun en 1603"]];
  people.forEach((p, i) => {
    const x = 4.8 + i * 4.1;
    photo(s, p[0], x, 1.5, 3.9, 3.05);
    s.addText(p[1], { x, y: 4.95, w: 3.9, h: 0.55, fontSize: 24, bold: true, color: INK, align: "center", margin: 0, isTextBox: true });
    s.addText(p[2], { x, y: 5.5, w: 3.9, h: 0.55, fontSize: 24, color: RED, align: "center", margin: 0, isTextBox: true });
  });
  s.addNotes("Musashi llegó a ganar un duelo con un remo tallado como espada de madera y escribió «El libro de los cinco anillos». Oda Nobunaga empezó la unificación de Japón, pero murió traicionado en 1582. Tokugawa Ieyasu ganó la batalla de Sekigahara (1600) y su familia gobernó Japón hasta 1868.");
}
{ // 13 · El fin
  const s = content("El fin de los samuráis", "Guerra y legado", P2);
  const steps = [["1868", "El emperador recupera el poder"], ["1876", "Prohibido llevar espada"], ["1877", "Rebelión de Satsuma: última batalla"]];
  steps.forEach((st, i) => {
    const y = 1.55 + i * 1.3;
    s.addText(st[0], { x: 0.6, y, w: 1.8, h: 0.9, fontSize: 36, bold: true, color: RED, fontFace: "Cambria", valign: "middle", margin: 0, isTextBox: true });
    s.addText(st[1], { x: 2.5, y, w: 5.6, h: 0.9, fontSize: 24, color: INK, valign: "middle", margin: 0, isTextBox: true });
  });
  remember(s, "Saigō Takamori, «el último samurái»", 0.6, 5.6, 7.6);
  photo(s, "saigo", 8.6, 1.5, 4.2, 4.85);
  s.addNotes("Japón quiso modernizarse rápido para no ser colonizado. Los samuráis perdieron sus privilegios, su sueldo y su derecho a llevar espada. Saigō Takamori (foto) dirigió la rebelión de Satsuma en 1877 y murió en la batalla de Shiroyama. Su historia inspiró la película «El último samurái».");
}

// ========== 14. CONCLUSIÓN (común) ==========
pres.addSection({ title: "Cierre" });
{
  const s = content("Conclusión", "Cierre");
  const ideas = [["Servían", "a un señor, con un código de honor"], ["Evolucionaron", "del arco a la espada y a la pólvora"], ["Siguen vivos", "en el kendo, el cine y el anime"]];
  ideas.forEach((it, i) => {
    const y = 1.5 + i * 1.6;
    card(s, 0.6, y, 7.4, 1.4, MIST, "idea");
    seal(s, 0.85, y + 0.35, String(i + 1), 0.7, 24);
    s.addText(it[0], { x: 1.8, y: y + 0.1, w: 6.0, h: 0.6, fontSize: 28, bold: true, color: INK, margin: 0, isTextBox: true });
    s.addText(it[1], { x: 1.8, y: y + 0.7, w: 6.0, h: 0.55, fontSize: 24, color: MUTED, margin: 0, isTextBox: true });
  });
  photo(s, "wave", 8.35, 1.5, 4.45, 4.85);
  s.addNotes("Resumen de las dos partes: en «Historia y sociedad» vimos quiénes eran, su historia, su código y su vida; en «Guerra y legado», sus armas, sus mitos, sus héroes y su final. Su legado sigue vivo en el arte japonés (como «La gran ola» de Hokusai, de la época Edo), las artes marciales y la cultura popular.");
}

// ========== 15. FUENTES + FINAL (común) ==========
{
  const s = content("Fuentes", "Cierre");
  bullets(s, [
    ["Wikipedia: ", "«Samurái» y «Bushidō»"],
    ["Nitobe, I. (1900): ", "Bushidō, el alma de Japón"],
    ["Turnbull, S.: ", "The Samurai: A Military History"],
    ["Imágenes: ", "Wikimedia Commons (autor y licencia en cada diapositiva)"],
  ], 0.6, 1.5, 7.6, 3.8, 24);
  card(s, 0.6, 5.35, 7.6, 1.3, INK, "gracias");
  s.addText([{ text: "¡Gracias!  ", options: { bold: true, color: WHITE, fontFace: "Cambria", fontSize: 36 } }, { text: "ありがとう", options: { color: GOLD, fontSize: 28 } }], { x: 0.8, y: 5.35, w: 7.2, h: 1.3, valign: "middle", align: "center", margin: 0, isTextBox: true });
  photo(s, "himeji_keep", 8.6, 1.5, 4.2, 4.85);
  s.addNotes("Fuentes consultadas. Todas las imágenes son de Wikimedia Commons, de dominio público o con licencia Creative Commons, y cada una indica su autor y su licencia. Después, turno de preguntas: «¿Qué virtud del bushidō elegirías tú y por qué?»");
}
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("written", OUT);
})();
