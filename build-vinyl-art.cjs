const fs = require('node:fs');
const path = require('node:path');

const root = __dirname;
const outDir = path.join(root, 'print');
fs.mkdirSync(outDir, { recursive: true });

function embeddedImage(relativePath, mime) {
  const data = fs.readFileSync(path.join(root, relativePath)).toString('base64');
  return `data:${mime};base64,${data}`;
}

const logo = embeddedImage('branding/logo.png', 'image/png');
const products = {
  xcalabresa: embeddedImage('assets/menu/recortes/x-calabresa.webp', 'image/webp'),
  camarao: embeddedImage('assets/menu/recortes/camarao.webp', 'image/webp'),
  kebab: embeddedImage('assets/menu/recortes/kebab-cheese.webp', 'image/webp'),
  tosta: embeddedImage('assets/menu/recortes/tosta-rustica.webp', 'image/webp'),
  petiscada: embeddedImage('assets/menu/recortes/petiscada.webp', 'image/webp'),
  caipirinha: embeddedImage('assets/menu/recortes/caipirinha.webp', 'image/webp'),
  sangria: embeddedImage('assets/menu/recortes/sangria-maracuja.webp', 'image/webp')
};

const foodItems = [
  {
    number: '01', category: 'NA CHAPA', title: ['X', 'Calabresa'],
    description: ['Hambúrguer de vaca,', 'linguiça calabresa, queijo,', 'bacon, ovo e salada.'],
    image: products.xcalabresa, side: 'left', height: 340
  },
  {
    number: '02', category: 'PETISCO', title: ['Camarão', 'EBY FRY'],
    description: ['6 unidades.'],
    image: products.camarao, side: 'right', height: 340
  },
  {
    number: '03', category: 'KEBAB', title: ['Kebab', 'Cheese'],
    description: ['Carne de kebab, cheddar,', 'cebola frita, batata palha', 'e salada.'],
    image: products.kebab, side: 'left', height: 310
  },
  {
    number: '04', category: 'TOSTA', title: ['Tosta', 'Rústica'],
    description: ['Presunto e queijo.'],
    image: products.tosta, side: 'right', height: 310
  },
  {
    number: '05', category: 'PETISCOS', title: ['Petiscada', 'à', 'Brazillian'],
    description: ['Nuggets, batata frita,', 'linguiça e molho.'],
    image: products.petiscada, side: 'left', height: 310
  }
];

function textLines(lines, x, firstY, size, color, weight = 800, lineHeight = 1.05, anchor = 'start', extra = '') {
  return `<text x="${x}" y="${firstY}" text-anchor="${anchor}" font-family="Arial Narrow, Arial, sans-serif" font-size="${size}" font-weight="${weight}" fill="${color}" ${extra}>${lines.map((line, i) => `<tspan x="${x}" dy="${i ? size * lineHeight : 0}">${line}</tspan>`).join('')}</text>`;
}

function foodCard(item, y) {
  const x = 25, w = 560, h = item.height;
  const imageX = item.side === 'left' ? x + 12 : x + 198;
  const textX = item.side === 'left' ? x + 382 : x + 25;
  const textWidth = 160;
  const titleY = y + (item.title.length === 2 ? 145 : 115);
  const descriptionY = titleY + item.title.length * 32 + 15;
  const image = `<circle cx="${imageX + 175}" cy="${y + h / 2}" r="${Math.min(128, h * 0.39)}" fill="#edc477" opacity=".26"/><image href="${item.image}" x="${imageX}" y="${y + 35}" width="350" height="${h - 70}" preserveAspectRatio="xMidYMid meet"/>`;
  const title = textLines(item.title, textX, titleY, 27, '#102e23', 900, 1.12, 'start');
  const desc = textLines(item.description, textX, descriptionY, 13, '#46594c', 600, 1.35, 'start');
  return `<g>
    <rect x="${x}" y="${y + 7}" width="${w}" height="${h}" rx="22" fill="#061d16" opacity=".55"/>
    <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="22" fill="#fff4df"/>
    <path d="M${x + 22} ${y + 22}h42" stroke="#f15b2a" stroke-width="6" stroke-linecap="round"/>
    <text x="${x + 77}" y="${y + 29}" font-family="Arial, sans-serif" font-size="11" font-weight="800" letter-spacing="1" fill="#b43b16">${item.number}  ·  ${item.category}</text>
    ${image}
    ${title}
    ${desc}
  </g>`;
}

