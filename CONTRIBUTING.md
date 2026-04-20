# Contributing to AgroAI Pro

Thank you for your interest in contributing to AgroAI Pro! This document provides guidelines for contributing to the project.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help others learn and grow

## How to Contribute

### 1. Fork the Repository

```bash
git clone https://github.com/your-username/agroai-pro.git
cd agroai-pro
```

### 2. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 3. Make Changes

- Write clean, readable code
- Follow existing code style
- Add comments where necessary
- Update documentation

### 4. Test Your Changes

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test

# Manual testing
docker-compose up -d
```

### 5. Commit Changes

```bash
git add .
git commit -m "feat: add new feature"
# or
git commit -m "fix: resolve bug"
```

Commit message format:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes
- `refactor:` Code refactoring
- `test:` Test additions/changes
- `chore:` Build/config changes

### 6. Push and Create PR

```bash
git push origin feature/your-feature-name
```

Then create a Pull Request on GitHub.

## Development Setup

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm start
```

### Database

```bash
docker-compose up -d postgres
```

## Code Style

### Python (Backend)

- Follow PEP 8
- Use type hints
- Write docstrings
- Max line length: 100

```python
def predict_yield(crop_id: int, land_area: float) -> dict:
    """
    Predict crop yield based on parameters.
    
    Args:
        crop_id: Crop identifier
        land_area: Land area in hectares
    
    Returns:
        Dictionary with prediction results
    """
    pass
```

### JavaScript (Frontend)

- Use ES6+ features
- Follow Airbnb style guide
- Use functional components
- Add PropTypes

```javascript
const Component = ({ prop1, prop2 }) => {
  // Component logic
  return <div>...</div>;
};

Component.propTypes = {
  prop1: PropTypes.string.isRequired,
  prop2: PropTypes.number
};
```

## Testing

### Backend Tests

```python
# tests/test_disease.py
def test_disease_detection():
    response = client.post("/api/disease/detect", files={"file": image})
    assert response.status_code == 200
    assert "disease_name" in response.json()
```

### Frontend Tests

```javascript
// src/components/__tests__/Dashboard.test.js
test('renders dashboard', () => {
  render(<Dashboard />);
  expect(screen.getByText('Dashboard')).toBeInTheDocument();
});
```

## Documentation

- Update README.md for major changes
- Add JSDoc/docstrings for functions
- Update API documentation
- Include examples

## AI Model Contributions

### Adding New Models

1. Create training script in `ai-training/`
2. Document dataset requirements
3. Include performance metrics
4. Add model to backend integration
5. Update documentation

### Model Requirements

- Accuracy > 85%
- Inference time < 2s
- Model size < 500MB
- Include training notebook

## Pull Request Guidelines

### PR Checklist

- [ ] Code follows style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No breaking changes (or documented)
- [ ] Commits are clean and descriptive
- [ ] PR description is clear

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
How was this tested?

## Screenshots (if applicable)

## Related Issues
Fixes #123
```

## Review Process

1. Automated tests must pass
2. Code review by maintainers
3. Address feedback
4. Approval and merge

## Areas for Contribution

### High Priority

- [ ] Improve model accuracy
- [ ] Add more crop types
- [ ] Mobile app development
- [ ] IoT sensor integration
- [ ] Multi-language support

### Medium Priority

- [ ] Performance optimization
- [ ] UI/UX improvements
- [ ] Additional analytics
- [ ] Export features
- [ ] Notification system

### Good First Issues

- [ ] Documentation improvements
- [ ] Bug fixes
- [ ] UI polish
- [ ] Test coverage
- [ ] Code cleanup

## Getting Help

- GitHub Issues: Technical questions
- Discussions: General questions
- Email: dev@agroai.uz
- Telegram: @agroai_dev

## Recognition

Contributors will be:
- Listed in CONTRIBUTORS.md
- Mentioned in release notes
- Credited in documentation

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Questions?

Feel free to ask questions by:
- Opening an issue
- Starting a discussion
- Contacting maintainers

Thank you for contributing to AgroAI Pro! 🌾
