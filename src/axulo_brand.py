# axulo_brand.py
class AxuloCompany:
    def __init__(self):
        self.name = "Axulo Inc"
        self.slogan = "Innovating Digital Solutions"
        self.website = "https://axulo-inc.com"
        self.year_established = 2023
    
    def get_brand_info(self):
        return {
            'company': self.name,
            'tagline': self.slogan,
            'project': "Axulo Digital Library Management System",
            'version': "1.0.0"
        }
