const express = require('express');
const apiRoutes = require('./api/routes/index');

const app = express();

// Middleware to parse JSON request bodies
app.use(express.json());

// Health check route
app.get('/', (req, res) => {
    res.status(200).send('User Management System API is running.');
});

// Mount all API routes under the /api path
app.use('/api', apiRoutes);

// Handle 404 - Route Not Found
app.use((req, res, next) => {
    res.status(404).json({ message: 'Route not found' });
});

// Global error handler
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({ message: 'An unexpected error occurred!' });
});

module.exports = app;