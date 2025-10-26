"""
Axulo Inc - Test Suite
Library Management System Tests
"""

import unittest
import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from axulo_library import AxuloLibrarySystem
from axulo_brand import AxuloBrand


class TestAxuloLibrarySystem(unittest.TestCase):
    """Test cases for Axulo Library System"""
    
    def setUp(self):
        """Set up test environment"""
        self.library = AxuloLibrarySystem(":memory:")
    
    def test_brand_info(self):
        """Test Axulo brand information"""
        brand_info = AxuloBrand.get_brand_info()
        self.assertEqual(brand_info['company_name'], "Axulo Inc")
        self.assertEqual(brand_info['system_name'], "Axulo Digital Library")
    
    def test_add_book(self):
        """Test adding a book"""
        book = self.library.add_new_book(
            title="Test Book",
            author="Test Author",
            isbn="1234567890",
            genre="Test Genre",
            publication_year=2024
        )
        self.assertIsNotNone(book)
        self.assertEqual(book.title, "Test Book")
    
    def test_register_member(self):
        """Test registering a member"""
        member = self.library.register_new_member(
            name="Test Member",
            email="test@example.com",
            address="Test Address"
        )
        self.assertIsNotNone(member)
        self.assertEqual(member.name, "Test Member")
    
    def test_system_overview(self):
        """Test system overview generation"""
        overview = self.library.get_system_overview()
        self.assertIn('books', overview)
        self.assertIn('members', overview)
        self.assertIn('transactions', overview)
    
    def test_search_books(self):
        """Test book search functionality"""
        # Add a test book
        self.library.add_new_book("Python Programming", "John Doe", "123", "Education", 2023)
        
        # Search for it
        results = self.library.search_books("Python")
        self.assertTrue(len(results) >= 1)


if __name__ == '__main__':
    unittest.main()
