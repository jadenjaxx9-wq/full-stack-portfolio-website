// Track visitor count
function initVisitorCount() {
    fetch('/api/visitor')
        .then(response => response.json())
        .then(data => {
            document.getElementById('visitor-total').textContent = data.total_visitors;
            document.getElementById('visitors-today').textContent = data.visitors_today;
        })
        .catch(error => console.log('Visitor tracking not available yet'));
}

// Handle contact form submission
document.addEventListener('DOMContentLoaded', function() {
    initVisitorCount();
    
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', handleFormSubmit);
    }
});

function handleFormSubmit(event) {
    event.preventDefault();
    
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const message = document.getElementById('message').value;
    const formStatus = document.getElementById('form-status');
    
    // Validate inputs
    if (!name || !email || !message) {
        formStatus.innerHTML = '<p style="color: red;">Please fill in all fields</p>';
        return;
    }
    
    if (!validateEmail(email)) {
        formStatus.innerHTML = '<p style="color: red;">Please enter a valid email</p>';
        return;
    }
    
    // Send to backend
    fetch('/api/contact', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            name: name,
            email: email,
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            formStatus.innerHTML = '<p style="color: green; font-weight: bold;">Message sent successfully! I\'ll get back to you soon.</p>';
            document.getElementById('contact-form').reset();
            setTimeout(() => {
                formStatus.innerHTML = '';
            }, 5000);
        } else {
            formStatus.innerHTML = '<p style="color: red;">Error sending message. Please try again.</p>';
        }
    })
    .catch(error => {
        console.error('Error:', error);
        formStatus.innerHTML = '<p style="color: red;">Error sending message. Please try again later.</p>';
    });
}

// Email validation
function validateEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Smooth scroll for navigation links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        const href = this.getAttribute('href');
        if (href !== '#') {
            e.preventDefault();
            const element = document.querySelector(href);
            if (element) {
                element.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        }
    });
});

// Add animation to elements on scroll
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('fade-in');
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);

document.querySelectorAll('.card, .skill-card').forEach(el => observer.observe(el));

// Update visitor count every 30 seconds
setInterval(function() {
    fetch('/api/visitor')
        .then(response => response.json())
        .then(data => {
            const totalElement = document.getElementById('visitor-total');
            const todayElement = document.getElementById('visitors-today');
            if (totalElement) totalElement.textContent = data.total_visitors;
            if (todayElement) todayElement.textContent = data.visitors_today;
        })
        .catch(error => console.log('Error updating visitor count'));
}, 30000);
