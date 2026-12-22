// Frontend validation only: connect a backend to actually receive enquiries
const rules = {
  name: [v => v.length >= 2, 'Enter at least 2 characters.'],
  email: [v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v), 'Enter an email like name@example.com.'],
  phone: [v => /^\+?[\d\s-]{10,15}$/.test(v), 'Enter a phone number with 10 to 15 characters.'],
  grade: [v => v !== '', 'Choose a class.'],
  message: [v => v.length >= 10, 'Write at least 10 characters.']
};
function check(field) {
  const [test, msg] = rules[field.name];
  const ok = test(field.value.trim());
  field.setAttribute('aria-invalid', !ok);
  $('.err', field.parentElement).textContent = ok ? '' : msg;
  return ok;
}
$$('form').forEach(form => {
  const fields = $$('[name]', form);
  fields.forEach(f => f.addEventListener('blur', () => check(f)));
  form.addEventListener('submit', e => {
    e.preventDefault();
    const bad = fields.filter(f => !check(f));
    if (bad.length) { bad[0].focus(); return notify('Please correct the highlighted fields.', true); }
    notify('Details look good. Demo only: nothing was sent, as this needs a backend.');
    form.reset();
  });
});
