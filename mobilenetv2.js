// Laboratoire de vision indépendant du moteur LLM.
const el = id => document.getElementById(id);
const input = el('mnFile'), preview = el('mnPreview'), run = el('mnRun');
const status = el('mnStatus'), results = el('mnResults'), dialog = el('mnDialog');
let classifier, imageUrl = '', busy = false;
el('mnInfo').addEventListener('click', () => {
  const frame = el('mnFrame');
  if (!frame.hasAttribute('src')) frame.src = './modeles/mobilenetv2.html';
  dialog.showModal();
});
el('mnClose').addEventListener('click', () => dialog.close());
dialog.addEventListener('click', e => { if (e.target === dialog) { const r = dialog.getBoundingClientRect(); if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dialog.close(); } });
function reset() {
  results.replaceChildren();
  if (imageUrl) URL.revokeObjectURL(imageUrl);
  imageUrl = '';
  preview.removeAttribute('src');
  preview.hidden = true;
  run.disabled = true;
}
input.addEventListener('change', () => {
  reset();
  const file = input.files[0];
  if (!file) { status.textContent = 'Sélectionnez une image.'; return; }
  if (!file.type.startsWith('image/')) { status.textContent = 'Choisissez un fichier image valide.'; return; }
  imageUrl = URL.createObjectURL(file);
  preview.onload = () => { preview.hidden = false; run.disabled = busy; status.textContent = 'Image prête à analyser.'; };
  preview.onerror = () => { reset(); status.textContent = 'Impossible de lire cette image. Essayez un fichier JPG ou PNG.'; };
  preview.src = imageUrl;
});
run.addEventListener('click', async () => {
  if (!imageUrl || busy) return;
  busy = true; run.disabled = true; input.disabled = true; results.replaceChildren();
  try {
    if (!classifier) {
      status.textContent = 'Chargement de Transformers.js et des poids MobileNetV2…';
      const { pipeline } = await import('https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.7.2');
      classifier = await pipeline('image-classification', 'onnx-community/mobilenet_v2_1.0_224', {
        device: 'wasm', dtype: 'q8',
        progress_callback: p => {
          if (p.status === 'progress' && Number.isFinite(p.progress)) status.textContent = 'Téléchargement : ' + (p.file || '') + ' — ' + Math.round(p.progress) + ' %';
        }
      });
    }
    status.textContent = 'Analyse locale en cours…';
    const start = performance.now();
    const predictions = await classifier(imageUrl, { top_k: 5 });
    for (const { label, score } of predictions) {
      const row = document.createElement('div'); row.className = 'mn-pred';
      const name = document.createElement('span'); name.textContent = label;
      const track = document.createElement('div'); track.className = 'track'; track.setAttribute('aria-hidden','true');
      const fill = document.createElement('div'); fill.className = 'fill'; fill.style.width = Math.max(0, Math.min(100, score * 100)) + '%'; track.append(fill);
      const value = document.createElement('strong'); value.textContent = (score * 100).toLocaleString('fr-FR', { maximumFractionDigits: 2 }) + ' %';
      row.append(name, track, value); results.append(row);
    }
    status.textContent = 'Analyse terminée en ' + ((performance.now() - start) / 1000).toLocaleString('fr-FR', {maximumFractionDigits: 2}) + ' s (hors chargement du modèle).';
  } catch (error) {
    status.textContent = 'Erreur : ' + (error?.message || String(error)) + ' — Vérifiez la connexion et essayez de nouveau.';
    console.error('MobileNetV2', error);
  } finally { busy = false; input.disabled = false; run.disabled = !imageUrl; }
});
