/**
 * Onvara Creatives CMS Integration
 * Fetches content from Django CMS API and updates the website dynamically
 */

// ============ CONFIGURATION ============
const CMS_CONFIG = {
    // API Base URL - Change this in production
    API_BASE: 'http://localhost:8000/api',
    
    // Cache duration in milliseconds (5 minutes)
    CACHE_DURATION: 5 * 60 * 1000,
    
    // Content mapping for your website
    CONTENT_SELECTORS: {
        // Homepage elements
        homepage: {
            // We'll populate these from API
            heroTitle: '.hero-title',
            heroSubtitle: '.hero-lead',
            aboutTitle: '#about-title', // You'll need to add this ID
            aboutContent: '#about-content', // You'll need to add this ID
            statsProjects: '#stat-projects',
            statsClients: '#stat-clients',
            statsExperience: '#stat-experience'
        },
        
        // Services elements
        services: {
            container: '.cards', // Services cards container
            template: '.card', // Template to clone (first card)
            fallbackCards: [
                {
                    icon: 'fa-pen-nib',
                    title: 'Graphic Design',
                    description: 'Visuals that speak, connect, and inspire.',
                    link: 'card.html'
                },
                {
                    icon: 'fa-lightbulb',
                    title: 'Branding',
                    description: 'We shape identities that inspire trust.',
                    link: 'branding.html'
                },
                {
                    icon: 'fa-display',
                    title: 'Web Design',
                    description: 'Websites that attract, engage, and convert.',
                    link: 'webdesign.html'
                }
            ]
        },
        
        // Testimonials elements
        testimonials: {
            container: '#testimonials-container', // You'll need to add this
            fallbackData: [] // Will be populated from API
        },
        
        // Blog elements
        blog: {
            container: '#blog-container', // You'll need to add this
            limit: 3 // Number of posts to show
        }
    }
};

// ============ CACHE MANAGEMENT ============
class ContentCache {
    constructor() {
        this.cache = {};
    }
    
    set(key, data) {
        this.cache[key] = {
            data: data,
            timestamp: Date.now()
        };
    }
    
    get(key) {
        const cached = this.cache[key];
        if (!cached) return null;
        
        // Check if cache is expired
        if (Date.now() - cached.timestamp > CMS_CONFIG.CACHE_DURATION) {
            delete this.cache[key];
            return null;
        }
        
        return cached.data;
    }
    
    clear() {
        this.cache = {};
    }
}

// Initialize cache
const cache = new ContentCache();

// ============ API FETCHERS ============
class CMSFetcher {
    constructor() {
        this.cache = cache;
    }
    
    async fetchHomepage() {
        const cached = this.cache.get('homepage');
        if (cached) return cached;
        
        try {
            const response = await fetch(`${CMS_CONFIG.API_BASE}/homepage/`);
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            
            const data = await response.json();
            this.cache.set('homepage', data);
            return data;
        } catch (error) {
            console.warn('Failed to fetch homepage content:', error);
            return this.getFallbackHomepage();
        }
    }
    
    async fetchServices() {
        const cached = this.cache.get('services');
        if (cached) return cached;
        
        try {
            const response = await fetch(`${CMS_CONFIG.API_BASE}/services/`);
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            
            const data = await response.json();
            this.cache.set('services', data.services || []);
            return data.services || [];
        } catch (error) {
            console.warn('Failed to fetch services:', error);
            return CMS_CONFIG.CONTENT_SELECTORS.services.fallbackCards;
        }
    }
    
    async fetchTestimonials() {
        const cached = this.cache.get('testimonials');
        if (cached) return cached;
        
        try {
            const response = await fetch(`${CMS_CONFIG.API_BASE}/testimonials/`);
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            
            const data = await response.json();
            this.cache.set('testimonials', data.testimonials || []);
            return data.testimonials || [];
        } catch (error) {
            console.warn('Failed to fetch testimonials:', error);
            return [];
        }
    }
    
    async fetchBlogPosts(limit = 3) {
        const cached = this.cache.get('blog');
        if (cached) return cached.slice(0, limit);
        
        try {
            const response = await fetch(`${CMS_CONFIG.API_BASE}/blog/`);
            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            
            const data = await response.json();
            const posts = data.posts || [];
            this.cache.set('blog', posts);
            return posts.slice(0, limit);
        } catch (error) {
            console.warn('Failed to fetch blog posts:', error);
            return [];
        }
    }
    
    // Fallback data if API fails
    getFallbackHomepage() {
        return {
            hero_title: "Welcome to Onvara Creatives",
            hero_subtitle: "At Onvara Creatives we turn ideas into striking visuals and meaningful experiences.",
            about_title: "About Us",
            about_content: "We specialize in creating compelling visual experiences that tell your brand's story.",
            stats: {
                projects_completed: "150+",
                happy_clients: "89+", 
                years_experience: "5+"
            }
        };
    }
}

