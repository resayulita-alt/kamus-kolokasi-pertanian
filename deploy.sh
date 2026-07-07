#!/bin/bash
# Deploy Kamus Kolokasi ke GitHub Pages

echo "🚀 Deploying Kamus Kolokasi ke GitHub Pages..."

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
    git add .
    git commit -m "Initial commit"
fi

# Check if remote exists
if ! git remote | grep -q origin; then
    echo "⚠️  Please add your GitHub repository as remote:"
    echo "   git remote add origin https://github.com/USERNAME/kamus-kolokasi-pertanian.git"
    echo ""
    echo "Then run this script again."
    exit 1
fi

# Push to GitHub
echo "📤 Pushing to GitHub..."
git push -u origin main

echo ""
echo "✅ Deployed successfully!"
echo ""
echo "📱 Next steps:"
echo "1. Go to your repository on GitHub"
echo "2. Click Settings → Pages"
echo "3. Select 'main' branch as source"
echo "4. Click Save"
echo ""
echo "🌐 Your app will be available at:"
echo "   https://USERNAME.github.io/kamus-kolokasi-pertanian/"
echo ""
echo "📱 To install on Android:"
echo "   1. Open the URL in Chrome"
echo "   2. Tap menu (3 dots) → 'Install app'"
echo ""
echo "📱 To install on iPhone:"
echo "   1. Open the URL in Safari"
echo "   2. Tap Share → 'Add to Home Screen'"
