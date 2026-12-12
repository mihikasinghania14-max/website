/* Fit the 1440px-wide design to the window: centred on wide screens,
   scaled down on laptops and tablets, reflowed on phones (see site.css). */
(function () {
  var W = 1440, PHONE = 760, d = document.documentElement;
  function fit() {
    var w = d.clientWidth || window.innerWidth;
    var phone = w < PHONE;
    d.classList.toggle('dc-phone', phone);
    d.style.setProperty('--dc-zoom', phone || w >= W ? 1 : Math.floor(w / W * 1000) / 1000);  // round down so the page never pokes 1px past the window
  }
  fit();
  window.addEventListener('resize', fit);
  document.addEventListener('DOMContentLoaded', fit);
})();