// ============ CONTENT RENDERERS ============
class ContentRenderer {
    constructor(fetcher) {
        this.fetcher = fetcher;
    }
    
    // Render homepage content
    async renderHomepage() {
        const data = await this.fetcher.fetchHomepage();
        
        // Update hero section
        this.updateElement(CMS_CONFIG.CONTENT_SELECTORS.homepage.heroTitle, data.hero_title);
        this.updateElement(CMS_CONFIG.CONTENT_SELECTORS.homepage.heroSubtitle, data.hero_subtitle);
        
        // Update about section if elements exist
        this.updateElement(CMS_CONFIG.CONTENT_SELECTORS.homepage.aboutTitle, data.about_title);
        this.updateElement(CMS_CONFIG.CONTENT_SELECTORS.homepage.aboutContent, data.about_content);
        
        // Update stats if elements exist
        if (data.stats) {
            this.updateElement(CMS_CONFIG.CONTENT_SELECTORS.homepage.statsProjects, data.stats.projects_completed);
            this.updateElement(CMS_CONFIG.CONTENT_SELECTORS.homepage.statsClients, data.stats.happy_clients);
            this.updateElement(CMS_CONFIG.CONTENT_SELECTORS.homepage.statsExperience, data.stats.years_experience);
        }
        
        console.log('Homepage content loaded from CMS');
    }
    
    // Render services dynamically
    async renderServices() {
        const services = await this.fetcher.fetchServices();
        const container = document.querySelector(CMS_CONFIG.CONTENT_SELECTORS.services.container);
        
        if (!container) {
            console.log('Services container not found');
            return;
        }
        
        // Clear existing content (keep first card as template)
        const template = container.querySelector(CMS_CONFIG.CONTENT_SELECTORS.services.template);
        if (!template) {
            console.log('Service template not found');
            return;
        }
        
        // Hide the template
        template.style.display = 'none';
        
        // Clear other cards
        const existingCards = container.querySelectorAll(CMS_CONFIG.CONTENT_SELECTORS.services.template);
        existingCards.forEach((card, index) => {
            if (index > 0) card.remove();
        });
        
        // Create new cards from CMS data
        services.forEach((service, index) => {
            const newCard = template.cloneNode(true);
            newCard.style.display = 'block';
            
            // Update card content
            const icon = newCard.querySelector('.card-icon i');
            const title = newCard.querySelector('h3');
            const description = newCard.querySelector('p');
            const link = newCard.querySelector('.view-more');
            
            if (icon) {
                // Use service icon or fallback
                if (service.icon) {
                    // If service has icon URL
                    icon.className = '';
                    icon.style.backgroundImage = `url('${service.icon}')`;
                    icon.style.backgroundSize = 'cover';
                } else {
                    // Use font awesome based on index
                    const icons = ['fa-pen-nib', 'fa-lightbulb', 'fa-display', 'fa-palette', 'fa-code'];
                    icon.className = `fa-solid ${icons[index % icons.length]}`;
                }
            }
            
            if (title) title.textContent = service.title;
            if (description) description.textContent = service.description;
            if (link && service.id) {
                link.href = `service-detail.html?id=${service.id}`;
                link.textContent = 'View Details';
            }
            
            container.appendChild(newCard);
        });
        
        console.log(`Loaded ${services.length} services from CMS`);
    }
    
    // Render testimonials
    async renderTestimonials() {
        const testimonials = await this.fetcher.fetchTestimonials();
        const container = document.querySelector(CMS_CONFIG.CONTENT_SELECTORS.testimonials.container);
        
        if (!container) return;
        
        if (testimonials.length === 0) {
            container.innerHTML = '<p class="no-testimonials">No testimonials available yet.</p>';
            return;
        }
        
        // Create testimonials HTML
        container.innerHTML = testimonials.map(testimonial => `
            <div class="testimonial-card">
                <div class="testimonial-header">
                    ${testimonial.client_image ? 
                        `<img src="${testimonial.client_image}" alt="${testimonial.client_name}" class="client-avatar">` : 
                        `<div class="client-avatar-placeholder">${testimonial.client_name.charAt(0)}</div>`
                    }
                    <div class="client-info">
                        <h4>${testimonial.client_name}</h4>
                        ${testimonial.client_company ? `<p class="company">${testimonial.client_company}</p>` : ''}
                        ${testimonial.project ? `<p class="project">${testimonial.project}</p>` : ''}
                    </div>
                </div>
                <div class="rating">
                    ${'★'.repeat(testimonial.rating)}${'☆'.repeat(5 - testimonial.rating)}
                </div>
                <blockquote class="testimonial-content">"${testimonial.content}"</blockquote>
                <p class="testimonial-date">${this.formatDate(testimonial.date)}</p>
            </div>
        `).join('');
        
        console.log(`Loaded ${testimonials.length} testimonials from CMS`);
    }
    
