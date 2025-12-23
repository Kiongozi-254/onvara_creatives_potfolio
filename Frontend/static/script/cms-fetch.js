// CMS API Configuration
const CMS_API_BASE = 'https://your-django-backend.com'; // Change this in production

// Content fetchers
class CMSContentFetcher {
    constructor() {
        this.cache = {};
    }
    
    async fetchHomepage() {
        if (this.cache.homepage) {
            return this.cache.homepage;
        }
        
        try {
            const response = await fetch(`${CMS_API_BASE}/api/homepage/`);
            const data = await response.json();
            this.cache.homepage = data;
            return data;
        } catch (error) {
            console.error('Failed to fetch homepage:', error);
            return null;
        }
    }
    
    async fetchServices() {
        if (this.cache.services) {
            return this.cache.services;
        }
        
        try {
            const response = await fetch(`${CMS_API_BASE}/api/services/`);
            const data = await response.json();
            this.cache.services = data.services;
            return data.services;
        } catch (error) {
            console.error('Failed to fetch services:', error);
            return [];
        }
    }
    
    async fetchBlogPosts(limit = 10) {
        try {
            const response = await fetch(`${CMS_API_BASE}/api/blog/`);
            const data = await response.json();
            return data.posts.slice(0, limit);
        } catch (error) {
            console.error('Failed to fetch blog posts:', error);
            return [];
        }
    }
    
    async fetchBlogPost(slug) {
        try {
            const response = await fetch(`${CMS_API_BASE}/api/blog/${slug}/`);
            if (response.ok) {
                return await response.json();
            }
            return null;
        } catch (error) {
            console.error('Failed to fetch blog post:', error);
            return null;
        }
    }
    
    async fetchTestimonials() {
        if (this.cache.testimonials) {
            return this.cache.testimonials;
        }
        
        try {
            const response = await fetch(`${CMS_API_BASE}/api/testimonials/`);
            const data = await response.json();
            this.cache.testimonials = data.testimonials;
            return data.testimonials;
        } catch (error) {
            console.error('Failed to fetch testimonials:', error);
            return [];
        }
    }
    
    async submitContact(formData) {
        try {
            const response = await fetch(`${CMS_API_BASE}/api/contact/`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify(formData)
            });
            
            return await response.json();
        } catch (error) {
            console.error('Failed to submit contact form:', error);
            return { success: false, error: 'Network error' };
        }
    }
}

// Initialize and make globally available
window.CMS = new CMSContentFetcher();

// Auto-populate homepage content
document.addEventListener('DOMContentLoaded', async function() {
    // Populate homepage if on index.html
    if (document.body.classList.contains('home-page')) {
        const homepageData = await window.CMS.fetchHomepage();
        if (homepageData) {
            populateHomepage(homepageData);
        }
    }
    
    // Populate services page
    if (document.body.classList.contains('services-page')) {
        const services = await window.CMS.fetchServices();
        populateServices(services);
    }
    
    // Populate blog page
    if (document.body.classList.contains('blog-page')) {
        const posts = await window.CMS.fetchBlogPosts();
        populateBlogPosts(posts);
    }
    
    // Populate testimonials
    if (document.querySelector('.testimonials-section')) {
        const testimonials = await window.CMS.fetchTestimonials();
        populateTestimonials(testimonials);
    }
    
    // Setup contact form
    const contactForm = document.getElementById('contactForm');
    if (contactForm) {
        setupContactForm(contactForm);
    }
});

// Helper functions to populate content
function populateHomepage(data) {
    // Hero section
    const heroTitle = document.getElementById('hero-title');
    const heroSubtitle = document.getElementById('hero-subtitle');
    const heroImage = document.getElementById('hero-image');
    
    if (heroTitle && data.hero_title) heroTitle.textContent = data.hero_title;
    if (heroSubtitle && data.hero_subtitle) heroSubtitle.textContent = data.hero_subtitle;
    if (heroImage && data.hero_image) heroImage.src = data.hero_image;
    
    // About section
    const aboutTitle = document.getElementById('about-title');
    const aboutContent = document.getElementById('about-content');
    
    if (aboutTitle && data.about_title) aboutTitle.textContent = data.about_title;
    if (aboutContent && data.about_content) aboutContent.innerHTML = data.about_content;
    
    // Stats
    const stats = data.stats || {};
    if (stats.projects_completed) {
        const statElement = document.getElementById('stat-projects');
        if (statElement) statElement.textContent = stats.projects_completed;
    }
}

function populateServices(services) {
    const container = document.getElementById('services-container');
    if (!container || !services) return;
    
    container.innerHTML = services.map(service => `
        <div class="service-card" data-id="${service.id}">
            ${service.icon ? `<img src="${service.icon}" alt="${service.title}" class="service-icon">` : ''}
            <h3>${service.title}</h3>
            <p>${service.description}</p>
            ${service.price_range ? `<div class="price">${service.price_range}</div>` : ''}
            ${service.features && service.features.length ? `
                <ul class="features">
                    ${service.features.map(feature => `<li>${feature}</li>`).join('')}
                </ul>
            ` : ''}
        </div>
    `).join('');
}

function setupContactForm(form) {
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = {
            name: form.querySelector('[name="name"]').value,
            email: form.querySelector('[name="email"]').value,
            phone: form.querySelector('[name="phone"]').value || '',
            subject: form.querySelector('[name="subject"]').value || '',
            message: form.querySelector('[name="message"]').value
        };
        
        const submitBtn = form.querySelector('button[type="submit"]');
        const originalText = submitBtn.textContent;
        
        // Disable button and show loading
        submitBtn.disabled = true;
        submitBtn.textContent = 'Sending...';
        
        const result = await window.CMS.submitContact(formData);
        
        if (result.success) {
            // Show success message
            form.innerHTML = `
                <div class="alert alert-success">
                    <h4>Thank You!</h4>
                    <p>Your message has been sent successfully. We'll get back to you soon.</p>
                </div>
            `;
        } else {
            // Show error
            alert('Failed to send message: ' + (result.error || 'Please try again.'));
            submitBtn.disabled = false;
            submitBtn.textContent = originalText;
        }
    });
}