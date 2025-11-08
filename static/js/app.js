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

// Profile menu toggle
function toggleProfileMenu(event) {
    // Stop this click from reaching the document click handler
    event.stopPropagation();

    const dropdown = document.getElementById('profileDropdown');
    if (dropdown) {
        dropdown.classList.toggle('hidden');
    }
}

// Close dropdown when clicking outside
document.addEventListener('DOMContentLoaded', function() {
    document.addEventListener('click', function(event) {
        const dropdown = document.getElementById('profileDropdown');
        const button = document.querySelector('.nav-profile-btn');

        if (dropdown && button) {
            // Close only if click is outside both button and dropdown
            if (!button.contains(event.target) && !dropdown.contains(event.target)) {
                dropdown.classList.add('hidden');
            }
        }
    });
});

// Language update function
function updateLanguage(lang) {
    fetch('/api/update-profile', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({language: lang})
    }).then(() => {
        location.reload();
    });
}
