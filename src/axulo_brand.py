"""
Axulo Inc - Company Branding Module
Library Management System
"""

class AxuloCompany:
    """Axulo Inc company information and branding"""
    
    def __init__(self):
        self.name = "Axulo Inc"
        self.slogan = "Innovating Digital Solutions"
        self.website = "https://axulo-inc.com"
        self.email = "contact@axulo-inc.com"
        self.year_established = 2023
        self.version = "1.0.0"
    
    def get_company_info(self):
        """Return complete company information"""
        return {
            'company_name': self.name,
            'slogan': self.slogan,
            'website': self.website,
            'email': self.email,
            'established': self.year_established,
            'version': self.version
        }
    
    def get_brand_header(self):
        """Return branded header for displays"""
        return f"""
        🏢 {self.name}
        💡 {self.slogan}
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
        ║  {self.slogan}           ║
        ╚═══════════════════════════════════════╝
        """
        print(welcome_msg)


class AxuloProject:
    """Axulo Inc project specific branding"""
    
    def __init__(self):
        self.company = AxuloCompany()
        self.project_name = "Axulo Digital Library Management System"
        self.project_description = "A comprehensive library management solution developed by Axulo Inc"
        self.tech_stack = ["Python", "Flask", "HTML5", "CSS3", "JavaScript"]
    
    def get_project_info(self):
        """Return complete project information"""
        return {
            'developed_by': self.company.name,
            'project': self.project_name,
            'description': self.project_description,
            'tech_stack': self.tech_stack,
            'company_slogan': self.company.slogan
        }
    
    def get_system_banner(self):
        """Return system banner with Axulo branding"""
        return f"""
        🏢 {self.company.name} | {self.project_name}
        🎯 {self.company.slogan}
        🚀 Version {self.company.version}
        """
