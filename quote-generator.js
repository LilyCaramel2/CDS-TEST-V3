const packages = ['Landing Page', 'Compact Site', 'Starter Presence', 'Growth Brand Site', 'Authority Site'];
const pricing = document.querySelector('#pricing');
const packageSelect = document.querySelector('#package');
const total = document.querySelector('#total');
const deposit = document.querySelector('#deposit');
function renderPackages() {
  packageSelect.innerHTML = packages.map((item, i) => `<option value="${i}">${item}</option>`).join('');
  renderQuote();
}
function renderQuote() {
  const item = packages[Number(packageSelect.value) || 0];
  total.textContent = `${item} · international quote`;
  deposit.textContent = 'Pricing, currency and payment route are confirmed after the project enquiry. V3 currently uses Wise banking and Google Pay.';
}
pricing.addEventListener('change', renderQuote);
packageSelect.addEventListener('change', renderQuote);
renderPackages();
