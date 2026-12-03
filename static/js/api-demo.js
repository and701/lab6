const API_URL = '/api/tasks';

function showLoading(show) {
    document.getElementById('loading').classList.toggle('show', show);
}

let messageTimer;
function showMessage(text, type) {
    const box = document.getElementById('message');
    box.textContent = text;
    box.className = type + ' show';
    clearTimeout(messageTimer);
    messageTimer = setTimeout(() => box.classList.remove('show'), 5000);
}

// Виконує запит і перетворює всі помилки на зрозумілий текст
async function request(url, options) {
    let response;
    try {
        response = await fetch(url, options);
    } catch {
        // fetch відхиляється, лише коли сервер недоступний
        throw new Error('Сервер недоступний. Перевірте, чи запущений Flask.');
    }
    const body = await response.json().catch(() => null);
    // Коди 400, 404, 500 перевіряємо вручну через response.ok
    if (!response.ok) {
        throw new Error(body?.error || `Помилка HTTP ${response.status}`);
    }
    return body;
}

// Показує список задач (textContent захищає від виконання введеного HTML)
function displayData(items) {
    const container = document.getElementById('dataList');
    container.innerHTML = '';
    if (items.length === 0) {
        container.innerHTML = '<div class="empty-state">📭 Задач поки немає. Додайте першу!</div>';
        return;
    }
    items.forEach(item => {
        const card = document.createElement('div');
        card.className = 'item';
        const title = document.createElement('h3');
        title.textContent = item.title;
        const status = document.createElement('p');
        status.textContent = item.done ? '✅ Виконана' : '🕒 Не виконана';
        card.append(title, status);
        container.appendChild(card);
    });
}

// GET: завантаження списку
async function loadData() {
    showLoading(true);
    try {
        displayData(await request(API_URL));
    } catch (error) {
        showMessage('❌ Помилка завантаження: ' + error.message, 'error');
    } finally {
        showLoading(false);
    }
}

// POST: додавання задачі. Повертає true, якщо успішно
async function addItem(itemData) {
    try {
        await request(API_URL, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(itemData)
        });
        showMessage('✅ Задачу успішно додано!', 'success');
        await loadData();
        return true;
    } catch (error) {
        showMessage('❌ Помилка додавання: ' + error.message, 'error');
        return false;
    }
}

document.getElementById('addForm').addEventListener('submit', async (event) => {
    event.preventDefault(); // не перезавантажувати сторінку
    const form = event.target;
    const title = document.getElementById('field1').value.trim();
    const done = document.getElementById('field2').checked;

    // Валідація форми
    if (title.length < 2) {
        showMessage('❌ Назва повинна містити щонайменше 2 символи', 'error');
        return;
    }
    const button = form.querySelector('button');
    button.disabled = true; // захист від подвійного натискання
    if (await addItem({ title, done })) {
        form.reset(); // очищаємо лише після успіху
    }
    button.disabled = false;
});

loadData();
