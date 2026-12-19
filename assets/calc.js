// Kapori fiyat hesaplayıcı. Uygulamadaki lib/domain/pricing.dart ile aynı formül ve aynı yuvarlama.
(function () {
  var form = document.getElementById('calc');
  if (!form) return;
  var locale = form.getAttribute('data-locale') || 'en-US';

  // "12,5" ve "12.5" aynı kabul edilir; "1.234,50" ve "1,234.50" binlik ayırıcılı sayılır.
  function num(id) {
    var s = (document.getElementById(id).value || '').trim().replace(/[^0-9.,]/g, '');
    if (!s) return 0;
    var c = s.lastIndexOf(','), d = s.lastIndexOf('.');
    if (c > -1 && d > -1) {
      var dec = c > d ? ',' : '.', tho = c > d ? '.' : ',';
      s = s.split(tho).join('').replace(dec, '.');
    } else {
      s = s.replace(',', '.');
    }
    var n = parseFloat(s);
    return isFinite(n) && n > 0 ? n : 0;
  }

  function money(minor) {
    var cur = document.getElementById('cur').value;
    try {
      return new Intl.NumberFormat(locale, { style: 'currency', currency: cur }).format(minor / 100);
    } catch (e) {
      return (minor / 100).toFixed(2) + ' ' + cur;
    }
  }

  function set(id, minor) { document.getElementById(id).textContent = money(minor); }

  function update() {
    var ing = Math.round(num('ing') * 100), pack = Math.round(num('pack') * 100);
    var labor = Math.round(Math.round(num('rate') * 100) * num('hours'));
    var cost = ing + pack + labor;
    var over = Math.round(cost * num('over') / 100);
    var real = cost + over;
    var profit = Math.round(real * num('profit') / 100);
    set('o-labor', labor); set('o-cost', cost); set('o-over', over);
    set('o-real', real); set('o-profit', profit); set('o-price', real + profit);
  }

  form.addEventListener('input', update);
  form.addEventListener('change', update);
  update();
})();
