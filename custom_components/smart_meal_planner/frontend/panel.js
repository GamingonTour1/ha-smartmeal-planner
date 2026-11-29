/*
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Lennox Matzerath (GamingonTour1)
*/

class SmartMealPlannerPanel extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: 'open' });
    this._hass = null;
    this._lastKey = '';
    this._modalRecipe = null;
    this._catalog = null;
    this._catalogType = 'all';
    this._catalogTitle = 'Rezepte';
    this._catalogLoading = false;
    this._catalogError = '';
    this._catalogQuery = '';
    this._catalogPage = 0;
    this._catalogRequest = 0;
    this._detailRequest = 0;
    this._busy = false;
    this._message = '';
    this._messageError = false;
    this.shadowRoot.addEventListener('keydown', event => {
      if (event.key === 'Escape') {
        if (this._modalRecipe) this._closeDetail();
        else if (this._catalog !== null) this._closeCatalog();
      }
    });
  }

  set hass(value) {
    this._hass = value;
    const entity = this._findEntity();
    const key = entity ? JSON.stringify(entity.attributes) : 'none';
    if (key !== this._lastKey) {
      this._lastKey = key;
      if ((this._catalog === null && !this._modalRecipe) || !entity) this.render();
      else this._updateStats(entity.attributes);
    }
  }

  set narrow(_) {}
  set panel(value) { this._panel = value; }

  connectedCallback() { this.render(); }

  _findEntity() {
    if (!this._hass) return null;
    return Object.values(this._hass.states).find(
      e => e.attributes?.integration === 'smart_meal_planner' && Array.isArray(e.attributes?.week?.days)
    );
  }

  _updateStats(attrs) {
    const counts = {all: attrs.recipe_count, builtin: attrs.builtin_count, themealdb: attrs.internet_count, imported: attrs.imported_count};
    for (const [source, count] of Object.entries(counts)) {
      const target = this.shadowRoot.querySelector(`.stat-card[data-catalog="${source}"] b`);
      if (target) target.textContent = String(count ?? 0);
    }
  }

  _week() {
    return this._findEntity()?.attributes?.week || {days: []};
  }

  async _call(service, data = {}) {
    const send = this._hass.callWS ? this._hass.callWS.bind(this._hass) : this._hass.connection.sendMessagePromise.bind(this._hass.connection);
    await send({type: 'call_service', domain: 'smart_meal_planner', service, service_data: data});
  }

  async _callResponse(service, data = {}) {
    const send = this._hass.callWS ? this._hass.callWS.bind(this._hass) : this._hass.connection.sendMessagePromise.bind(this._hass.connection);
    const result = await send({
      type: 'call_service',
      domain: 'smart_meal_planner',
      service,
      service_data: data,
      return_response: true,
    });
    const response = result?.response ?? result?.result?.response;
    if (!response || typeof response !== 'object') throw new Error('Home Assistant hat keine Rezeptdaten zurückgegeben.');
    return response;
  }

  _esc(value) {
    return String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  }

  _safeHttpUrl(value) {
    if (typeof value !== 'string' || !value.trim()) return null;
    try {
      const parsed = new URL(value.trim());
      if (parsed.protocol !== 'http:' && parsed.protocol !== 'https:') return null;
      return parsed.href;
    } catch (_) {
      return null;
    }
  }

  _fmtDate(raw) {
    try {
      return new Intl.DateTimeFormat('de-DE', {day:'2-digit', month:'2-digit'}).format(new Date(`${raw}T12:00:00`));
    } catch (_) {
      return this._esc(raw);
    }
  }

  _tagName(tag) {
    return ({fish:'Fisch', vegetarian:'Vegetarisch', meat:'Fleisch', pasta:'Nudeln', rice:'Reis', potatoes:'Kartoffeln'})[tag] || tag;
  }

  _recipeMeta(recipe) {
    const values = [];
    if (recipe.minutes) values.push(`${this._esc(recipe.minutes)} Min.`);
    if (recipe.servings) values.push(typeof recipe.servings === 'number' ? `${recipe.servings} Portionen` : this._esc(recipe.servings));
    if (recipe.source) values.push(this._esc(recipe.source));
    return values.join(' · ');
  }

  render() {
    if (!this.shadowRoot) return;
    const entity = this._findEntity();
    if (!entity) {
      this.shadowRoot.innerHTML = `${this._style()}<div class="page"><div class="empty"><h2>Smart Meal Planner</h2><p>Die Integration wird geladen oder ist noch nicht eingerichtet.</p></div></div>`;
      return;
    }

    const attrs = entity.attributes;
    const week = attrs.week;
    const days = week.days || [];
    const planned = days.filter(day => day.selected).length;
    const start = days[0]?.date || '';
    const end = days[6]?.date || '';

    this.shadowRoot.innerHTML = `${this._style()}
      <div class="page">
        <header>
          <div>
            <div class="eyebrow">SMART MEAL PLANNER · v1.1.8</div>
            <h1>Essensplan</h1>
            <p>${this._fmtDate(start)} – ${this._fmtDate(end)} · ${planned}/7 Tage geplant</p>
          </div>
          <div class="actions">
            <button class="secondary" data-action="catalog" data-catalog="all">Rezeptverwaltung</button>
            <button class="secondary" data-action="import">＋ Rezept importieren</button>
            ${attrs.internet_enabled ? '<button class="secondary" data-action="sync">☁ Online-Katalog synchronisieren</button>' : ''}
            <button class="secondary" data-action="settings">⚙ Einstellungen</button>
            <button class="primary" data-action="generate-week">↻ Woche vorschlagen</button>
          </div>
        </header>

        <div class="stats">
          <button type="button" class="stat-card" data-action="catalog" data-catalog="all"><b>${this._esc(attrs.recipe_count ?? 0)}</b><span>Rezepte insgesamt</span><small>Rezepte öffnen ›</small></button>
          <button type="button" class="stat-card" data-action="catalog" data-catalog="builtin"><b>${this._esc(attrs.builtin_count ?? 0)}</b><span>lokaler Grundkatalog</span><small>Rezepte öffnen ›</small></button>
          <button type="button" class="stat-card" data-action="catalog" data-catalog="themealdb"><b>${this._esc(attrs.internet_count ?? 0)}</b><span>Online-Katalog</span><small>Rezepte öffnen ›</small></button>
          <button type="button" class="stat-card" data-action="catalog" data-catalog="imported"><b>${this._esc(attrs.imported_count ?? 0)}</b><span>eigene Importe</span><small>Rezepte öffnen ›</small></button>
        </div>

        ${this._message ? `<div class="notice" role="${this._messageError ? 'alert' : 'status'}">${this._esc(this._message)}</div>` : ''}
        ${this._catalog !== null ? this._catalogView() : `<main class="week">${days.map((day, index) => this._dayCard(day, index)).join('')}</main>`}
      </div>
      ${this._modalRecipe ? this._recipeModal(this._modalRecipe, attrs.household_size) : ''}`;

    this._bindActions(this.shadowRoot);
    const search = this.shadowRoot.querySelector('[data-catalog-search]');
    if (search) search.addEventListener('input', event => {
      this._catalogQuery = event.target.value;
      this._catalogPage = 0;
      this._renderCatalogRows();
    });
  }

  _dayCard(day, index) {
    const selected = day.selected;
    const suggestions = day.suggestions || [];
    return `<section class="day ${selected ? 'planned' : ''}">
      <div class="dayhead">
        <div><h2>${this._esc(day.name)}</h2><span>${this._fmtDate(day.date)}</span></div>
        <button class="icon" title="${day.locked ? 'Entsperren' : 'Sperren'}" data-action="lock" data-day="${index}" data-locked="${day.locked ? 'false' : 'true'}">${day.locked ? '🔒' : '🔓'}</button>
      </div>
      ${selected ? this._selected(selected, day, index) : this._suggestions(suggestions, index)}
      <div class="dayactions">
        <button data-action="generate-day" data-day="${index}">↻ Andere Vorschläge</button>
        <button data-action="manual" data-day="${index}">✎ Freitext</button>
        ${selected ? `<button data-action="clear" data-day="${index}">× Leeren</button>` : ''}
      </div>
    </section>`;
  }

  _selected(recipe, day, index) {
    const tags = (recipe.tags || []).map(tag => `<span class="tag">${this._esc(this._tagName(tag))}</span>`).join('');
    const hasRecipe = (recipe.ingredients?.length || recipe.instructions?.length || this._safeHttpUrl(recipe.url)) && !day.manual;
    return `<div class="selected">
      <div class="check">✓</div>
      <div class="selectedbody">
        <small>GEWÄHLT${day.manual ? ' · FREITEXT' : ''}</small>
        <h3>${this._esc(recipe.name)}</h3>
        <div class="meta">${this._recipeMeta(recipe)}</div>
        <div class="tags">${tags}</div>
        ${hasRecipe ? `<button class="recipe-button" data-action="detail-selected" data-day="${index}">Rezept ansehen</button>` : ''}
      </div>
    </div>`;
  }

  _suggestions(items, dayIndex) {
    if (!items.length) {
      return `<div class="nosuggestions"><p>Noch keine Vorschläge.</p><span>Erzeuge drei passende Ideen für diesen Tag.</span></div>`;
    }
    return `<div class="suggestions">${items.map((recipe, index) => {
      const kind = index === 2 ? '✨ Besonders' : index === 0 ? '🏠 Einfach' : '🍽 Alternative';
      const imageUrl = this._safeHttpUrl(recipe.image);
      return `<article class="suggestion">
        ${imageUrl ? `<img src="${this._esc(imageUrl)}" loading="lazy" referrerpolicy="no-referrer" alt="">` : ''}
        <div class="suggestionbody">
          <small>${kind}</small>
          <h3>${this._esc(recipe.name)}</h3>
          <div class="meta">${this._recipeMeta(recipe)}</div>
          <div class="suggestion-actions">
            <button data-action="detail-suggestion" data-day="${dayIndex}" data-suggestion="${index}">Rezept</button>
            <button class="choose" data-action="select" data-day="${dayIndex}" data-suggestion="${index}">Auswählen</button>
          </div>
        </div>
      </article>`;
    }).join('')}</div>`;
  }

  _bindActions(root) {
    root.querySelectorAll('[data-action]').forEach(element => {
      element.addEventListener('click', event => {
        if (element.classList.contains('modal-backdrop') && event.target !== element) return;
        event.stopPropagation();
        if (this._busy && !['close-detail', 'close-catalog'].includes(element.dataset.action)) return;
        void this._handle(element);
      });
    });
  }

  _setMessage(message = '', error = false) {
    this._message = message;
    this._messageError = error;
  }

  async _openCatalog(type, preserve = false) {
    const titles = {all: 'Alle Rezepte', builtin: 'Lokaler Grundkatalog', themealdb: 'Online-Katalog', imported: 'Eigene Importe'};
    const request = ++this._catalogRequest;
    ++this._detailRequest;
    this._modalRecipe = null;
    this._catalogType = Object.hasOwn(titles, type) ? type : 'all';
    this._catalogTitle = titles[this._catalogType];
    if (!preserve) {
      this._catalogQuery = '';
      this._catalogPage = 0;
      this._setMessage();
    }
    this._catalogLoading = true;
    this._catalogError = '';
    this._catalog = [];
    this.render();
    try {
      const response = await this._callResponse('list_recipes', {source_type: this._catalogType});
      if (request !== this._catalogRequest) return;
      if (!Array.isArray(response.recipes)) throw new Error('Ungültige Katalogantwort.');
      this._catalog = response.recipes;
    } catch (err) {
      if (request !== this._catalogRequest) return;
      this._catalogError = `Rezepte konnten nicht geladen werden: ${err?.message || err}`;
    } finally {
      if (request === this._catalogRequest) {
        this._catalogLoading = false;
        this.render();
      }
    }
  }

  async _refreshCatalog() {
    if (this._catalog !== null) await this._openCatalog(this._catalogType, true);
  }

  _closeCatalog() {
    ++this._catalogRequest;
    ++this._detailRequest;
    this._catalog = null;
    this._modalRecipe = null;
    this._catalogLoading = false;
    this._setMessage();
    this.render();
  }

  _closeDetail() {
    ++this._detailRequest;
    this._modalRecipe = null;
    this.render();
  }

  _catalogView() {
    const tabs = {all: 'Alle', builtin: 'Grundkatalog', themealdb: 'Online-Katalog', imported: 'Eigene Importe'};
    return `<section class="catalog-view" aria-label="Rezeptverwaltung">
      <div class="catalog-heading"><div><div class="eyebrow">REZEPTVERWALTUNG</div><h2>${this._esc(this._catalogTitle)}</h2></div><div class="actions"><button data-action="catalog-retry">Aktualisieren</button><button data-action="close-catalog">← Zum Essensplan</button></div></div>
      <nav class="catalog-tabs" aria-label="Katalogbereich">${Object.entries(tabs).map(([type, label]) => `<button type="button" data-action="catalog" data-catalog="${type}" aria-pressed="${this._catalogType === type}">${label}</button>`).join('')}</nav>
      <p class="description">Eigene Importe können dauerhaft gelöscht werden. Rezepte aus dem Grund- und Online-Katalog können für künftige Vorschläge gesperrt und wieder freigegeben werden. Online-Rezepte können zusätzlich dauerhaft gelöscht werden.</p>
      <label class="search-label" for="catalog-search">Rezepte durchsuchen</label>
      <input id="catalog-search" class="catalog-search" type="search" placeholder="Name, Kategorie oder Quelle" data-catalog-search value="${this._esc(this._catalogQuery)}">
      <div data-catalog-results>${this._catalogRows()}</div>
    </section>`;
  }

  _catalogRows() {
    if (this._catalogLoading) return '<div class="catalog-empty" role="status">Rezepte werden geladen …</div>';
    if (this._catalogError) return `<div class="catalog-empty" role="alert">${this._esc(this._catalogError)} <button data-action="catalog-retry">Erneut versuchen</button></div>`;
    const query = this._catalogQuery.trim().toLocaleLowerCase('de-DE');
    const filtered = (this._catalog || []).filter(recipe => {
      const tags = (recipe.tags || []).map(tag => this._tagName(tag)).join(' ');
      return `${recipe.name || ''} ${recipe.source || ''} ${tags}`.toLocaleLowerCase('de-DE').includes(query);
    });
    const pageSize = 40;
    const pages = Math.max(1, Math.ceil(filtered.length / pageSize));
    this._catalogPage = Math.max(0, Math.min(this._catalogPage, pages - 1));
    const rows = filtered.slice(this._catalogPage * pageSize, (this._catalogPage + 1) * pageSize).map(recipe => {
      const imageUrl = this._safeHttpUrl(recipe.image);
      const tags = (recipe.tags || []).map(tag => this._tagName(tag)).join(' · ');
      const blocked = Boolean(recipe.blocked);
      const id = this._esc(recipe.id);
      const sourceType = recipe.source_type;
      const canDelete = recipe.deletable && (sourceType === 'imported' || sourceType === 'themealdb');
      return `<article class="catalog-row">
        ${imageUrl ? `<img src="${this._esc(imageUrl)}" loading="lazy" referrerpolicy="no-referrer" alt="">` : '<div class="catalog-placeholder">🍽</div>'}
        <div class="catalog-main"><h3>${this._esc(recipe.name)}</h3>
          <div class="meta">${recipe.minutes ? `${this._esc(recipe.minutes)} Min. · ` : ''}${this._esc([recipe.source, tags].filter(Boolean).join(' · '))}</div>
          ${blocked ? '<span class="blocked-badge">Nicht mehr vorschlagen</span>' : ''}
        </div>
        <div class="catalog-actions">
          <button data-action="catalog-detail" data-recipe-id="${id}">Rezept ansehen</button>
          ${sourceType !== 'imported' ? `<button class="${blocked ? '' : 'danger'}" data-action="catalog-toggle-block" data-recipe-id="${id}" data-blocked="${blocked}">${blocked ? 'Wieder vorschlagen' : 'Nicht mehr vorschlagen'}</button>` : ''}
          ${canDelete ? `<button class="danger" data-action="catalog-delete" data-recipe-id="${id}" data-recipe-name="${this._esc(recipe.name)}">Rezept löschen</button>` : ''}
        </div>
      </article>`;
    }).join('');
    return `<div class="catalog-summary" role="status">${filtered.length} ${filtered.length === 1 ? 'Rezept' : 'Rezepte'} · Seite ${this._catalogPage + 1} von ${pages}</div><div class="catalog-list">${rows || '<div class="catalog-empty">Keine passenden Rezepte vorhanden.</div>'}</div>
      ${pages > 1 ? `<div class="pagination"><button data-action="catalog-prev" ${this._catalogPage === 0 ? 'disabled' : ''}>← Zurück</button><button data-action="catalog-next" ${this._catalogPage === pages - 1 ? 'disabled' : ''}>Weiter →</button></div>` : ''}`;
  }

  _renderCatalogRows() {
    const results = this.shadowRoot.querySelector('[data-catalog-results]');
    if (!results) return;
    results.innerHTML = this._catalogRows();
    this._bindActions(results);
  }

  _recipeModal(recipe, householdSize) {
    const tags = (recipe.tags || []).map(tag => `<span class="tag">${this._esc(this._tagName(tag))}</span>`).join('');
    const ingredients = (recipe.ingredients || []).map(item => `<li>${this._esc(item)}</li>`).join('');
    const instructions = (recipe.instructions || []).map((step, index) => `<li><span>${index + 1}</span><p>${this._esc(step)}</p></li>`).join('');
    const sourceUrl = this._safeHttpUrl(recipe.url);
    const youtubeUrl = this._safeHttpUrl(recipe.youtube);
    const imageUrl = this._safeHttpUrl(recipe.image);
    const sourceButtons = [
      sourceUrl ? `<button class="secondary" data-action="open-url" data-url="${this._esc(sourceUrl)}">Originalquelle ↗</button>` : '',
      youtubeUrl ? `<button class="secondary" data-action="open-url" data-url="${this._esc(youtubeUrl)}">Video ↗</button>` : ''
    ].join('');
    const servingNote = recipe.servings
      ? `<span>${typeof recipe.servings === 'number' ? `${recipe.servings} Portionen` : this._esc(recipe.servings)}</span>`
      : '<span>Portionszahl nicht angegeben</span>';

    return `<div class="modal-backdrop" data-action="close-detail">
      <section class="modal" role="dialog" aria-modal="true" aria-label="Rezeptdetails" data-modal="stop">
        <button class="modal-close" data-action="close-detail" aria-label="Schließen">×</button>
        ${imageUrl ? `<img class="hero" src="${this._esc(imageUrl)}" referrerpolicy="no-referrer" alt="">` : ''}
        <div class="modal-content">
          ${this._message ? `<div class="notice" role="${this._messageError ? 'alert' : 'status'}">${this._esc(this._message)}</div>` : ''}
          <div class="eyebrow">${this._esc(recipe.source || 'REZEPT')}</div>
          <h2>${this._esc(recipe.name)}</h2>
          ${recipe.description ? `<p class="description">${this._esc(recipe.description)}</p>` : ''}
          <div class="recipe-meta"><span>${this._esc(recipe.minutes || 45)} Min.</span>${servingNote}</div>
          <div class="tags">${tags}</div>

          ${ingredients ? `<div class="recipe-section"><h3>Zutaten</h3><ul class="ingredients">${ingredients}</ul></div>` : ''}
          ${instructions ? `<div class="recipe-section"><h3>Zubereitung</h3><ol class="instructions">${instructions}</ol></div>` : '<div class="recipe-section"><p>Für dieses Rezept sind keine Zubereitungsschritte hinterlegt.</p></div>'}

          <div class="modal-actions">
            ${sourceButtons}
            ${recipe.id ? `<button data-action="rate" data-rating="2">♥ Mag ich</button><button data-action="rate" data-rating="-1">Nicht so meins</button>${recipe.blocked ? '<button data-action="unblock">Wieder vorschlagen</button>' : '<button class="danger" data-action="block">Nicht mehr vorschlagen</button>'}${recipe.deletable ? '<button class="danger" data-action="delete-recipe">Rezept löschen</button>' : ''}` : ''}
          </div>
        </div>
      </section>
    </div>`;
  }

  _selectedRecipe(dayIndex) {
    return this._week().days?.[dayIndex]?.selected || null;
  }

  _suggestedRecipe(dayIndex, suggestionIndex) {
    return this._week().days?.[dayIndex]?.suggestions?.[suggestionIndex] || null;
  }

  async _handle(element) {
    const action = element.dataset.action;
    const day = Number(element.dataset.day);
    try {
      if (action === 'generate-week') await this._call('generate_week');
      if (action === 'generate-day') await this._call('generate_day', {day_index: day});
      if (action === 'select') await this._call('select_suggestion', {day_index: day, suggestion_index: Number(element.dataset.suggestion)});
      if (action === 'clear') await this._call('clear_day', {day_index: day});
      if (action === 'lock') await this._call('set_day_lock', {day_index: day, locked: element.dataset.locked === 'true'});
      if (action === 'manual') {
        const text = window.prompt('Essen für diesen Tag:');
        if (text?.trim()) await this._call('set_manual_meal', {day_index: day, text: text.trim()});
      }
      if (action === 'import') {
        const url = window.prompt('URL einer Rezeptseite:');
        if (url?.trim()) {
          await this._call('import_recipe_url', {url: url.trim()});
          this._setMessage('Das Rezept wurde importiert.');
          if (this._catalog !== null) await this._refreshCatalog();
          this.render();
        }
      }
      if (action === 'sync') {
        await this._call('refresh_internet');
        this._setMessage('Der Online-Katalog wurde synchronisiert.');
        if (this._catalog !== null) await this._refreshCatalog();
        this.render();
      }
      if (action === 'settings') window.location.href = '/config/integrations/integration/smart_meal_planner';
      if (action === 'catalog') await this._openCatalog(element.dataset.catalog || 'all');
      if (action === 'close-catalog') this._closeCatalog();
      if (action === 'catalog-retry') await this._refreshCatalog();
      if (action === 'catalog-next' || action === 'catalog-prev') {
        this._catalogPage += action === 'catalog-next' ? 1 : -1;
        this._renderCatalogRows();
      }
      if (action === 'catalog-detail') {
        const request = ++this._detailRequest;
        const response = await this._callResponse('get_recipe', {recipe_id: element.dataset.recipeId});
        if (request !== this._detailRequest || this._catalog === null) return;
        if (!response.recipe) throw new Error('Rezept nicht gefunden.');
        this._modalRecipe = response.recipe;
        this.render();
      }
      if (action === 'catalog-toggle-block') {
        const blocked = element.dataset.blocked === 'true';
        await this._catalogMutation(blocked ? 'unblock_recipe' : 'block_recipe', element.dataset.recipeId,
          blocked ? 'Rezept wurde wieder zugelassen.' : 'Rezept wird nicht mehr vorgeschlagen.');
      }
      if (action === 'catalog-delete') {
        await this._deleteRecipe(element.dataset.recipeId, element.dataset.recipeName);
      }
      if (action === 'open-url') {
        const url = this._safeHttpUrl(element.dataset.url);
        if (!url) throw new Error('Unsichere oder ungültige URL.');
        const opened = window.open(url, '_blank', 'noopener,noreferrer');
        if (opened) opened.opener = null;
      }
      if (action === 'detail-selected') {
        this._modalRecipe = this._selectedRecipe(day);
        this.render();
      }
      if (action === 'detail-suggestion') {
        this._modalRecipe = this._suggestedRecipe(day, Number(element.dataset.suggestion));
        this.render();
      }
      if (action === 'close-detail') this._closeDetail();
      if (action === 'rate' && this._modalRecipe?.id) {
        await this._call('rate_recipe', {recipe_id: this._modalRecipe.id, rating: Number(element.dataset.rating)});
        this._setMessage('Bewertung gespeichert.');
        this.render();
      }
      if (action === 'block' && this._modalRecipe?.id && window.confirm('Dieses Rezept künftig nicht mehr vorschlagen?')) {
        await this._catalogMutation('block_recipe', this._modalRecipe.id, 'Rezept wird nicht mehr vorgeschlagen.');
      }
      if (action === 'unblock' && this._modalRecipe?.id) {
        await this._catalogMutation('unblock_recipe', this._modalRecipe.id, 'Rezept wurde wieder zugelassen.');
      }
      if (action === 'delete-recipe' && this._modalRecipe?.id && this._modalRecipe?.deletable) {
        await this._deleteRecipe(this._modalRecipe.id, this._modalRecipe.name);
      }
    } catch (err) {
      this._setMessage(`Aktion fehlgeschlagen: ${err?.message || err}`, true);
      this.render();
    }
  }

  async _catalogMutation(service, recipeId, success) {
    if (this._busy) return;
    this._busy = true;
    const detail = this._modalRecipe;
    try {
      await this._call(service, {recipe_id: recipeId});
      this._setMessage(success);
      if (service === 'delete_recipe') this._modalRecipe = null;
      else if (detail && this._modalRecipe === detail) {
        detail.blocked = service === 'block_recipe';
      }
      if (this._catalog !== null) await this._refreshCatalog();
      this.render();
    } finally {
      this._busy = false;
    }
  }

  async _deleteRecipe(id, name) {
    if (!id || !window.confirm(`„${name || 'Dieses Rezept'}“ dauerhaft löschen? Es wird auch aus bestehenden Essensplänen entfernt.`)) return;
    await this._catalogMutation('delete_recipe', id, 'Rezept wurde dauerhaft gelöscht.');
  }

  _style() {
    return `<style>
      :host{display:block;background:var(--primary-background-color);min-height:100%;color:var(--primary-text-color);font-family:var(--paper-font-body1_-_font-family,Roboto,Arial,sans-serif)}
      *{box-sizing:border-box}.page{max-width:1680px;margin:auto;padding:28px}header{display:flex;justify-content:space-between;gap:24px;align-items:flex-end;margin-bottom:22px}.eyebrow{font-size:11px;letter-spacing:.18em;font-weight:700;opacity:.55}h1{font-size:36px;margin:4px 0}header p{margin:0;opacity:.65}.actions{display:flex;gap:10px;flex-wrap:wrap}button{border:0;border-radius:12px;padding:10px 13px;background:var(--secondary-background-color);color:var(--primary-text-color);cursor:pointer;font-weight:600}button:hover{filter:brightness(1.06)}button.primary,.choose{background:var(--primary-color);color:var(--text-primary-color,#fff)}button.secondary{border:1px solid var(--divider-color)}button.danger{color:var(--error-color);border:1px solid color-mix(in srgb,var(--error-color) 35%,transparent)}
      .stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:18px}.stat-card{appearance:none;width:100%;background:var(--card-background-color);border:1px solid var(--divider-color);border-radius:16px;padding:16px 18px;display:flex;flex-direction:column;align-items:flex-start;text-align:left;cursor:pointer;transition:transform .12s ease,border-color .12s ease}.stat-card:hover{transform:translateY(-1px);border-color:var(--primary-color)}.stat-card b{font-size:20px}.stat-card span{font-size:12px;opacity:.65;margin-top:3px}.stat-card small{font-size:10px;color:var(--primary-color);margin-top:7px;text-transform:uppercase;letter-spacing:.08em}
      .week{display:grid;grid-template-columns:repeat(7,minmax(230px,1fr));gap:12px;overflow-x:auto;padding-bottom:12px}.day{min-width:230px;background:var(--card-background-color);border:1px solid var(--divider-color);border-radius:18px;padding:14px;display:flex;flex-direction:column;min-height:440px}.day.planned{border-color:color-mix(in srgb,var(--primary-color) 45%,var(--divider-color))}.dayhead{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}.dayhead h2{font-size:18px;margin:0}.dayhead span{font-size:12px;opacity:.55}.icon{padding:8px;background:transparent}
      .suggestions{display:flex;flex-direction:column;gap:9px}.suggestion{border:1px solid var(--divider-color);border-radius:14px;overflow:hidden;background:var(--primary-background-color)}.suggestion img{width:100%;height:92px;object-fit:cover}.suggestionbody{padding:10px}.suggestion small,.selected small{font-size:10px;font-weight:700;letter-spacing:.08em;opacity:.55}.suggestion h3,.selected h3{font-size:14px;line-height:1.25;margin:4px 0}.meta{font-size:11px;opacity:.6}.suggestion-actions{display:grid;grid-template-columns:1fr 1.25fr;gap:6px;margin-top:9px}.suggestion-actions button{padding:7px}
      .selected{display:flex;gap:12px;padding:16px 8px;flex:1}.check{width:32px;height:32px;flex:0 0 32px;border-radius:50%;display:grid;place-items:center;background:var(--primary-color);color:white;font-weight:800}.selectedbody{min-width:0}.selected h3{font-size:18px}.tags{display:flex;gap:5px;flex-wrap:wrap;margin-top:12px}.tag{font-size:10px;padding:4px 7px;border-radius:999px;background:var(--secondary-background-color)}.recipe-button{margin-top:14px;color:var(--primary-color);border:1px solid var(--divider-color);background:transparent}.nosuggestions{margin:auto 4px;text-align:center;opacity:.7}.nosuggestions p{font-weight:700;margin-bottom:4px}.nosuggestions span{font-size:12px}.dayactions{margin-top:auto;padding-top:12px;display:flex;flex-wrap:wrap;gap:6px;border-top:1px solid var(--divider-color)}.dayactions button{font-size:11px;padding:8px}.empty{max-width:600px;margin:80px auto;background:var(--card-background-color);padding:28px;border-radius:18px}
      .modal-backdrop{position:fixed;inset:0;z-index:9999;background:rgba(0,0,0,.58);display:grid;place-items:center;padding:24px;overflow:auto}.modal{width:min(820px,100%);max-height:calc(100vh - 48px);overflow:auto;background:var(--card-background-color);border:1px solid var(--divider-color);border-radius:22px;position:relative;box-shadow:0 24px 70px rgba(0,0,0,.35)}.modal-close{position:absolute;right:14px;top:14px;z-index:2;width:38px;height:38px;padding:0;border-radius:50%;font-size:24px;background:rgba(0,0,0,.58);color:white}.hero{width:100%;height:260px;object-fit:cover}.modal-content{padding:26px}.modal-content h2{font-size:28px;margin:6px 0}.description{opacity:.75;line-height:1.55}.recipe-meta{display:flex;gap:14px;flex-wrap:wrap;font-size:13px;opacity:.65;margin:8px 0}.recipe-section{margin-top:26px}.recipe-section h3{margin:0 0 12px;font-size:18px}.ingredients{padding-left:20px;columns:2;column-gap:36px}.ingredients li{break-inside:avoid;margin:0 0 7px}.instructions{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:12px}.instructions li{display:grid;grid-template-columns:30px 1fr;gap:10px;align-items:start}.instructions li>span{width:30px;height:30px;border-radius:50%;background:var(--secondary-background-color);display:grid;place-items:center;font-weight:700}.instructions p{margin:4px 0 0;line-height:1.55;white-space:pre-line}.modal-actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:28px;padding-top:18px;border-top:1px solid var(--divider-color)}
      button:focus-visible{outline:2px solid var(--primary-color);outline-offset:3px}button:disabled{opacity:.45;cursor:default}.catalog-view{background:var(--card-background-color);border:1px solid var(--divider-color);border-radius:16px;padding:20px}.catalog-heading{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}.catalog-heading h2{margin:6px 0}.catalog-tabs{display:flex;gap:8px;flex-wrap:wrap;margin:16px 0}.catalog-tabs button[aria-pressed=true]{background:var(--primary-color);color:var(--text-primary-color,#fff)}.notice{margin:12px 0;padding:12px;border:1px solid var(--divider-color);border-radius:8px}.notice[role=alert]{color:var(--error-color)}.pagination{display:flex;gap:12px;justify-content:flex-end;margin-top:16px}.catalog-summary{margin:0 0 12px}.search-label{display:block;font-weight:600}.catalog-backdrop{z-index:9998}.catalog-modal{width:min(1050px,100%)}.catalog-search{width:100%;margin:14px 0 18px;padding:12px 14px;border:1px solid var(--divider-color);border-radius:12px;background:var(--primary-background-color);color:var(--primary-text-color);font:inherit}.catalog-list{display:flex;flex-direction:column;gap:8px}.catalog-row{display:grid;grid-template-columns:64px minmax(0,1fr) auto;gap:12px;align-items:center;padding:10px;border:1px solid var(--divider-color);border-radius:14px;background:var(--primary-background-color)}.catalog-row[hidden]{display:none}.catalog-row img,.catalog-placeholder{width:64px;height:64px;border-radius:10px;object-fit:cover}.catalog-placeholder{display:grid;place-items:center;background:var(--secondary-background-color);font-size:24px}.catalog-main h3{margin:0 0 4px;font-size:15px}.catalog-actions{display:flex;gap:6px;flex-wrap:wrap;justify-content:flex-end}.catalog-actions button{font-size:11px;padding:8px 9px}.blocked-badge{display:inline-block;margin-top:6px;padding:3px 7px;border-radius:999px;background:var(--secondary-background-color);color:var(--error-color);font-size:10px;font-weight:700}.catalog-empty{padding:32px;text-align:center;opacity:.65}
      @media(max-width:1100px){.stats{grid-template-columns:repeat(2,minmax(0,1fr))}}
      @media(max-width:900px){.page{padding:16px}header{align-items:flex-start;flex-direction:column}h1{font-size:30px}.stats{grid-template-columns:1fr 1fr}.week{grid-template-columns:1fr;overflow:visible}.day{min-height:0;min-width:0}.actions{width:100%}.actions button{flex:1}.suggestion{display:grid;grid-template-columns:90px 1fr}.suggestion img{height:100%;min-height:105px}.dayactions{margin-top:14px}.modal-backdrop{padding:10px}.modal{max-height:calc(100vh - 20px)}.hero{height:190px}.modal-content{padding:20px}.ingredients{columns:1}.catalog-row{grid-template-columns:52px 1fr}.catalog-row img,.catalog-placeholder{width:52px;height:52px}.catalog-actions{grid-column:1/-1;justify-content:flex-start}}
      @media(max-width:520px){.stats{grid-template-columns:1fr}.suggestion{grid-template-columns:1fr}.suggestion img{height:150px}.modal-content h2{font-size:23px}}
    </style>`;
  }
}

if (!customElements.get('smart-meal-planner-panel-v1-1-8')) {
  customElements.define('smart-meal-planner-panel-v1-1-8', SmartMealPlannerPanel);
}
