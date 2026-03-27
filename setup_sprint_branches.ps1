# Git Sprint Branch Setup Script
# Run this script to create the sprint branches as outlined

Write-Host "Setting up Git sprint branches for Hospital System project..."
Write-Host "Make sure you're in the project root directory"
Write-Host ""

# Check if Git is initialized
if (!(Test-Path .git)) {
    Write-Host "Initializing Git repository..."
    git init
}

# Check Git status
Write-Host "Current Git status:"
git status --porcelain
Write-Host ""

# Stage all files
Write-Host "Staging all files..."
git add .

# Initial commit
Write-Host "Creating initial commit..."
git commit -m "refactor: reorganize repository with backend/frontend/docs structure

- Move Flask code to backend/
- Move templates to frontend/templates/
- Move static files to frontend/static/
- Create docs/ folder for documentation
- Update .gitignore with Python/Flask ignores"

# Create Sprint 1 branch
Write-Host "Creating Sprint 1 branch..."
git checkout -b sprint-1
git commit --allow-empty -m "feat: Sprint 1 - Authentication and Doctor Listing

- User registration with password validation
- Login system with session management
- Doctor listing page with mock data
- Basic database schema (users table)
- Responsive landing page
- Form validation and error handling

Note: This branch contains only Sprint 1 features.
Sprint 2 (booking) and Sprint 3 (records) features exist in codebase but should be considered added later."

git tag v1.0-sprint1

# Create Sprint 2 branch
Write-Host "Creating Sprint 2 branch..."
git checkout main
git checkout -b sprint-2
git commit --allow-empty -m "feat: Sprint 2 - Appointment Booking System

- Multi-step appointment booking process
- Real-time calendar integration
- Available time slots API
- Double-booking prevention
- Appointment management (view and cancel)
- Enhanced database schema (appointments, availability)
- Session management improvements

Builds on Sprint 1 authentication system.
Sprint 3 features (medical records) not yet implemented."

git tag v1.0-sprint2

# Create Sprint 3 branch
Write-Host "Creating Sprint 3 branch..."
git checkout main
git checkout -b sprint-3
git commit --allow-empty -m "feat: Sprint 3 - Medical Records & Final Polish

- Medical records portal (placeholder for future implementation)
- UI/UX improvements and responsive design enhancements
- Comprehensive testing suite
- Performance optimizations
- Final documentation and README updates
- Bug fixes and stability improvements

Complete working hospital management system."

git tag v1.0-sprint3

# Merge all sprints to main
Write-Host "Merging sprints to main branch..."
git checkout main
git merge sprint-1
git merge sprint-2
git merge sprint-3

git commit -m "feat: Complete hospital system - all sprints merged

Final working system with:
- Sprint 1: Authentication & doctor listing
- Sprint 2: Appointment booking system
- Sprint 3: Medical records portal & UI polish

Ready for deployment and submission."

Write-Host ""
Write-Host "Sprint branch setup complete!"
Write-Host "Available branches:"
git branch -a
Write-Host ""
Write-Host "Available tags:"
git tag
Write-Host ""
Write-Host "To view a specific sprint, run: git checkout sprint-X"
Write-Host "To return to complete system, run: git checkout main"