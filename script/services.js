(() => {
  const data = JSON.parse(document.getElementById("services-data").textContent);
  const locale = document.documentElement.lang;
  const { messages } = data;
  const services = new Map(data.services.map(service => [service.id, service]));
  const packages = new Map(data.packages.map(item => [item.id, item]));
  const key = "raccoon-services-estimate";
  const list = document.querySelector("[data-services-selection]");
  const mobileBar = document.querySelector("[data-services-mobile]");
  const dialog = document.querySelector(".services-dialog");
  const configurator = document.getElementById("service-configurator");
  const layout = window.matchMedia("(min-width: 960px)");
  const currencyControl = document.querySelector("[data-services-currency]");
  const addButtons = [...document.querySelectorAll("[data-service-select]")];
  const packageButtons = [...document.querySelectorAll("[data-package-select]")];
  const inquiryButtons = [...document.querySelectorAll("[data-services-inquiry]")];
  const priceLabels = [...document.querySelectorAll("[data-service-price]")];
  const form = document.querySelector(".modal .js-lead-form");

  let currency = data.currency;
  let selected = new Map();
  let selectedPackage = null;
  let activeInquiry = false;
  let dialogTrigger = null;

  function selectService(service, quantity) {
    if (service.group) {
      for (const id of selected.keys()) {
        if (services.get(id).group === service.group) selected.delete(id);
      }
    }
    selected.set(service.id, quantity);
  }

  function hours(value) {
    return Math.max(1, Math.min(999, Math.trunc(Number(value)) || 1));
  }

  try {
    const saved = JSON.parse(localStorage.getItem(key));
    if (saved && Array.isArray(saved.services)) {
      for (const entry of saved.services) {
        const service = services.get(entry?.id);
        if (service) selectService(service, service.billing === "hourly" ? hours(entry.quantity) : 1);
      }
      selectedPackage = packages.get(saved.packageId) || null;
    }
  } catch {
    // The catalog remains usable when storage is disabled or unreadable.
  }

  function save() {
    try {
      localStorage.setItem(key, JSON.stringify({
        services: [...selected].map(([id, quantity]) => ({ id, quantity })),
        packageId: selectedPackage?.id ?? null,
      }));
    } catch {
      // Continue with the in-memory estimate.
    }
  }

  const formatter = new Intl.NumberFormat(locale);
  const euroFormatter = new Intl.NumberFormat("en");
  function money(amount) {
    if (currency === "EUR") return "€" + euroFormatter.format(amount);
    return formatter.format(amount).replace(/[,.](?=\d{3}\b)/g, "\u00a0") + "\u00a0" + (currency === "UAH" ? "грн" : "zł");
  }

  function priceStatus(id) {
    if (selectedPackage?.includes.includes(id)) return "included";
    if (selectedPackage?.partial.includes(id)) return "agreement";
    return null;
  }

  function estimate() {
    let hourlyTotal = 0;
    let oneTimeTotal = 0;
    let monthlyTotal = selectedPackage?.prices[currency] ?? 0;
    const selectedServices = [];
    for (const [id, quantity] of selected) {
      const service = services.get(id);
      const status = priceStatus(id);
      const unitPrice = service.prices[currency];
      const lineTotal = status ? 0 : quantity * unitPrice;
      if (service.billing === "monthly") monthlyTotal += lineTotal;
      else {
        oneTimeTotal += lineTotal;
        if (service.billing === "hourly") hourlyTotal += lineTotal;
      }
      selectedServices.push({
        id, quantity, name: service.name, unitPrice, billing: service.billing,
        lineTotal, ...(status ? { packageStatus: status } : {}),
      });
    }
    return {
      source: "services-page", locale, market: data.markets[currency], currency, selectedServices,
      selectedPackage: selectedPackage ? {
        id: selectedPackage.id, name: selectedPackage.name, unitPrice: selectedPackage.prices[currency], billing: "monthly",
      } : null,
      oneTimeTotal, monthlyTotal, hourlyTotal, estimateOnly: true,
    };
  }

  function track(event, extra = {}) {
    const { market, oneTimeTotal, monthlyTotal } = estimate();
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({
      event, locale, currency, market, page_path: window.location.pathname,
      selected_services_count: selected.size, one_time_total: oneTimeTotal, monthly_total: monthlyTotal,
      ...extra,
    });
  }

  function selectionRow(name, id, amount, billing, quantity, status) {
    const item = document.createElement("li");
    const text = document.createElement("span");
    const title = document.createElement("strong");
    title.textContent = name;
    const price = document.createElement("small");
    const suffix = billing === "monthly" ? messages.perMonth : billing === "hourly" ? messages.perHour : "";
    price.textContent = status ? messages[status] : [money(amount), suffix].filter(Boolean).join(" · ");
    text.append(title, price);

    const remove = document.createElement("button");
    remove.type = "button";
    remove.textContent = messages.remove;
    remove.setAttribute("aria-label", messages.remove + " — " + name);
    remove.dataset.remove = id;
    item.append(text, remove);

    if (billing === "hourly" && !status) {
      const label = document.createElement("label");
      label.textContent = messages.hours + " ";
      const quantityInput = document.createElement("input");
      Object.assign(quantityInput, { type: "number", min: "1", max: "999", step: "1", value: quantity });
      quantityInput.dataset.hours = id;
      label.append(quantityInput);
      item.append(label);
    }
    return item;
  }

  function updateTotals(project = estimate()) {
    for (const [key, total] of Object.entries({
      oneTime: project.oneTimeTotal, monthly: project.monthlyTotal, hourly: project.hourlyTotal,
    })) {
      document.querySelectorAll('[data-total="' + key + '"]').forEach(node => { node.textContent = money(total); });
    }
    document.querySelector("[data-hourly-total]").hidden = !project.hourlyTotal;
    document.querySelector("[data-mobile-monthly]").hidden = !project.monthlyTotal;
    document.querySelector("[data-services-count]").textContent =
      messages.count + ": " + (selected.size + Number(Boolean(selectedPackage)));
  }

  function render() {
    const project = estimate();
    const hasSelection = Boolean(selected.size || selectedPackage);
    const rows = project.selectedServices.map(item =>
      selectionRow(item.name, item.id, item.unitPrice, item.billing, item.quantity, item.packageStatus));
    if (selectedPackage) {
      rows.unshift(selectionRow(selectedPackage.name, selectedPackage.id, selectedPackage.prices[currency], "monthly"));
    }
    list.replaceChildren(...rows);
    document.querySelector("[data-services-empty]").hidden = hasSelection;
    document.querySelector("[data-services-clear]").disabled = !hasSelection;
    inquiryButtons.forEach(button => { button.disabled = !hasSelection; });
    mobileBar.hidden = !hasSelection || layout.matches;

    priceLabels.forEach(label => {
      const id = label.dataset.servicePrice;
      const price = (services.get(id) || packages.get(id)).prices[currency];
      label.value = price;
      label.textContent = money(price);
    });
    addButtons.forEach(button => {
      const id = button.dataset.serviceSelect;
      const status = priceStatus(id);
      const indicator = document.getElementById("estimate-" + id);
      indicator.hidden = !status;
      indicator.textContent = status ? messages[status] : "";
      button.setAttribute("aria-pressed", String(selected.has(id)));
      button.setAttribute("aria-label", (selected.has(id) ? messages.remove : messages.add) + " — " + services.get(id).name);
    });
    packageButtons.forEach(button => {
      button.setAttribute("aria-pressed", String(button.dataset.packageSelect === selectedPackage?.id));
    });
    updateTotals(project);
  }

  function showConfigurator(trigger) {
    if (layout.matches) {
      configurator.scrollIntoView({ block: "nearest" });
    } else if (!dialog.open) {
      dialogTrigger = trigger;
      dialog.showModal();
    }
    track("service_configurator_open");
  }

  function applyLayout() {
    if (dialog.open) dialog.close();
    if (layout.matches) dialog.setAttribute("open", "");
    mobileBar.hidden = layout.matches || !(selected.size || selectedPackage);
  }

  for (const button of addButtons) {
    button.addEventListener("click", () => {
      const service = services.get(button.dataset.serviceSelect);
      const previous = [...selected.keys()];
      const removing = selected.delete(service.id);
      if (!removing) selectService(service, 1);
      save();
      render();
      for (const id of previous.filter(id => !selected.has(id))) {
        const removed = services.get(id);
        track("service_remove", { service_id: id, service_category: removed.category, billing_type: removed.billing });
      }
      if (!removing) track("service_add", { service_id: service.id, service_category: service.category, billing_type: service.billing });
    });
  }

  packageButtons.forEach(button => {
    button.addEventListener("click", () => {
      const item = packages.get(button.dataset.packageSelect);
      const removing = selectedPackage?.id === item.id;
      selectedPackage = removing ? null : item;
      save();
      render();
      track(removing ? "service_remove" : "service_package_select", { package_id: item.id, billing_type: "monthly" });
      if (!removing) showConfigurator(button);
    });
  });

  list.addEventListener("click", event => {
    const button = event.target.closest("[data-remove]");
    if (!button) return;
    const id = button.dataset.remove;
    const next = button.closest("li").nextElementSibling?.querySelector("button")?.dataset.remove;
    const service = services.get(id);
    if (service) selected.delete(id);
    else selectedPackage = null;
    save();
    render();
    track("service_remove", service
      ? { service_id: id, service_category: service.category, billing_type: service.billing }
      : { package_id: id, billing_type: "monthly" });
    const target = [...list.querySelectorAll("button")].find(node => node.dataset.remove === next)
      || list.querySelector("button") || (layout.matches ? addButtons.find(node => node.dataset.serviceSelect === id) || packageButtons.find(node => node.dataset.packageSelect === id) : dialog.querySelector("[data-services-close]"));
    target?.focus({ preventScroll: true });
  });

  list.addEventListener("input", event => {
    const input = event.target.closest("[data-hours]");
    if (input && input.validity.valid && input.value !== "") {
      selected.set(input.dataset.hours, hours(input.value));
      save();
      updateTotals();
    }
  });
  list.addEventListener("change", event => {
    const input = event.target.closest("[data-hours]");
    if (input) {
      input.value = hours(input.value);
      selected.set(input.dataset.hours, Number(input.value));
      save();
      updateTotals();
    }
  });

  document.querySelector("[data-services-clear]").addEventListener("click", () => {
    selected.clear();
    selectedPackage = null;
    save();
    render();
    track("service_configurator_clear");
    if (layout.matches) addButtons[0].focus();
    else dialog.querySelector("[data-services-close]").focus();
  });

  currencyControl.addEventListener("change", () => {
    currency = currencyControl.value;
    render();
    track("service_currency_change");
  });

  document.querySelectorAll("[data-service-category]").forEach(link => {
    link.addEventListener("click", () => track("service_category_click", { service_category: link.dataset.serviceCategory }));
  });

  document.querySelector("[data-services-view]").addEventListener("click", event => showConfigurator(event.currentTarget));
  dialog.querySelector("[data-services-close]").addEventListener("click", () => dialog.close());
  dialog.addEventListener("close", () => {
    if (!activeInquiry) dialogTrigger?.focus({ preventScroll: true });
    dialogTrigger = null;
  });
  layout.addEventListener("change", applyLayout);

  document.addEventListener("click", event => {
    const button = event.target.closest(".js-open-modal");
    if (!button) return;
    activeInquiry = button.hasAttribute("data-services-inquiry");
    if (!activeInquiry) return;
    if (dialog.matches(":modal")) dialog.close();
    track("service_inquiry_open");
  }, true);

  form.addEventListener("lead:prepare", event => {
    if (activeInquiry) Object.assign(event.detail, estimate());
  });
  form.addEventListener("lead:sent", event => {
    const submission = event.detail;
    if (!submission) return;
    track("service_inquiry_submit", {
      currency: submission.currency, market: submission.market,
      selected_services_count: submission.serviceCount,
      one_time_total: submission.oneTimeTotal, monthly_total: submission.monthlyTotal,
      ...(submission.packageId ? { package_id: submission.packageId } : {}),
    });
  });

  document.querySelectorAll("[data-config-only]").forEach(element => { element.hidden = false; });
  currencyControl.value = currency;
  applyLayout();
  render();
  track("services_page_view");
})();
