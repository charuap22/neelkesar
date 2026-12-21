(() => {
  if (customElements.get('kl-free-shipping-bar')) return;

  const CART_URL_PATTERN = /\/cart\/(add|change|update|clear)(\.js)?(\?|$)/;

  // Tell every bar on the page when the cart may have changed. Wrapping
  // fetch means the bar works with Horizon's cart drawer and with any app
  // that adds to cart, without depending on a theme's event names.
  if (!window.__klCartFetchWrapped) {
    window.__klCartFetchWrapped = true;
    const originalFetch = window.fetch;
    window.fetch = function (...args) {
      const result = originalFetch.apply(this, args);
      try {
        const url = typeof args[0] === 'string' ? args[0] : args[0]?.url || '';
        if (CART_URL_PATTERN.test(url)) {
          result.then(() => document.dispatchEvent(new CustomEvent('kl:cart-changed'))).catch(() => {});
        }
      } catch (e) {}
      return result;
    };
  }

  class KlFreeShippingBar extends HTMLElement {
    connectedCallback() {
      this.onChange = () => this.refresh();
      document.addEventListener('kl:cart-changed', this.onChange);
      // Theme events, for themes that announce cart changes themselves.
      document.addEventListener('cart:update', this.onChange);
      document.addEventListener('cart:updated', this.onChange);
    }

    disconnectedCallback() {
      document.removeEventListener('kl:cart-changed', this.onChange);
      document.removeEventListener('cart:update', this.onChange);
      document.removeEventListener('cart:updated', this.onChange);
    }

    async refresh() {
      try {
        const response = await fetch(`${window.Shopify?.routes?.root || '/'}cart.js`, {
          headers: { Accept: 'application/json' },
        });
        const cart = await response.json();
        this.render(cart.total_price);
      } catch (e) {}
    }

    formatMoney(subunits) {
      const currency = this.dataset.currency || 'INR';
      const amount = subunits / 100;
      return new Intl.NumberFormat(currency === 'INR' ? 'en-IN' : undefined, {
        style: 'currency',
        currency,
        maximumFractionDigits: Number.isInteger(amount) ? 0 : 2,
      }).format(amount);
    }

    render(total) {
      const threshold = Number(this.dataset.threshold);
      const remaining = Math.max(threshold - total, 0);
      const percent = Math.min(Math.floor((total * 100) / threshold), 100);
      const wasComplete = this.classList.contains('is-complete');
      const text = this.querySelector('.kl-fsb__text');

      if (remaining === 0) {
        text.textContent = this.dataset.textDone;
      } else {
        const strong = document.createElement('strong');
        strong.textContent = this.formatMoney(remaining);
        const [before, after = ''] = this.dataset.textAway.split('[amount]');
        text.replaceChildren(before, strong, after);
      }

      this.querySelector('.kl-fsb__fill').style.setProperty('--kl-fsb-progress', `${percent}%`);
      this.querySelector('.kl-fsb__track').setAttribute('aria-valuenow', String(percent));
      this.classList.toggle('is-complete', remaining === 0);

      if (remaining === 0 && !wasComplete) {
        this.classList.remove('just-completed');
        void this.offsetWidth;
        this.classList.add('just-completed');
      }
    }
  }

  customElements.define('kl-free-shipping-bar', KlFreeShippingBar);
})();
