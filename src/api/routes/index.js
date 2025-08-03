const express = require('express');
const userRoutes = require('./user.routes');
const authRoutes = require('./auth.routes');

const router = express.Router();

// All user-related routes will be prefixed with /users
router.use('/users', userRoutes);

// All auth-related routes will be prefixed with /auth
router.use('/auth', authRoutes);

module.exports = router;