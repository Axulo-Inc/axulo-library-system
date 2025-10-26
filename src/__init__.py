"""
Axulo Inc - Library Management System
A professional library management solution.

This package contains all the core modules for the Axulo Digital Library System.
"""

__version__ = "1.0.0"
__author__ = "Axulo Inc Development Team"
__email__ = "developers@axulo-inc.com"

from .axulo_brand import AxuloBrand
from .axulo_library import AxuloLibrarySystem
from .book import Book, AxuloBookManager
from .member import Member, AxuloMemberManager
from .transaction import Transaction, AxuloTransactionManager
from .database import AxuloDatabase

__all__ = [
    'AxuloBrand',
    'AxuloLibrarySystem', 
    'Book',
    'AxuloBookManager',
    'Member',
    'AxuloMemberManager',
    'Transaction',
    'AxuloTransactionManager',
    'AxuloDatabase'
]
