let newsDatabase = [
    { title: "Взявшую чужие лыжи Непряеву дисквалифицировали после марафона", time: "14:51", topic: "sport", tone: "neutral", readTime: "medium", original: true, ai: false, media: "none" },
    { title: "\"Спартак\" в гостях обыграл \"Салават Юлаев\" в матче КХЛ", time: "16:53", topic: "sport", tone: "positive", readTime: "short", original: true, ai: false, media: "none" },
    { title: "\"Автомобилист\" и ЦСКА вышли в плей-офф КХЛ", time: "17:27", topic: "sport", tone: "positive", readTime: "short", original: true, ai: false, media: "img" },
    { title: "Футболисты ЦСКА обыграли \"Спартак\" и стали обладателями Кубка легенд", time: "16:51", topic: "sport", tone: "positive", readTime: "medium", original: true, ai: false, media: "video" },
    { title: "СМИ узнали, что \"Реал\" может вскоре уволить Арбелоа", time: "13:59", topic: "sport", tone: "negative", readTime: "short", original: false, ai: true, media: "none" }
];

let userNews = [];   

function renderNewsFeed() {
    const searchTerm = document.getElementById('globalSearchInput').value.toLowerCase();
    const filterOriginal = document.getElementById('filterOriginal').value;
    const filterDate = document.getElementById('filterDate').value;
    const filterTopic = document.getElementById('filterTopic').value;
    const selectedTone = document.querySelector('#tonalityGroup i.active')?.getAttribute('data-ton') || null;
    const aiChecks = Array.from(document.querySelectorAll('.aiCheck:checked')).map(cb => cb.value);
    const mediaChecks = Array.from(document.querySelectorAll('.mediaCheck:checked')).map(cb => cb.value);
    const sortOrder = document.getElementById('sortOrder').value;
    const readTimeFilter = document.getElementById('readTime').value;

    let filtered = [...newsDatabase, ...userNews];

    if (searchTerm) filtered = filtered.filter(n => n.title.toLowerCase().includes(searchTerm));
    if (filterOriginal === 'original') filtered = filtered.filter(n => n.original === true);
    if (filterOriginal === 'rumor') filtered = filtered.filter(n => n.original === false);
    if (filterTopic !== 'all') filtered = filtered.filter(n => n.topic === filterTopic);
    if (selectedTone) filtered = filtered.filter(n => n.tone === selectedTone);
    if (aiChecks.length === 1) {
        if (aiChecks[0] === 'ai') filtered = filtered.filter(n => n.ai === true);
        if (aiChecks[0] === 'human') filtered = filtered.filter(n => n.ai === false);
    }
    if (mediaChecks.includes('img')) filtered = filtered.filter(n => n.media === 'img');
    if (mediaChecks.includes('video')) filtered = filtered.filter(n => n.media === 'video');
    if (readTimeFilter !== 'any') filtered = filtered.filter(n => n.readTime === readTimeFilter);

    if (sortOrder === 'new') {
        filtered.sort((a,b) => (b.time || '').localeCompare(a.time || ''));
    } else {
    }

    const feedDiv = document.getElementById('newsFeed');
    if (!feedDiv) return;
    if (filtered.length === 0) {
        feedDiv.innerHTML = '<div style="padding: 40px; text-align:center;">Новостей не найдено</div>';
        return;
    }
    feedDiv.innerHTML = filtered.map(n => `
        <div class="news-card">
            <span class="news-title">${n.title}</span>
            <span class="news-time">${n.time || 'недавно'}</span>
        </div>
    `).join('');
}

const pages = document.querySelectorAll('.page');
const navLinks = document.querySelectorAll('.nav-item');
function setActivePage(pageId) {
    pages.forEach(p => p.classList.remove('active-page'));
    document.getElementById(`${pageId}-page`).classList.add('active-page');
    navLinks.forEach(link => {
        if (link.getAttribute('data-page') === pageId) link.classList.add('active');
        else link.classList.remove('active');
    });
}
navLinks.forEach(link => {
    link.addEventListener('click', () => {
        const page = link.getAttribute('data-page');
        setActivePage(page);
    });
});

