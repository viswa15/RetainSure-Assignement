const express = require('express');
const userController = require('../controllers/user.controller');
const { protect } = require('../middleware/auth.middleware');

const router = express.Router();

// --- Public Routes ---
// POST /api/users - Create a new user
router.post('/', userController.createUser);

// --- Protected Routes (require a valid JWT) ---
// GET /api/users - Get all users
router.get('/', protect, userController.getAllUsers);

// GET /api/users/search - Search for users by name
router.get('/search', protect, userController.searchUsers);

// GET /api/users/:id - Get a specific user
router.get('/:id', protect, userController.getUserById);

// PUT /api/users/:id - Update a specific user
router.put('/:id', protect, userController.updateUser);

// DELETE /api/users/:id - Delete a specific user
router.delete('/:id', protect, userController.deleteUser);

module.exports = router;