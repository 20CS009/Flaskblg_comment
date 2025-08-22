// Toastr configuration (if using toastr notifications)
toastr.options = {
    "closeButton": true,
    "debug": false,
    "newestOnTop": false,
    "progressBar": true,
    "positionClass": "toast-top-right",
    "preventDuplicates": false,
    "onclick": null,
    "showDuration": "300",
    "hideDuration": "1000",
    "timeOut": "5000",
    "extendedTimeOut": "1000",
    "showEasing": "swing",
    "hideEasing": "linear",
    "showMethod": "fadeIn",
    "hideMethod": "fadeOut"
};

//JWT token helper functions
function getToken() {
    return localStorage.getItem('jwt_token');
}

function setToken(token) {
    localStorage.setItem('jwt_token', token);
}

function removeToken() {
    localStorage.removeItem('jwt_token');
    localStorage.removeItem('current_user');
}

// Current user helper functions
function getCurrentUser() {
    const userStr = localStorage.getItem('current_user');
    return userStr ? JSON.parse(userStr) : null;
}

function setCurrentUser(user) {
    localStorage.setItem('current_user', JSON.stringify(user));
}

// Check if user is authenticated (for API calls)
function isAuthenticated() {
    return getToken() !== null;
}

// Optional: Redirect unauthenticated users when accessing protected links
$(document).ready(function() {
    $('#createPostLink').click(function(e) {
        if (!isAuthenticated()) {
            e.preventDefault();
            toastr.error('Please login first');
            setTimeout(function() {
                window.location.href = "/login"; // or use Flask url_for in template
            }, 1500);
        }
    });
});