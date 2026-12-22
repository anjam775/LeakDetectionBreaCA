(function(){var b=document.querySelector('.menu-toggle'),n=document.getElementById('mainnav');
if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');});}})();
