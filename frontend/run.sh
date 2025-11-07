#!/bin/bash

# Instagram Dashboard Frontend Runner

echo "Starting Instagram Analytics Dashboard Frontend..."

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Installing dependencies..."
    npm install
fi

# Run the development server
echo "Starting Vite development server..."
npm run dev
