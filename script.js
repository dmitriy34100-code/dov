async function downloadVideo() {
    const url = document.getElementById('videoUrl').value;
    const loader = document.getElementById('loader');
    const result = document.getElementById('result');

    if (!url) {
        alert("Пожалуйста, вставьте ссылку!");
        return;
    }

    loader.classList.remove('hidden');
    result.innerHTML = '';

    try {
        // Замените URL на адрес вашего сервера (например, на Render или Railway)
        const serverUrl = `127.0.0.1{encodeURIComponent(url)}`;
        
        // В 2025 году мы просто перенаправляем пользователя на скачивание файла с бэкенда
        window.location.href = serverUrl;
        
        loader.classList.add('hidden');
    } catch (error) {
        alert("Ошибка при подключении к серверу");
        loader.classList.add('hidden');
    }
}
