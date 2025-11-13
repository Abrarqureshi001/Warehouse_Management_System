# Warehouse Delivery Tracking System - Frontend

React frontend for the Warehouse Delivery Tracking System.

## Setup Instructions

### Prerequisites
- Node.js 16+ and npm

### Installation

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```

4. Open your browser and navigate to:
   http://localhost:3000

## Features

### Login Page
- User authentication (admin/user)
- Responsive design
- Animated background

### Admin Dashboard
- Add new products
- View all products table
- Update product status
- Color-coded status badges

### User Dashboard
- Track products by Order ID
- View delivery progress
- Interactive map
- Delivery status details

## Technology Stack

- React 18
- Bootstrap 5
- Axios for API calls
- Leaflet for maps
- Geoapify for map tiles

## API Integration

The frontend connects to the Flask backend API at http://localhost:5000

### Environment Variables

Create a `.env` file in the frontend root:
```
REACT_APP_API_URL=http://localhost:5000
```

## Available Scripts

- `npm start` - Start development server
- `npm run build` - Build for production
- `npm test` - Run tests
- `npm run eject` - Eject from create-react-app

## Project Structure
```
frontend/
├── public/
│   └── index.html
├── src/
│   ├── App.js
│   ├── index.js
│   ├── components/
│   │   ├── Login.js
│   │   ├── AdminDashboard.js
│   │   ├── UserDashboard.js
│   │   ├── ProductForm.js
│   │   └── ProductTable.js
│   └── styles/
│       └── style.css
├── package.json
└── README.md
```

## Development

### Component Architecture
- **Login**: Authentication component
- **AdminDashboard**: Main admin interface
- **UserDashboard**: User tracking interface
- **ProductForm**: Add product form
- **ProductTable**: Products data table

### Styling
- Custom CSS with CSS variables
- Glassmorphism design
- Responsive layout
- Mobile-first approach

## Deployment

### Build for Production
```bash
npm run build
```

### Serve with Static Server
```bash
npm install -g serve
serve -s build
```

## Troubleshooting

1. **CORS errors**: Ensure backend is running and CORS is enabled
2. **API connection failed**: Check backend URL in environment variables
3. **Map not loading**: Verify Geoapify API key
4. **Build errors**: Check Node.js version (requires 16+)

## Support

For issues or questions, check the browser console for errors and ensure both backend and frontend servers are running.
