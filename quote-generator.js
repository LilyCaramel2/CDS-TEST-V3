const packages = [
  ['Landing Page', 3500, 1750],
  ['Compact Site', 7000, 3500],
  ['Starter Presence', 10400, 5200],
  ['Growth Brand Site', 17000, 8500],
  ['Authority Site', 35000, 17500]
];
const pricing = document.querySelector('#pricing');
const packageSelect = document.querySelector('#package');
const total = document.querySelector('#total');
const deposit = document.querySelector('#deposit');
function money(value) { return `R${value.toLocaleString('en-ZA')}`; }
function renderPackages() {
  packageSelect.innerHTML = packages.map((item, i) => `<option value="${i}">${item[0]}</option>`).join('');
  renderQuote();
}
function renderQuote() {
  const item = packages[Number(packageSelect.value) || 0];
  const amount = pricing.value === 'launch' ? item[2] : item[1];
  total.textContent = `${money(amount)} total`;
  deposit.textContent = `50% deposit: ${money(amount / 2)} · remaining balance before final handover.`;
}
pricing.addEventListener('change', renderQuote);
packageSelect.addEventListener('change', renderQuote);
renderPackages();
