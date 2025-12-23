    /**
 * Contact Form Integration with CMS
 */

class ContactFormHandler {
    constructor() {
        this.form = document.getElementById('contactForm');
        this.apiUrl = 'http://localhost:8000/api/contact/';
        this.init();
    }
    
    init() {
        if (!this.form) return;
        
        this.form.addEventListener('submit', (e) => this.handleSubmit(e));
        
        // Initialize form if coming from another panel
        const startBtn = document.getElementById('startBtn');
        if (startBtn) {
            startBtn.addEventListener('click', () => {
                // Reset form when showing
                this.resetForm();
            });
        }
    }
    
    resetForm() {
        if (this.form) {
            this.form.reset();
            this.hideMessage();
        }
    }
    
    showMessage(text, type = 'success') {
        const messageDiv = document.getElementById('formMessage');
        if (messageDiv) {
            messageDiv.textContent = text;
            messageDiv.className = `alert alert-${type}`;
            messageDiv.style.display = 'block';
            
            // Scroll to message
            messageDiv.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
    }
    
    hideMessage() {
        const messageDiv = document.getElementById('formMessage');
        if (messageDiv) {
            messageDiv.style.display = 'none';
        }
    }
    
    showLoading(show) {
        const submitText = document.getElementById('submitText');
        const loadingSpinner = document.getElementById('loadingSpinner');
        const submitBtn = document.getElementById('submitBtn');
        
        if (submitText && loadingSpinner && submitBtn) {
            if (show) {
                submitText.style.display = 'none';
                loadingSpinner.style.display = 'inline';
                submitBtn.disabled = true;
            } else {
                submitText.style.display = 'inline';
                loadingSpinner.style.display = 'none';
                submitBtn.disabled = false;
            }
        }
    }
    
    async handleSubmit(e) {
        e.preventDefault();
        
        // Show loading
        this.showLoading(true);
        this.hideMessage();
        
        // Get form data
        const formData = {
            name: document.getElementById('contactName')?.value.trim() || '',
            email: document.getElementById('contactEmail')?.value.trim() || '',
            phone: document.getElementById('contactPhone')?.value.trim() || '',
            subject: document.getElementById('contactSubject')?.value.trim() || 'Contact Form Submission',
            message: document.getElementById('contactMessage')?.value.trim() || '',
            website: '', // Honeypot field
            honeypot: '' // Another honeypot
        };
        
        // Basic validation
        if (!formData.name || !formData.email || !formData.message) {
            this.showMessage('Please fill in all required fields', 'danger');
            this.showLoading(false);
            return;
        }
        
        // Email validation
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailRegex.test(formData.email)) {
            this.showMessage('Please enter a valid email address', 'danger');
            this.showLoading(false);
            return;
        }
        
        try {
            // Send to CMS API
            const response = await fetch(this.apiUrl, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (response.ok) {
                // Success
                this.showMessage(data.message || 'Message sent successfully! We\'ll get back to you soon.', 'success');
                
                // Reset form
                this.form.reset();
                
                // Show thank you panel after delay
                setTimeout(() => {
                    const thankYouPanel = document.querySelector('.panel.thankyou');
                    const formPanel = document.querySelector('.panel.form');
                    if (thankYouPanel && formPanel) {
                        formPanel.classList.remove('active');
                        thankYouPanel.classList.add('active');
                    }
                }, 2000);
                
            } else {
                // API error
                this.showMessage(data.error || 'Failed to send message. Please try again.', 'danger');
            }
            
        } catch (error) {
            console.error('Contact form error:', error);
            this.showMessage('Network error. Please check your connection and try again.', 'danger');
        } finally {
            this.showLoading(false);
        }
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new ContactFormHandler();
    
    // Update copyright year
    const yearElement = document.getElementById('year');
    if (yearElement) {
        yearElement.textContent = new Date().getFullYear();
    }
    
    // Panel switching logic (if you have it)
    const startBtn = document.getElementById('startBtn');
    if (startBtn) {
        startBtn.addEventListener('click', () => {
            const welcomePanel = document.querySelector('.panel.welcome');
            const formPanel = document.querySelector('.panel.form');
            if (welcomePanel && formPanel) {
                welcomePanel.classList.remove('active');
                formPanel.classList.add('active');
            }
        });
    }
});