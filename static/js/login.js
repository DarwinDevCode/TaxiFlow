document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const errorDiv = document.getElementById('error-message');
    const spinner = document.getElementById('loading-spinner');
    const submitBtn = document.querySelector('button[type="submit"]');
    
    // Mostrar spinner
    spinner.style.display = 'flex';
    submitBtn.disabled = true;
    errorDiv.style.display = 'none';
    
    try {
        const response = await fetch('/api/v1/auth/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        
        const data = await response.json();
        
        if (response.ok && data.success) {
            // Login exitoso
            localStorage.setItem('username', data.username);
            localStorage.setItem('user_id', data.user_id);
            localStorage.setItem('role', data.role_name);
            
            // Redirigir a dashboard
            window.location.href = '/dashboard';
        } else {
            // Error en autenticación
            spinner.style.display = 'none';
            submitBtn.disabled = false;
            errorDiv.style.display = 'block';
            errorDiv.textContent = data.detail || 'Credenciales inválidas';
        }
    } catch (error) {
        spinner.style.display = 'none';
        submitBtn.disabled = false;
        errorDiv.style.display = 'block';
        errorDiv.textContent = 'Error al conectar con el servidor';
    }
});