function drinkCard(x, title, subtitle, image, number) {
  const y = 1745, w = 270, h = 440;
  const mainTitle = textLines([title], x + w / 2, y + 100, title === 'CAIPIRINHA' ? 32 : 35, '#102e23', 900, 1, 'middle');
  const secondary = subtitle ? `<text x="${x + w / 2}" y="${y + 132}" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="800" letter-spacing="2.2" fill="#b43b16">${subtitle}</text>` : '';
  return `<g>
    <rect x="${x}" y="${y + 7}" width="${w}" height="${h}" rx="22" fill="#061d16" opacity=".55"/>
    <rect x="${x}" y="${y}" width="${w}" height="${h}" rx="22" fill="#fff4df"/>
    <text x="${x + 20}" y="${y + 31}" font-family="Arial, sans-serif" font-size="12" font-weight="800" letter-spacing="2" fill="#b43b16">${number}  ·  DO BAR</text>
    ${mainTitle}${secondary}
    <circle cx="${x + w / 2}" cy="${y + 308}" r="122" fill="#edc477" opacity=".22"/>
    <image href="${image}" x="${x + 16}" y="${y + 145}" width="${w - 32}" height="278" preserveAspectRatio="xMidYMid meet"/>
  </g>`;
}

let foodY = 25;
const cards = foodItems.map(item => {
  const markup = foodCard(item, foodY);
  foodY += item.height + 10;
  return markup;
}).join('\n');
const svg = `<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="610mm" height="2500mm" viewBox="0 0 610 2500" role="img" aria-labelledby="title desc">
  <title id="title">Brazillian Coffee — destaques da ementa, vinil 61 × 250 cm</title>
  <desc id="desc">Arte vertical sem preços, com X Calabresa, Camarão EBY FRY, Kebab Cheese, Tosta Rústica, Petiscada à Brazillian, Caipirinha e Sangria de Maracujá.</desc>
  <defs>
    <pattern id="dots" width="34" height="34" patternUnits="userSpaceOnUse"><circle cx="5" cy="5" r="1.8" fill="#edc477" opacity=".16"/></pattern>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#173c2d"/><stop offset="1" stop-color="#0c2b21"/></linearGradient>
    <radialGradient id="glow"><stop offset="0" stop-color="#f15b2a" stop-opacity=".16"/><stop offset="1" stop-color="#f15b2a" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="610" height="2500" fill="url(#bg)"/>
  <rect width="610" height="2500" fill="url(#dots)"/>
  <circle cx="305" cy="190" r="285" fill="url(#glow)"/>
  <path d="M18 0v2500M592 0v2500" stroke="#edc477" stroke-opacity=".48" stroke-width="1.2"/>
  <path d="M30 0v2500M580 0v2500" stroke="#f15b2a" stroke-opacity=".55" stroke-width="2"/>
  ${cards}
  <g>
    <rect x="25" y="1685" width="560" height="48" rx="24" fill="#edc477"/>
    <text x="305" y="1717" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="900" letter-spacing="4" fill="#102e23">CAIPIRINHA &amp; SANGRIA  ·  DO BAR</text>
  </g>
  ${drinkCard(25, 'CAIPIRINHA', '', products.caipirinha, '06')}
  ${drinkCard(315, 'SANGRIA', 'DE MARACUJÁ', products.sangria, '07')}
  <path d="M25 2200h560" stroke="#f15b2a" stroke-width="5"/>
  <image href="${logo}" x="105" y="2208" width="400" height="267" preserveAspectRatio="xMidYMid meet"/>
  <text x="305" y="2494" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="800" letter-spacing="3" fill="#edc477">CAFÉ &amp; STREET FOOD</text>
</svg>`;

const svgPath = path.join(outDir, 'Brazillian Coffee - Vinil 61x250 cm.svg');
const htmlPath = path.join(outDir, 'Brazillian Coffee - Vinil 61x250 cm.html');
fs.writeFileSync(svgPath, svg, 'utf8');
const html = `<!doctype html><html lang="pt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Brazillian Coffee — Vinil 61 × 250 cm</title><style>@page{size:610mm 2500mm;margin:0}html,body{margin:0;width:610mm;height:2500mm;background:#102e23;print-color-adjust:exact;-webkit-print-color-adjust:exact}svg{display:block;width:610mm;height:2500mm}</style></head><body>${svg}</body></html>`;
fs.writeFileSync(htmlPath, html, 'utf8');
console.log(`Created ${svgPath}`);
console.log(`Created ${htmlPath}`);
