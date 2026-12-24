// The preview links still open the files when dialogs or JavaScript are unavailable.
const gallery = document.querySelector('#gallery');
if (gallery.showModal) {
  const links = [...document.querySelectorAll('.preview-shot')];
  const frame = gallery.querySelector('.photo-frame');
  const photo = frame.querySelector('img');
  const title = gallery.querySelector('#gallery-title');
  const fit = gallery.querySelector('#fit');
  const smaller = gallery.querySelector('#smaller');
  const larger = gallery.querySelector('#larger');
  let current = 0;
  let scale = 1;
  let opener;
  let gesture;
  let dragged = false;

  function zoom(next, point) {
    const source = links[current].querySelector('img');
    // Keep the chosen point under the cursor, or the center in view for keyboard zoom.
    const bounds = frame.getBoundingClientRect();
    const before = photo.getBoundingClientRect();
    const x = point ? point.clientX - bounds.left : frame.clientWidth / 2;
    const y = point ? point.clientY - bounds.top : frame.clientHeight / 2;
    const fx = (bounds.left + x - before.left) / before.width;
    const fy = (bounds.top + y - before.top) / before.height;
    scale = Math.max(1, Math.min(6, next));
    frame.classList.toggle('zoomed', scale > 1);
    photo.style.width = '1px';
    const ratio = source.getAttribute('width') / source.getAttribute('height');
    photo.style.width = Math.floor(Math.min(frame.clientWidth, frame.clientHeight * ratio) * scale) + 'px';
    if (scale === 1) {
      frame.scrollTo(0, 0);
    } else {
      frame.scrollTo(fx * photo.clientWidth - x, fy * photo.clientHeight - y);
    }
    fit.textContent = scale === 1 ? 'Fit' : Math.round(scale * 100) + '%';
    smaller.disabled = scale === 1;
    larger.disabled = scale === 6;
  }

  function show(index) {
    current = (index + links.length) % links.length;
    const link = links[current];
    photo.src = link.href;
    photo.alt = link.querySelector('img').alt;
    title.textContent = link.dataset.title;
    slides.forEach((button, i) => button.setAttribute('aria-current', i === current));
    zoom(1);
  }

  const slides = links.map((link, index) => {
    const button = document.createElement('button');
    button.textContent = link.dataset.title;
    button.onclick = () => show(index);
    gallery.querySelector('.slides').append(button);
    link.setAttribute('aria-haspopup', 'dialog');
    link.onclick = event => {
      if (event.ctrlKey || event.shiftKey || event.altKey || event.metaKey) return;
      event.preventDefault();
      opener = link;
      gallery.showModal();
      show(index);
    };
    return button;
  });

  gallery.querySelector('#close').onclick = () => gallery.close();
  gallery.querySelector('#previous').onclick = () => show(current - 1);
  gallery.querySelector('#next').onclick = () => show(current + 1);
  larger.onclick = () => zoom(scale + 1);
  smaller.onclick = () => zoom(scale - 1);
  fit.onclick = () => zoom(1);
  gallery.onclose = () => {
    gesture = null;
    frame.classList.remove('dragging');
    opener.focus({preventScroll:true});
  };
  gallery.onclick = event => {
    if (event.target !== gallery) return;
    const rect = gallery.getBoundingClientRect();
    if (event.clientX < rect.left || event.clientX > rect.right ||
        event.clientY < rect.top || event.clientY > rect.bottom) gallery.close();
  };
  gallery.onkeydown = event => {
    if (event.ctrlKey || event.metaKey || event.altKey) return;
    if (event.key === '+' || event.key === '=') zoom(scale + 1);
    else if (event.key === '-') zoom(scale - 1);
    else if (event.key === '0') zoom(1);
    else if (event.key === 'ArrowRight' || event.key === 'ArrowLeft') {
      if (scale > 1 && event.target === frame) return; // Native scrolling when magnified.
      show(current + (event.key === 'ArrowRight' ? 1 : -1));
    } else return;
    event.preventDefault();
  };

  frame.onpointerdown = event => {
    if (!event.isPrimary || event.button !== 0) return;
    dragged = false;
    gesture = {x:event.clientX, y:event.clientY, left:frame.scrollLeft, top:frame.scrollTop, id:event.pointerId};
    if (scale > 1 && event.pointerType === 'mouse') {
      frame.setPointerCapture(event.pointerId);
      frame.classList.add('dragging');
    }
  };
  frame.onpointermove = event => {
    if (gesture?.id !== event.pointerId) return;
    const dx = event.clientX - gesture.x;
    const dy = event.clientY - gesture.y;
    if (Math.hypot(dx, dy) > 5) dragged = true;
    if (scale > 1 && event.pointerType === 'mouse')
      frame.scrollTo(gesture.left - dx, gesture.top - dy);
  };
  frame.onpointerup = event => {
    if (gesture?.id !== event.pointerId) return;
    const dx = event.clientX - gesture.x;
    const dy = event.clientY - gesture.y;
    if (scale === 1 && Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) {
      dragged = true;
      show(current + (dx < 0 ? 1 : -1));
    } else if (!dragged && (event.target === photo || scale > 1)) {
      zoom(scale === 1 ? (frame.clientWidth < 620 ? 3 : 2) : 1, event);
    }
    gesture = null;
    frame.classList.remove('dragging');
  };
  frame.onpointercancel = frame.onlostpointercapture = () => {
    gesture = null;
    frame.classList.remove('dragging');
  };
  window.addEventListener('resize', () => { if (gallery.open) zoom(1); });
}
