(() => {
  const numberFormat = (lang, options = {}) => new Intl.NumberFormat(lang === 'uk' ? 'uk-UA' : lang === 'pl' ? 'pl-PL' : 'en-GB', options);
  document.querySelectorAll('[data-state-ai-calculator]').forEach((calculator) => {
    const lang = calculator.dataset.stateAiCalculator;
    const inputs = [...calculator.querySelectorAll('[data-state-ai-input]')];
    const results = [...calculator.querySelectorAll('[data-state-ai-result]')];
    const strings = {
      uk: { month: '/ міс.', hours: 'год', days: 'днів', zero: 'Не задано вартість впровадження.', nonpositive: 'Місячний ефект має бути позитивним.' },
      pl: { month: '/ mies.', hours: 'godz.', days: 'dni', zero: 'Nie podano kosztu wdrożenia.', nonpositive: 'Miesięczny efekt musi być dodatni.' },
      en: { month: '/ month', hours: 'hours', days: 'days', zero: 'Implementation cost not specified.', nonpositive: 'Monthly net value must be positive.' }
    }[lang];
    const format = numberFormat(lang, { maximumFractionDigits: 1 });
    const money = (value) => `${numberFormat(lang, { maximumFractionDigits: 0 }).format(value)} PLN`;
    const paybackNote = calculator.querySelector('[data-state-ai-payback-note]');
    const update = () => {
      const v = inputs.map((input) => Math.min(Number(input.max), Math.max(Number(input.min), Number(input.value) || 0)));
      inputs.forEach((input, i) => { input.value = String(v[i]); });
      const [tasksPerDay, manualMinutes, reviewMinutes, workingDays, hourlyRate, monthlyAiCost, monthlyMaintenance, implementationCost] = v;
      const savedHours = tasksPerDay * Math.max(0, manualMinutes - reviewMinutes) * workingDays / 60;
      const recoveredTimeValue = savedHours * hourlyRate;
      const monthlyNetValue = recoveredTimeValue - monthlyAiCost - monthlyMaintenance;
      const paybackMonths = monthlyNetValue > 0 ? implementationCost / monthlyNetValue : null;
      results[0].textContent = `${format.format(savedHours)} ${strings.hours}`;
      results[1].textContent = `${format.format(savedHours / 8)} ${strings.days}`;
      results[2].textContent = money.format(recoveredTimeValue);
      results[3].textContent = `${money(monthlyNetValue)} ${strings.month}`;
      if (implementationCost > 0 && paybackMonths !== null) {
        results[4].textContent = `${format.format(paybackMonths)} ${lang === 'uk' ? 'міс.' : strings.month === '/ mies.' ? 'mies.' : 'months'}`;
        paybackNote.textContent = '';
      } else if (implementationCost === 0) {
        results[4].textContent = '—';
        paybackNote.textContent = strings.zero;
      } else {
        results[4].textContent = '—';
        paybackNote.textContent = strings.nonpositive;
      }
    };
    inputs.forEach((input) => input.addEventListener('input', update));
    update();
  });
})();
