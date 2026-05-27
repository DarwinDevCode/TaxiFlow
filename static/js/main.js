// ============ FUNCIONES GLOBALES ============

/**
 * Realiza request autenticado (incluye sesión)
 */
async function fetchWithAuth(url, options = {}) {
    const headers = {
        ...options.headers,
        'Content-Type': 'application/json'
    };
    
    return fetch(url, { ...options, headers });
}

/**
 * Logout del usuario
 */
function logout() {
    localStorage.removeItem('username');
    localStorage.removeItem('user_id');
    localStorage.removeItem('role');
    window.location.href = '/login';
}

/**
 * Formatea moneda
 */
function formatCurrency(value) {
    return new Intl.NumberFormat('es-ES', {
        style: 'currency',
        currency: 'USD'
    }).format(value);
}

/**
 * Formatea fecha
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    return new Intl.DateTimeFormat('es-ES', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit'
    }).format(date);
}

/**
 * Formatea número
 */
function formatNumber(value, decimals = 2) {
    return Number(value).toFixed(decimals);
}

// ============ INICIALIZACIÓN ============

document.addEventListener('DOMContentLoaded', () => {
    // Actualizar nombre de usuario en navbar
    const username = localStorage.getItem('username');
    if (username) {
        const displayElement = document.getElementById('username-display');
        if (displayElement) {
            displayElement.textContent = username;
        }
    }
});

// ============ GLOBAL ERROR HANDLER ============

window.addEventListener('error', (event) => {
    console.error('Global error:', event.error);
    showAlert('danger', 'Error inesperado. Verifique la consola.', 0);
});

