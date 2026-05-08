#!/bin/bash

echo "🚀 Deploying Entertainment Chatbot..."

# Initialize Terraform
terraform init

# Plan deployment
terraform plan

# Apply deployment
terraform apply -auto-approve

# Get outputs
API_URL=$(terraform output -raw api_url)
WEBSITE_URL=$(terraform output -raw website_url)

# Update frontend with API URL
sed -i.bak "s|YOUR_API_GATEWAY_URL_HERE|$API_URL|g" frontend/script.js

# Re-upload updated frontend
terraform apply -auto-approve

echo "✅ Deployment complete!"
echo "🌐 Website URL: $WEBSITE_URL"
echo "🔗 API URL: $API_URL"
echo ""
echo "📝 Next steps:"
echo "1. Visit your website URL to test the chatbot"
echo "2. Try asking about movies, games, or travel destinations"
echo "3. For better movie data, get a free API key from http://www.omdbapi.com/"