"""
Axulo Inc - Member Management Module
Library Management System
"""

import uuid
from datetime import datetime


class Member:
    """Library member class - Axulo Inc Standard"""
    
    def __init__(self, name, email, address):
        self._member_id = str(uuid.uuid4())[:8].upper()
        self._name = name
        self._email = email
        self._address = address
        self._date_joined = datetime.now()
        self._is_active = True
        self._borrowed_books = []
        self._system_developer = "Axulo Inc"
    
    # Property getters for encapsulation
    @property
    def member_id(self):
        return self._member_id
    
    @property
    def name(self):
        return self._name
    
    @property
    def email(self):
        return self._email
    
    @property
    def address(self):
        return self._address
    
    @property
    def date_joined(self):
        return self._date_joined
    
    @property
    def is_active(self):
        return self._is_active
    
    @property
    def borrowed_books(self):
        return self._borrowed_books.copy()
    
    @property
    def system_developer(self):
        return self._system_developer
    
    def borrow_book(self, book_id):
        """Add book to member's borrowed list"""
        if book_id not in self._borrowed_books:
            self._borrowed_books.append(book_id)
            return True
        return False
    
    def return_book(self, book_id):
        """Remove book from member's borrowed list"""
        if book_id in self._borrowed_books:
            self._borrowed_books.remove(book_id)
            return True
        return False
    
    def get_member_info(self):
        """Get complete member information"""
        return {
            'member_id': self._member_id,
            'name': self._name,
            'email': self._email,
            'address': self._address,
            'date_joined': self._date_joined.strftime("%Y-%m-%d"),
            'is_active': self._is_active,
            'borrowed_books_count': len(self._borrowed_books),
            'system_developer': self._system_developer
        }
    
    def deactivate(self):
        """Deactivate member account"""
        self._is_active = False
        return True
    
    def activate(self):
        """Activate member account"""
        self._is_active = True
        return True
    
    def __str__(self):
        status = "Active" if self._is_active else "Inactive"
        return f"[{self._member_id}] {self._name} - {status}"


class AxuloMemberManager:
    """Member management system - Axulo Inc Implementation"""
    
    def __init__(self):
        self.members = []
        self._system_name = "Axulo Inc Member Management"
    
    def add_member(self, name, email, address):
        """Add a new member to the library"""
        member = Member(name, email, address)
        self.members.append(member)
        return member
    
    def find_member_by_id(self, member_id):
        """Find member by ID"""
        for member in self.members:
            if member.member_id == member_id:
                return member
        return None
    
    def find_members_by_name(self, name):
        """Find members by name (partial match)"""
        return [member for member in self.members if name.lower() in member.name.lower()]
    
    def get_active_members(self):
        """Get all active members"""
        return [member for member in self.members if member.is_active]
    
    def get_inactive_members(self):
        """Get all inactive members"""
        return [member for member in self.members if not member.is_active]
    
    def get_system_stats(self):
        """Get member statistics"""
        total_members = len(self.members)
        active_members = len(self.get_active_members())
        inactive_members = len(self.get_inactive_members())
        
        total_borrowed = sum(len(member.borrowed_books) for member in self.members)
        
        return {
            'total_members': total_members,
            'active_members': active_members,
            'inactive_members': inactive_members,
            'total_books_borrowed': total_borrowed,
            'system_name': self._system_name
        }
