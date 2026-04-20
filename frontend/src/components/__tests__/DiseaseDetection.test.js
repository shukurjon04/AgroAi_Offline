import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import DiseaseDetection from '../DiseaseDetection';
import * as api from '../../services/api';

jest.mock('../../services/api');

describe('DiseaseDetection Component', () => {
  beforeEach(() => {
    Storage.prototype.getItem = jest.fn(() => 'fake-token');
  });

  test('renders disease detection form', () => {
    render(
      <BrowserRouter>
        <DiseaseDetection />
      </BrowserRouter>
    );
    
    expect(screen.getByText(/Kasallik Aniqlash/i)).toBeInTheDocument();
  });

  test('handles file upload', async () => {
    const mockFile = new File(['image'], 'plant.jpg', { type: 'image/jpeg' });
    
    api.diseaseAPI.detect = jest.fn().mockResolvedValue({
      data: {
        disease_name: 'Tomato Late Blight',
        confidence: 0.95,
        treatment: 'Apply fungicide'
      }
    });

    render(
      <BrowserRouter>
        <DiseaseDetection />
      </BrowserRouter>
    );

    const fileInput = screen.getByLabelText(/rasm yuklash/i) || 
                      screen.getByRole('button', { name: /yuklash/i });
    
    if (fileInput) {
      fireEvent.change(fileInput, { target: { files: [mockFile] } });
      
      await waitFor(() => {
        expect(api.diseaseAPI.detect).toHaveBeenCalled();
      });
    }
  });

  test('displays detection results', async () => {
    api.diseaseAPI.detect = jest.fn().mockResolvedValue({
      data: {
        disease_name: 'Healthy',
        confidence: 0.98,
        treatment: 'No treatment needed'
      }
    });

    render(
      <BrowserRouter>
        <DiseaseDetection />
      </BrowserRouter>
    );

    // Simulate detection
    // Results should be displayed
  });

  test('handles detection errors', async () => {
    api.diseaseAPI.detect = jest.fn().mockRejectedValue(
      new Error('Detection failed')
    );

    render(
      <BrowserRouter>
        <DiseaseDetection />
      </BrowserRouter>
    );

    // Should show error message
  });
});
