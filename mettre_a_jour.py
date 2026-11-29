from pathlib import Path
import argparse, shutil, re
p=argparse.ArgumentParser(description='Mise à jour du simulateur LLM v15 vers v16');p.add_argument('index',nargs='?',default='index.html');a=p.parse_args();f=Path(a.index);s=f.read_text(encoding='utf-8')
if 'Version 16 — API et probabilités' in s: raise SystemExit('Déjà mis à jour.')
def replace(old,new):
 global s
 if s.count(old)!=1: raise SystemExit('Version incompatible, aucun fichier modifié. Motif : '+old[:100])
 s=s.replace(old,new,1)
replace('Version 15 — Température interactive','Version 16 — API et probabilités')
replace('<option value="feather">Distant — API Featherless AI</option>','<option value="feather">Distant — API Featherless AI</option><option value="openrouter">Distant — API OpenRouter</option>')
replace('<label for="model">Modèle de langage</label>','''<div id="openrouterAuth" hidden><label for="orKey">Clé API OpenRouter (professeur)</label><input id="orKey" type="password" autocomplete="off" spellcheck="false" style="width:100%;padding:10px" placeholder="Clé API"><p class="muted">Clé conservée uniquement dans la page ouverte. <a href="https://openrouter.ai/keys" target="_blank" rel="noopener noreferrer">Créer une clé</a>. Les requêtes peuvent être payantes.</p><button id="orRefresh" type="button">Actualiser les modèles</button><label><input id="orCompatible" type="checkbox" checked> Afficher uniquement les modèles déclarant logprobs et top_logprobs</label></div><label for="model">Modèle de langage</label>''')
replace('<p class="muted" id="availability"></p>','''<p class="muted" id="availability"></p><div id="hfRouteBox" hidden><label for="hfRoute">Hébergeur Hugging Face</label><select id="hfRoute"><option value="">Automatique</option></select></div>''')
replace('const hfEnd=models.length;', '''models.push(
{name:'Llama 3.1 8B — BASE',source:'meta-llama/Llama-3.1-8B',group:'Base',type:'Préentraînement',year:2024,params:8000,layers:32,lang:'Multilingue (dont français)',org:'Meta',country:'États-Unis',license:'Llama 3.1 Community License',vocab:'128 256',desc:'Complétion brute via un hébergeur Hugging Face compatible. Disponibilité à vérifier.'},
{name:'Qwen2.5-7B — BASE',source:'Qwen/Qwen2.5-7B',group:'Base',type:'Préentraînement',year:2024,params:7600,layers:28,lang:'Multilingue (dont français)',org:'Alibaba',country:'Chine',license:'Apache 2.0',vocab:'151 936 (configuration)',desc:'Complétion brute via un hébergeur Hugging Face compatible. Disponibilité à vérifier.'});
const hfEnd=models.length;''')
replace("const remote=()=>hf()||feather();","const or=()=>$('engine').value==='openrouter'; const remote=()=>hf()||feather()||or();")
replace("$('apiProbRow').hidden=!remote()||$('greedy').checked;","$('apiProbRow').hidden=!remote();")
replace("return !$('greedy').checked&&$('apiProb').checked;","return $('apiProb').checked;")
replace("if(feather())return mode==='raw'||!!selected().chat;","if(or())return mode==='chat'&&!!selected()?.or; if(feather())return mode==='raw'||!!selected().chat;")
replace("if(feather()){generateFeather(prompt);return;}","if(or()){generateOpenRouter(prompt);return;}if(feather()){generateFeather(prompt);return;}")
replace("if(feather()){checkFeather();return;}","if(or()){loadOpenRouter();return;}if(feather()){checkFeather();return;}")
replace("model,messages:[{role:'user',content:prompt}],max_tokens:n,temperature:greedy?0:temp,...apiProbParams(true)","model: model+($('hfRoute').value?':'+$('hfRoute').value:''),messages:[{role:'user',content:prompt}],max_tokens:n,temperature:greedy?0:temp,...apiProbParams(true)")
replace("const provider=routes.find(r=>r.task==='text-generation')?.provider||'auto';","const provider=$('hfRoute').value||routes.find(r=>r.task==='text-generation')?.provider||'auto';")
replace("max_new_tokens:n,return_full_text:false,do_sample:!greedy,", "max_new_tokens:n,return_full_text:false,do_sample:!greedy,details:true,...(wantsAPIProbs()?{top_n_tokens:5}:{}),")
replace("text=d.generated_text;usage=d.details?.generated_tokens}","text=d.generated_text;usage=d.details?.generated_tokens;renderHFBase(d,greedy?0:temp)}")
replace("renderAPIProbs(d.choices[0],'Hugging Face',temp)","renderAPIProbs(d.choices[0],'Hugging Face'+($('hfRoute').value?' / '+$('hfRoute').value:''),greedy?0:temp)")
replace("renderAPIProbs(d.choices?.[0],'Featherless',Number($('temp').value))","renderAPIProbs(d.choices?.[0],'Featherless',greedy?0:Number($('temp').value))")
replace("routes=[...new Map([...h,...rr].map(r=>[r.provider+'|'+r.task,r])).values()];","routes=[...new Map([...h,...rr].map(r=>[r.provider+'|'+r.task,r])).values()]; updateHFRoutes();")
replace("const diag='Hub : '","updateHFRoutes(); const diag='Hub : '")
replace("$('mode').onchange=()=>{invalidateLocalPredictions();modeHelp();controls()}","$('mode').onchange=()=>{invalidateLocalPredictions();updateHFRoutes();modeHelp();controls()}")
replace("$('tempValue').textContent=$('temp').value;refreshLocalPredictions()","$('tempValue').textContent=$('temp').value;refreshLocalPredictions();if(remote())markStale()")
replace("$('greedy').onchange=()=>{controls();refreshLocalPredictions()}","$('greedy').onchange=()=>{controls();refreshLocalPredictions();if(remote())markStale()}")
# Install extension before the initial invocation (all original variables are initialized).
replace('restoreFeatherKey();populate();show();probeGPU();initAuth();',Path(__file__).with_name('extension.js').read_text(encoding='utf-8')+'\nrestoreFeatherKey();populate();show();probeGPU();initAuth();')
bak=f.with_name(f.name+'.v15.bak');shutil.copy2(f,bak);f.write_text(s,encoding='utf-8');print('Mise à jour effectuée :',f,'\nSauvegarde :',bak,'\nConservez worker.js inchangé.')
