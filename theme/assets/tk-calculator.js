// Calculadora de cuotas de Tesky. cuota(P, i, n) = P·i / (1 − (1+i)^−n); con i = 0 → P/n. Redondea hacia arriba a $100.
export function tkCuota(precio, inicialPct, tasaMensualPct, n) {
  const P = precio * (1 - (Number(inicialPct) || 0) / 100);
  const i = (Number(tasaMensualPct) || 0) / 100;
  if (!n || n <= 0 || !(P > 0)) return 0;
  const raw = i === 0 ? P / n : (P * i) / (1 - Math.pow(1 + i, -n));
  return Math.ceil(raw / 100) * 100;
}
const fmt = (pesos) => '$' + Math.round(pesos).toLocaleString('es-CO');
if (typeof window !== 'undefined' && window.customElements && !customElements.get('tk-calculator')) {
  customElements.define('tk-calculator', class extends HTMLElement {
    connectedCallback() {
      this.variants = Object.fromEntries((this.dataset.variants || '').split(',').filter(Boolean).map((s) => s.split(':')));
      this.price = Number(this.dataset.price) / 100;
      this.plans = [...this.querySelectorAll('[data-plan]')];
      this.plans.forEach((b) => b.addEventListener('click', () => this.pick(b)));
      this.onChange = () => {
        const id = document.querySelector('form[action*="/cart/add"] [name="id"]');
        if (id && this.variants[id.value]) { this.price = Number(this.variants[id.value]) / 100; this.render(); }
      };
      document.addEventListener('change', this.onChange);
      if (this.plans[0]) this.pick(this.plans[0]);
    }
    disconnectedCallback() { document.removeEventListener('change', this.onChange); }
    pick(btn) {
      this.plan = btn;
      this.plans.forEach((b) => b.setAttribute('aria-pressed', String(b === btn)));
      const row = this.querySelector('[data-terms-row]');
      row.textContent = '';
      const terms = (btn.dataset.terms || '').split(',').map((t) => parseInt(t, 10)).filter((t) => t > 0);
      terms.forEach((t, idx) => {
        const b = document.createElement('button');
        b.type = 'button'; b.className = 'tk-calc__pill'; b.textContent = t; b.dataset.term = t;
        b.setAttribute('aria-label', t + ' cuotas');
        b.addEventListener('click', () => { this.n = t; this.render(); });
        row.appendChild(b);
        if (idx === terms.length - 1) this.n = t;
      });
      this.render();
    }
    render() {
      if (!this.plan || !this.n) return;
      this.querySelectorAll('[data-term]').forEach((b) => b.setAttribute('aria-pressed', String(Number(b.dataset.term) === this.n)));
      const down = Number(this.plan.dataset.down) || 0;
      const c = tkCuota(this.price, down, this.plan.dataset.rate, this.n);
      this.querySelector('[data-n]').textContent = this.n + ' cuotas de';
      this.querySelector('[data-amount]').textContent = c > 0 ? fmt(c) : '';
      this.querySelector('[data-down-out]').textContent = down > 0 ? 'Cuota inicial: ' + fmt(this.price * down / 100) : '';
    }
  });
}
