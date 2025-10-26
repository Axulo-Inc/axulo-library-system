"""
Axulo Inc - Corporate Branding Module
Library Management System
"""

class AxuloCompany:
    """Axulo Inc company information and branding"""
    
    def __init__(self):
        self.name = "Axulo Inc"
        self.slogan = "Innovating Digital Solutions for Africa"
        self.website = "https://axulo-inc.com"
        self.email = "contact@axulo-inc.com"
        self.year_established = 2023
        self.version = "1.0.0"
        self.ceo = "Itumeleng Motsoahae"
        self.cto = "Lerato Maseko"
    
    def get_company_info(self):
        """Return complete company information"""
        return {
            'company_name': self.name,
            'slogan': self.slogan,
            'website': self.website,
            'email': self.email,
            'established': self.year_established,
            'version': self.version,
            'ceo': self.ceo,
            'cto': self.cto
        }
    
    def get_brand_header(self):
        """Return branded header for displays"""
        return f"""
        🏢 {self.name}
        💡 {self.slogan}
        👑 Founded by: {self.ceo}
        🌐 {self.website}
        """
    
    def display_welcome(self):
        """Display Axulo Inc welcome message"""
        welcome_msg = f"""
        ╔═══════════════════════════════════════╗
        ║            WELCOME TO                 ║
        ║             AXULO INC                 ║
        ║        Library Management System      ║
        ║                                       ║
        ║  {self.slogan}  ║
        ║      Founded by {self.ceo}       ║
        ╚═══════════════════════════════════════╝
        """
        print(welcome_msg)


class AxuloProject:
    """Axulo Inc project specific branding"""
    
    def __init__(self):
        self.company = AxuloCompany()
        self.project_name = "Axulo Digital Library Management System"
        self.project_description = "A comprehensive library management solution developed by Axulo Inc for African institutions"
        self.tech_stack = ["Python", "Flask", "HTML5", "CSS3", "JavaScript"]
        self.project_lead = "Thabang Ndlovu"
        self.development_team = ["Naledi Khumalo", "Kgosi Modise", "Bontle Phiri"]
    
    def get_project_info(self):
        """Return complete project information"""
        return {
            'developed_by': self.company.name,
            'project': self.project_name,
            'description': self.project_description,
            'tech_stack': self.tech_stack,
            'company_slogan': self.company.slogan,
            'project_lead': self.project_lead,
            'development_team': self.development_team
        }
    
    def get_system_banner(self):
        """Return system banner with Axulo branding"""
        return f"""
        🏢 {self.company.name} | {self.project_name}
        🎯 {self.company.slogan}
        👑 Founded by: {self.company.ceo}
        🚀 Version {self.company.version}
        """


class AxuloBrand:
    """Axulo Inc corporate branding and styling"""
    
    COMPANY_NAME = "Axulo Inc"
    SYSTEM_NAME = "Axulo Digital Library Management System"
    VERSION = "1.0.0"
    DEVELOPER = "Axulo Inc African Development Team"
    SLOGAN = "Innovating Digital Solutions for Africa"
    FOUNDER = "Itumeleng Motsoahae"
    TECH_LEAD = "Lerato Maseko"
    
    # Color scheme - African inspired colors
    COLORS = {
        'primary': '#2C5AA0',      # African Sky Blue
        'secondary': '#FF6B35',    # African Sunset Orange
        'accent': '#00A896',       # African Green
        'dark': '#2A2D34',         # African Night
        'light': '#F8F9FA',        # African Cotton
        'success': '#28A745',
        'warning': '#FFC107',
        'danger': '#DC3545',
        'gold': '#FFD700'          # African Gold
    }
    
    # Typography
    FONTS = {
        'primary': "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
        'heading': "'Arial', sans-serif"
    }
    
    @classmethod
    def get_brand_info(cls):
        """Get complete brand information"""
        return {
            'company_name': cls.COMPANY_NAME,
            'system_name': cls.SYSTEM_NAME,
            'version': cls.VERSION,
            'developer': cls.DEVELOPER,
            'slogan': cls.SLOGAN,
            'founder': cls.FOUNDER,
            'tech_lead': cls.TECH_LEAD,
            'colors': cls.COLORS,
            'fonts': cls.FONTS
        }
    
    @classmethod
    def get_header(cls):
        """Get formatted system header"""
        return f"""
        ╔═══════════════════════════════════════════════════╗
        ║              {cls.SYSTEM_NAME}             ║
        ║              Powered by {cls.COMPANY_NAME}              ║
        ║             {cls.SLOGAN}             ║
        ║           Founded by {cls.FOUNDER}            ║
        ║                   v{cls.VERSION}                          ║
        ╚═══════════════════════════════════════════════════╝
        """
    
    @classmethod
    def get_css_variables(cls):
        """Get CSS variables for styling"""
        return f"""
        :root {{
            --axulo-primary: {cls.COLORS['primary']};
            --axulo-secondary: {cls.COLORS['secondary']};
            --axulo-accent: {cls.COLORS['accent']};
            --axulo-dark: {cls.COLORS['dark']};
            --axulo-light: {cls.COLORS['light']};
            --axulo-gold: {cls.COLORS['gold']};
            --font-primary: {cls.FONTS['primary']};
            --font-heading: {cls.FONTS['heading']};
        }}
        """
    
    @classmethod
    def display_welcome(cls):
        """Display enhanced welcome message"""
        welcome_msg = f"""
        ╔═══════════════════════════════════════════════════╗
        ║                  WELCOME TO                       ║
        ║                  AXULO INC                        ║
        ║           Library Management System               ║
        ║                                                   ║
        ║           {cls.SLOGAN}                ║
        ║           Founded by {cls.FOUNDER}                ║
        ║              Version {cls.VERSION}                            ║
        ╚═══════════════════════════════════════════════════╝
        """
        print(welcome_msg)
