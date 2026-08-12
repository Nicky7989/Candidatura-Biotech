
document.addEventListener('DOMContentLoaded', function(){

  // ---- Mobile menu ----
  const burger = document.getElementById('burgerBtn');
  const mobileMenu = document.getElementById('mobileMenu');
  burger.addEventListener('click', function(){
    burger.classList.toggle('open');
    mobileMenu.classList.toggle('show');
  });
  mobileMenu.querySelectorAll('a').forEach(a=>{
    a.addEventListener('click', ()=>{
      burger.classList.remove('open');
      mobileMenu.classList.remove('show');
    });
  });

  // ---- Sticky nav shadow ----
  const nav = document.getElementById('siteNav');
  window.addEventListener('scroll', ()=>{
    nav.classList.toggle('scrolled', window.scrollY > 10);
  }, { passive:true });

  // ---- Active section highlight ----
  const sections = document.querySelectorAll('section[id]');
  const navAnchors = document.querySelectorAll('nav.links a, .mobile-menu a');
  const setActive = (id)=>{
    navAnchors.forEach(a=>{
      a.classList.toggle('active', a.dataset.section === id);
    });
  };
  const observer = new IntersectionObserver((entries)=>{
    entries.forEach(entry=>{
      if(entry.isIntersecting){
        setActive(entry.target.id);
      }
    });
  }, { rootMargin: '-40% 0px -50% 0px', threshold: 0 });
  sections.forEach(s=>observer.observe(s));

  // ---- Reveal on scroll ----
  const revealEls = document.querySelectorAll('.reveal, .reveal-stagger');
  const revealObserver = new IntersectionObserver((entries)=>{
    entries.forEach(entry=>{
      if(entry.isIntersecting){
        entry.target.classList.add('in');
        revealObserver.unobserve(entry.target);
      }
    });
  }, { threshold: 0.15 });
  revealEls.forEach(el=>revealObserver.observe(el));

  // ---- Accordion ----
  document.querySelectorAll('.prop-head').forEach(btn=>{
    btn.addEventListener('click', ()=>{
      const card = btn.closest('.prop-card');
      const body = card.querySelector('.prop-body');
      const isOpen = card.classList.contains('open');
      if(isOpen){
        card.classList.remove('open');
        body.style.maxHeight = null;
      } else {
        card.classList.add('open');
        body.style.maxHeight = body.scrollHeight + 'px';
      }
    });
  });
});