    // Utility function to update element content
    updateElement(selector, content) {
        const element = document.querySelector(selector);
        if (element && content) {
            if (element.tagName === 'INPUT' || element.tagName === 'TEXTAREA') {
                element.value = content;
            } else {
                element.textContent = content;
            }
        }
    }
    
    // Format date for display
    formatDate(dateString) {
        if (!dateString) return '';
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', { 
            year: 'numeric', 
            month: 'long', 
            day: 'numeric' 
        });
    }
}

// ============ INITIALIZATION ============
class CMSIntegration {
    constructor() {
        this.fetcher = new CMSFetcher();
        this.renderer = new ContentRenderer(this.fetcher);
        this.currentPage = this.detectPage();
    }
    
    // Detect which page we're on
    detectPage() {
        const path = window.location.pathname;
        if (path.includes('index.html') || path === '/' || path.endsWith('/')) return 'home';
        if (path.includes('services.html')) return 'services';
        if (path.includes('blog.html')) return 'blog';
        if (path.includes('testimonials.html')) return 'testimonials';
        if (path.includes('about.html')) return 'about';
        return 'unknown';
    }
    
    // Initialize CMS integration for current page
    async init() {
        console.log(`Initializing CMS integration for ${this.currentPage} page`);
        
        // Always load homepage data on home page
        if (this.currentPage === 'home') {
            await this.renderer.renderHomepage();
            await this.renderer.renderServices();
            
            // Check if testimonials section exists
            if (document.querySelector('#testimonials-container')) {
                await this.renderer.renderTestimonials();
            }
        }
        
        // Load services on services page
        if (this.currentPage === 'services') {
            await this.renderer.renderServices();
        }
        
        // Load testimonials on testimonials page
        if (this.currentPage === 'testimonials') {
            await this.renderer.renderTestimonials();
        }
        
        // Update copyright year
        this.updateCopyrightYear();
        
        // Add refresh button for admin (only in development)
        this.addAdminRefreshButton();
    }
    
    // Update copyright year in footer
    updateCopyrightYear() {
        const yearElement = document.getElementById('year');
        if (yearElement) {
            yearElement.textContent = new Date().getFullYear();
        }
    }
    
    // Add refresh button for testing (visible only to admin)
    addAdminRefreshButton() {
        // Only add in development mode
        if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
            const refreshBtn = document.createElement('button');
            refreshBtn.id = 'cms-refresh-btn';
            refreshBtn.innerHTML = '🔄 Refresh CMS Data';
            refreshBtn.style.cssText = `
                position: fixed;
                bottom: 20px;
                right: 20px;
                background: #007bff;
                color: white;
                border: none;
                padding: 10px 15px;
                border-radius: 5px;
                cursor: pointer;
                font-size: 12px;
                z-index: 1000;
                opacity: 0.7;
                transition: opacity 0.3s;
            `;
            
            refreshBtn.onmouseover = () => refreshBtn.style.opacity = '1';
            refreshBtn.onmouseout = () => refreshBtn.style.opacity = '0.7';
            
            refreshBtn.onclick = async () => {
                refreshBtn.innerHTML = '⏳ Refreshing...';
                refreshBtn.disabled = true;
                
                // Clear cache
                cache.clear();
                
                // Reload content
                await this.init();
                
                refreshBtn.innerHTML = '✅ Refreshed!';
                setTimeout(() => {
                    refreshBtn.innerHTML = '🔄 Refresh CMS Data';
                    refreshBtn.disabled = false;
                }, 2000);
            };
            
            document.body.appendChild(refreshBtn);
        }
    }
}

// ============ START CMS INTEGRATION ============
// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', async () => {
    // Check if CMS integration should run
    if (typeof window.CMS_DISABLE !== 'undefined' && window.CMS_DISABLE) {
        console.log('CMS integration disabled by window.CMS_DISABLE');
        return;
    }
    
    // Initialize CMS
    const cms = new CMSIntegration();
    await cms.init();
    
    // Make CMS globally available for debugging
    window.OnvaraCMS = cms;
    console.log('Onvara Creatives CMS integration loaded successfully!');
    
    // Dispatch custom event when CMS is ready
    document.dispatchEvent(new CustomEvent('cms:ready', { detail: cms }));
});

// Export for module usage (if needed)
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { CMSFetcher, ContentRenderer, CMSIntegration };
}