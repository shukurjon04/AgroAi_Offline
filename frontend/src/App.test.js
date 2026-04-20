import { render, screen } from '@testing-library/react';
import App from './App';

// Mock localStorage
const localStorageMock = {
  getItem: jest.fn(),
  setItem: jest.fn(),
  removeItem: jest.fn(),
  clear: jest.fn(),
};
global.localStorage = localStorageMock;

test('renders login when no token', () => {
  localStorageMock.getItem.mockReturnValue(null);
  render(<App />);
  const loginElement = screen.getByText(/Kirish/i);
  expect(loginElement).toBeInTheDocument();
});
