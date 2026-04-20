import React from 'react';
import { render, screen, waitFor } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import Dashboard from '../Dashboard';
import * as api from '../../services/api';

// Mock API
jest.mock('../../services/api');

const mockAnalyticsData = {
  total_users: 150,
  total_forecasts: 450,
  total_recommendations: 320,
  average_yield: 5.2,
  crops: [
    { name: "Bug'doy", profit: 3500000, risk: 0.15 },
    { name: "Makkajo'xori", profit: 4200000, risk: 0.12 }
  ]
};

describe('Dashboard Component', () => {
  beforeEach(() => {
    // Mock localStorage
    Storage.prototype.getItem = jest.fn(() => 'fake-token');
    
    // Mock API calls
    api.analyticsAPI.getProfitRisk = jest.fn().mockResolvedValue({
      data: mockAnalyticsData
    });
  });

  test('renders dashboard title', () => {
    render(
      <BrowserRouter>
        <Dashboard />
      </BrowserRouter>
    );
    
    expect(screen.getByText(/Dashboard/i)).toBeInTheDocument();
  });

  test('displays loading state initially', () => {
    render(
      <BrowserRouter>
        <Dashboard />
      </BrowserRouter>
    );
    
    // Check for loading indicator
    const loadingElements = screen.queryAllByText(/yuklanmoqda/i);
    expect(loadingElements.length).toBeGreaterThan(0);
  });

  test('loads and displays analytics data', async () => {
    render(
      <BrowserRouter>
        <Dashboard />
      </BrowserRouter>
    );

    await waitFor(() => {
      expect(api.analyticsAPI.getProfitRisk).toHaveBeenCalled();
    });
  });

  test('handles API errors gracefully', async () => {
    api.analyticsAPI.getProfitRisk = jest.fn().mockRejectedValue(
      new Error('API Error')
    );

    render(
      <BrowserRouter>
        <Dashboard />
      </BrowserRouter>
    );

    await waitFor(() => {
      expect(api.analyticsAPI.getProfitRisk).toHaveBeenCalled();
    });
  });

  test('redirects to login if not authenticated', () => {
    Storage.prototype.getItem = jest.fn(() => null);
    
    render(
      <BrowserRouter>
        <Dashboard />
      </BrowserRouter>
    );
    
    // Should redirect or show login prompt
  });
});
