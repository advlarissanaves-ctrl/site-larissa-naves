(function () {
  var hamb = document.querySelector('.hamb');
  var menu = document.getElementById('menu');
  if (hamb && menu) {
    hamb.addEventListener('click', function () {
      var aberto = menu.classList.toggle('aberto');
      hamb.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
  }
  document.querySelectorAll('.sub > button').forEach(function (b) {
    b.addEventListener('click', function () {
      var s = b.parentElement;
      var aberto = s.classList.toggle('aberto');
      b.setAttribute('aria-expanded', aberto ? 'true' : 'false');
    });
  });
  var ano = document.getElementById('ano');
  if (ano) ano.textContent = new Date().getFullYear();
})();
