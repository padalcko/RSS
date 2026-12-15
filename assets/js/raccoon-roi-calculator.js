/* Raccoon SEO Studio — client-side UAH automation economics calculator. */
(() => {
  'use strict';
  const defaults = {tasks:200,manual:10,review:2,hourly:300,setup:12000,monthly:1800,realisation:100};
  const limits = {tasks:1000000,manual:10080,review:10080,hourly:10000000,setup:1000000000,monthly:1000000000,realisation:100};
  const words = {
    uk:{locale:'uk-UA',none:'Не окупається',na:'Не визначено',immediate:'Одразу',impossible:'Недосяжно за цих умов',invalid:'Введіть коректні невід’ємні числа в межах полів.',positive:'Позитивний розрахунковий ефект',zero:'Поточна користь дорівнює витратам',negative:'Витрати перевищують розрахункову користь',h:'год',m:'хв',months:'міс.',extra:'додаткової роботи'},
    pl:{locale:'pl-PL',none:'Brak zwrotu',na:'Nie określono',immediate:'Natychmiast',impossible:'Nieosiągalne przy tych założeniach',invalid:'Wprowadź poprawne nieujemne liczby w dopuszczalnym zakresie.',positive:'Dodatni szacowany efekt',zero:'Bieżące korzyści równają się kosztom',negative:'Koszty przekraczają szacowane korzyści',h:'godz.',m:'min',months:'mies.',extra:'dodatkowej pracy'},
    en:{locale:'en-GB',none:'No payback',na:'Not defined',immediate:'Immediate',impossible:'Not achievable under these assumptions',invalid:'Enter valid non-negative numbers within the field limits.',positive:'Positive estimated benefit',zero:'Current benefit equals running costs',negative:'Costs exceed estimated benefit',h:'h',m:'min',months:'months',extra:'additional work'}
  };
  const nearZero = n => Math.abs(n) < 1e-8 ? 0 : n;
  const ceiling = n => Math.ceil(n - Math.min(1e-9, n / 2));
  function calculate(v) {
    const hours = v.tasks * (v.manual - v.review) / 60;
    const gross = hours * v.hourly;
    const realised = gross < 0 ? gross : gross * v.realisation / 100;
    const net = nearZero(realised - v.monthly);
    const perTaskGross = (v.manual - v.review) / 60 * v.hourly;
    const perTask = perTaskGross < 0 ? perTaskGross : perTaskGross * v.realisation / 100;
    const required = cost => perTask > 0 ? ceiling(cost / perTask) : (cost === 0 && perTask === 0 ? 0 : null);
    const yearNet = 12 * net - v.setup;
    const cost12 = v.setup + 12 * v.monthly;
    return {hours,gross,realised,net,payback:net>0 ? v.setup/net : null,breakEven:required(v.monthly),target12:required(v.monthly+v.setup/12),yearNet,roi12:cost12>0?100*yearNet/cost12:null};
  }
  function mount(root) {
    const w=words[(root.lang || document.documentElement.lang || 'en').split('-')[0]] || words.en;
    const inputs=Object.fromEntries(Object.keys(defaults).map(k=>[k,root.querySelector(`[data-roi-input="${k}"]`)]));
    if(Object.values(inputs).some(el=>!el)) return;
    const output=(key,value)=>root.querySelectorAll(`[data-roi-output="${key}"]`).forEach(el=>{el.textContent=value;});
    const num=(n,d=2)=>new Intl.NumberFormat(w.locale,{maximumFractionDigits:d}).format(n);
    const money=n=>new Intl.NumberFormat(w.locale,{style:'currency',currency:'UAH',currencyDisplay:'code',maximumFractionDigits:2}).format(nearZero(n));
    const time=n=>{const mins=Math.round(Math.abs(n)*60); return `${num(Math.floor(mins/60),0)} ${w.h} ${num(mins%60,0)} ${w.m}${n<0?' ('+w.extra+')':''}`;};
    function update(){
      const v=Object.fromEntries(Object.entries(inputs).map(([k,el])=>[k,el.valueAsNumber]));
      if(Object.entries(v).some(([k,n])=>!Number.isFinite(n)||n<0||n>limits[k]||!inputs[k].validity.valid)||!Number.isInteger(v.tasks)){
        ['hours','gross','realised','net','payback','breakEven','target12','yearNet','roi12'].forEach(k=>output(k,'—'));
        output('status',w.invalid);return;
      }
      const r=calculate(v);
      output('hours',time(r.hours));
      ['gross','realised','net','yearNet'].forEach(k=>output(k,money(r[k])));
      output('payback',r.payback===null?w.none:r.payback===0?w.immediate:`${num(r.payback)} ${w.months}`);
      ['breakEven','target12'].forEach(k=>output(k,r[k]===null?w.impossible:num(r[k],0)));
      output('roi12',r.roi12===null?w.na:`${num(r.roi12)}%`);
      output('status',r.net>0?w.positive:r.net<0?w.negative:w.zero);
    }
    function preset(key){Object.entries(defaults).forEach(([k,v])=>{inputs[k].value=k==='tasks'&&key==='B'?20:v;});update();}
    Object.values(inputs).forEach(el=>el.addEventListener('input',update));
    root.querySelectorAll('[data-roi-preset]').forEach(button=>button.addEventListener('click',()=>preset(button.dataset.roiPreset)));
    preset('A');
  }
  if(typeof module==='object'&&module.exports) module.exports={calculate,defaults};
  if(typeof document!=='undefined') {
    const init=()=>document.querySelectorAll('[data-roi-calculator]').forEach(mount);
    if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init,{once:true}); else init();
  }
})();