const filterBtn = document.getElementById('filterToggleBtn');
const filterPanel = document.getElementById('filterPanel');
filterBtn.addEventListener('click', (e) => {
    e.stopPropagation();
    filterPanel.classList.toggle('open');
});
document.addEventListener('click', (e) => {
    if (!filterPanel.contains(e.target) && !filterBtn.contains(e.target)) {
        filterPanel.classList.remove('open');
    }
});

const toneIcons = document.querySelectorAll('#tonalityGroup i');
toneIcons.forEach(icon => {
    icon.addEventListener('click', () => {
        toneIcons.forEach(i => i.classList.remove('active'));
        icon.classList.add('active');
        renderNewsFeed();
    });
});

const filterInputs = ['filterOriginal', 'filterDate', 'filterTopic', 'sortOrder', 'readTime'];
filterInputs.forEach(id => {
    const el = document.getElementById(id);
    if (el) el.addEventListener('change', () => renderNewsFeed());
});
document.querySelectorAll('.aiCheck, .mediaCheck').forEach(cb => cb.addEventListener('change', () => renderNewsFeed()));
document.getElementById('globalSearchInput')?.addEventListener('input', () => renderNewsFeed());
document.getElementById('searchButton')?.addEventListener('click', () => renderNewsFeed());

const addForm = document.getElementById('addNewsForm');
if (addForm) {
    addForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const newNews = {
            title: document.getElementById('newsTitle').value || "Без заголовка",
            time: new Date().toLocaleTimeString([], {hour:'2-digit', minute:'2-digit'}),
            topic: document.getElementById('newsTopic').value === "Спорт" ? "sport" : "politics",
            tone: document.getElementById('newsTone').value === "Положительная" ? "positive" : (document.getElementById('newsTone').value === "Нейтральная" ? "neutral" : "negative"),
            readTime: document.getElementById('newsReadTime').value ? "medium" : "short",
            original: true,
            ai: document.getElementById('newsAi').value === "ИИ",
            media: document.getElementById('newsMedia').value === "Изображения" ? "img" : (document.getElementById('newsMedia').value === "Видео" ? "video" : "none")
        };
        userNews.unshift(newNews);
        renderNewsFeed();

        const myContainer = document.getElementById('myNewsContainer');
        if (userNews.length > 0) {
            myContainer.innerHTML = userNews.map(n => `<div class="news-card" style="margin-bottom: 8px;"><span>${n.title}</span><span class="news-time">${n.time}</span></div>`).join('');
        } else {
            myContainer.innerHTML = `<i class="fas fa-bookmark" style="font-size: 48px; opacity: 0.5;"></i><p>У вас пока нет сохранённых новостей.</p><p style="font-size: 0.85rem;">Добавьте новость на странице "Добавить новость"</p>`;
        }

        addForm.reset();
        alert('Новость добавлена!');
        setActivePage('home');
    });
}

const modal = document.getElementById('authModal');
const openBtn = document.getElementById('openLoginBtn');
const closeModalBtn = document.getElementById('closeModalBtn');
const submitAuth = document.getElementById('submitAuthBtn');
const toggleAuth = document.getElementById('toggleAuthBtn');
let isLoginMode = false;

function updateAuthModal() {
    const title = document.getElementById('modalTitle');
    if (isLoginMode) {
        title.innerText = 'Вход в аккаунт';
        submitAuth.innerText = 'Войти';
        toggleAuth.innerText = 'Нет аккаунта? Зарегистрироваться';
    } else {
        title.innerText = 'Создайте учётную запись';
        submitAuth.innerText = 'Зарегистрироваться';
        toggleAuth.innerText = 'уже есть аккаунт? Войти';
    }
}

openBtn.addEventListener('click', () => {
    isLoginMode = false;
    updateAuthModal();
    modal.classList.add('active');
});
closeModalBtn.addEventListener('click', () => modal.classList.remove('active'));
toggleAuth.addEventListener('click', () => {
    isLoginMode = !isLoginMode;
    updateAuthModal();
});
submitAuth.addEventListener('click', () => {
    alert(isLoginMode ? 'Вход выполнен (демо)' : 'Регистрация прошла успешно');
    modal.classList.remove('active');
});
modal.addEventListener('click', (e) => { if (e.target === modal) modal.classList.remove('active'); });

renderNewsFeed();
setActivePage('home');