const fileInput  = document.getElementById('fileInput');
const dropZone   = document.getElementById('dropZone');
const fileName   = document.getElementById('fileName');
const uploadBtn  = document.getElementById('uploadBtn');
const btnText    = document.getElementById('btnText');
const spinner    = document.getElementById('spinner');
const results    = document.getElementById('results');
const errorBox   = document.getElementById('errorBox');
const skillCloud = document.getElementById('skillCloud');
const jobList    = document.getElementById('jobList');
const manualText = document.getElementById('manualText');

// File selection
dropZone.addEventListener('click', () => fileInput.click());

fileInput.addEventListener('change', () => {
  const f = fileInput.files[0];
  if (f) fileName.textContent = f.name;
});

dropZone.addEventListener('dragover', e => { e.preventDefault(); dropZone.classList.add('active'); });
dropZone.addEventListener('dragleave', () => dropZone.classList.remove('active'));
dropZone.addEventListener('drop', e => {
  e.preventDefault();
  dropZone.classList.remove('active');
  const f = e.dataTransfer.files[0];
  if (f && f.type === 'application/pdf') {
    fileInput.files = e.dataTransfer.files;
    fileName.textContent = f.name;
  } else {
    showError('Please drop a PDF file.');
  }
});

// Upload
uploadBtn.addEventListener('click', async () => {
  const file = fileInput.files[0];
  const manual = manualText.value.trim();

  if (!file && !manual) {
    showError('Please upload a PDF or paste your skills in the text box.');
    return;
  }

  setLoading(true);
  hideError();
  results.classList.add('hidden');

  const form = new FormData();
  if (file) form.append('resume', file);
  if (manual) form.append('manual_text', manual);

  try {
    const res  = await fetch('/match', { method: 'POST', body: form });
    const data = await res.json();

    if (!res.ok || data.error) {
      showError(data.error || 'Something went wrong. Please try again.');
      return;
    }

    renderResults(data);
  } catch (err) {
    showError('Network error. Is Flask running on http://127.0.0.1:5000?');
  } finally {
    setLoading(false);
  }
});

function renderResults(data) {
  skillCloud.innerHTML = '';
  if (!data.skills_found || data.skills_found.length === 0) {
    skillCloud.innerHTML = '<p style="color:var(--muted);font-size:.875rem">No skills detected.</p>';
  } else {
    data.skills_found.forEach(skill => {
      const span = document.createElement('span');
      span.className = 'skill-tag';
      span.textContent = skill;
      skillCloud.appendChild(span);
    });
  }

  jobList.innerHTML = '';
  data.matches.forEach(job => {
    const tier = job.score >= 65 ? 'high' : job.score >= 30 ? 'mid' : 'low';
    const card = document.createElement('div');
    card.className = 'job-card';
    card.innerHTML = `
      <div class="job-top">
        <div>
          <div class="job-title">${job.role}</div>
          <div class="job-type">${job.company_type}</div>
        </div>
        <span class="score-pill score-${tier}">${job.score}% Match</span>
      </div>
      <div class="progress-bar">
        <div class="progress-fill fill-${tier}" style="width: ${job.score}%"></div>
      </div>
      <div class="skill-rows">
        <div class="skill-group">
          <div class="skill-group-label label-match">✓ You have</div>
          <div class="mini-tags">
            ${job.matched_skills.length
              ? job.matched_skills.map(s => `<span class="mini-tag mini-tag-match">${s}</span>`).join('')
              : '<span style="color:var(--muted);font-size:.75rem">—</span>'}
          </div>
        </div>
        <div class="skill-group">
          <div class="skill-group-label label-miss">✗ Missing</div>
          <div class="mini-tags">
            ${job.missing_skills.length
              ? job.missing_skills.map(s => `<span class="mini-tag mini-tag-miss">${s}</span>`).join('')
              : '<span style="color:var(--muted);font-size:.75rem">None 🎉</span>'}
          </div>
        </div>
      </div>
    `;
    jobList.appendChild(card);
  });

  results.classList.remove('hidden');
  results.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function setLoading(on) {
  uploadBtn.disabled = on;
  btnText.textContent = on ? 'Analyzing...' : 'Analyze Resume';
  spinner.classList.toggle('hidden', !on);
}

function showError(msg) {
  errorBox.textContent = '⚠ ' + msg;
  errorBox.classList.remove('hidden');
}

function hideError() {
  errorBox.classList.add('hidden');
}
