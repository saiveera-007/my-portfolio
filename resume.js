const p = window.PORTFOLIO_PROFILE;
const el = id => document.getElementById(id);
el('resume-name').textContent = p.name;
el('resume-title').textContent = p.title + ' · ' + p.location;
el('resume-summary').textContent = p.summary;
el('resume-github').href = p.github;
el('resume-github').textContent = p.github.replace('https://', '');
p.education.forEach(item => {
  const row = document.createElement('div');
  row.className = 'resume-entry';
  const name = document.createElement('strong');
  name.textContent = item.institution;
  const detail = document.createElement('small');
  detail.textContent = item.detail + ' · ' + item.location + ' · ' + item.period;
  row.append(name, detail);
  el('resume-education').append(row);
});
p.skills.forEach(skill => {
  const item = document.createElement('li');
  item.textContent = skill;
  el('resume-skills').append(item);
});
p.projects.forEach(project => {
  const row = document.createElement('div');
  row.className = 'resume-entry';
  const link = document.createElement('a');
  link.href = project.url;
  link.className = 'resume-project-link';
  link.textContent = project.name;
  const detail = document.createElement('small');
  detail.textContent = ' · ' + project.type;
  const description = document.createElement('p');
  description.textContent = project.description;
  const tools = document.createElement('small');
  tools.textContent = 'Tools: ' + project.tools;
  row.append(link, detail, description, tools);
  el('resume-projects').append(row);
});
el('print').onclick = () => window.print();
