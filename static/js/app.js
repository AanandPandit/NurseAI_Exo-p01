function showCelebration(element) {
    element.classList.add('celebrate');
    setTimeout(() => {
        element.classList.remove('celebrate');
    }, 600);
}

function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.className = `fixed top-4 right-4 p-4 rounded-lg shadow-lg ${
        type === 'success' ? 'bg-green-500' : 'bg-red-500'
    } text-white z-50`;
    notification.textContent = message;
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

if ('Notification' in window && Notification.permission === 'default') {
    Notification.requestPermission();
}
