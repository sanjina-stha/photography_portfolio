// Simple Photography Portfolio JavaScript - Frontend Only (No Backend)

$(document).ready(function() {
    // Smooth animations on load
    $('body').addClass('loaded');
});


// Contact Form (Frontend validation only)
$('#contactForm').submit(function(e) {
    e.preventDefault();
    
    const name = $('#name').val().trim();
    const email = $('#email').val().trim();
    const message = $('#message').val().trim();
    
    // Clear previous errors
    $('.error').text('');
    
    // Simple validation
    let hasError = false;
    
    if (name.length < 2) {
        $('#nameError').text('Name must be at least 2 characters');
        hasError = true;
    }
    
    if (!email.includes('@') || !email.includes('.')) {
        $('#emailError').text('Please enter a valid email');
        hasError = true;
    }
    
    if (message.length < 10) {
        $('#messageError').text('Message must be at least 10 characters');
        hasError = true;
    }
    
    if (!hasError) {
        // Show success message
        $('#successMsg').fadeIn();
        $('#contactForm')[0].reset();
        
        // Hide success message after 3 seconds
        setTimeout(function() {
            $('#successMsg').fadeOut();
        }, 3000);
    }
});

// Smooth scroll for navigation
$('a[href^="#"]').click(function(e) {
    e.preventDefault();
    const target = $(this).attr('href');
    if ($(target).length) {
        $('html, body').animate({
            scrollTop: $(target).offset().top - 70
        }, 800);
    }
});

// Existing JS code for your project...
// e.g., any animations, other form validations, etc.

/* --- CLAUDE LOGIN/SIGNUP REDIRECT SCRIPT --- */
document.addEventListener('DOMContentLoaded', function() {
    // login form
    const loginForm = document.getElementById('loginForm');
    
    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const email = document.getElementById('loginEmail').value.trim();
            const password = document.getElementById('loginPassword').value.trim();
            
            if (email && password) {
                sessionStorage.setItem('isLoggedIn', 'true');
                sessionStorage.setItem('userEmail', email);
                
                const successMsg = document.getElementById('loginSuccess');
                if (successMsg) successMsg.style.display = 'block';
                
                setTimeout(function() {
                    window.location.href = '/dashboard';
                }, 1000);
            }
        });
    }

    // signup form
    const signupForm = document.getElementById('signupForm');
    
    if (signupForm) {
        signupForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const username = document.getElementById('username').value.trim();
            const email = document.getElementById('signupEmail').value.trim();
            const password = document.getElementById('password').value.trim();
            const confirmPassword = document.getElementById('confirmPassword').value.trim();
            
            if (username && email && password && password === confirmPassword && password.length >= 6) {
                sessionStorage.setItem('isLoggedIn', 'true');
                sessionStorage.setItem('userName', username);
                sessionStorage.setItem('userEmail', email);
                
                const successMsg = document.getElementById('signupSuccess');
                if (successMsg) successMsg.style.display = 'block';
                
                setTimeout(function() {
                    window.location.href = '/dashboard';
                }, 1000);
            }
        });
    }
});
