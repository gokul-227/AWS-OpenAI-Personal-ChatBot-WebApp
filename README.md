# Entertainment Chatbot - AWS Serverless

A serverless chatbot web application that answers questions about movies (IMDB), games (PS5/Xbox), and tourist destinations worldwide.

## 🏗️ Architecture

- **Frontend**: HTML/CSS/JS hosted on S3
- **Backend**: AWS Lambda (Python) + API Gateway
- **APIs**: OMDB (movies), RAWG (games), REST Countries (tourist info)
- **Infrastructure**: Terraform

## 🚀 Quick Deploy

1. **Prerequisites**:
   ```bash
   # Install AWS CLI and configure credentials
   aws configure
   
   # Install Terraform
   brew install terraform  # macOS
   ```

2. **Deploy**:
   ```bash
   chmod +x deploy.sh
   ./deploy.sh
   ```

3. **Test**: Visit the website URL provided after deployment

## 💡 Features

- **Movies**: Ask about specific movies or get popular recommendations
- **Games**: Get information about PS5/Xbox games
- **Travel**: Learn about countries and tourist destinations
- **Responsive**: Works on desktop and mobile

## 🔧 Customization

### Get Better Movie Data
1. Get free API key from [OMDB](http://www.omdbapi.com/)
2. Replace `trilogy` in `lambda_function.py` with your key

### Add More APIs
- Extend `lambda_function.py` with additional API integrations
- Update frontend examples in `index.html`

## 💰 Cost

- **S3**: ~$0.01/month for hosting
- **Lambda**: 1M free requests/month
- **API Gateway**: 1M free requests/month
- **Total**: Essentially free under AWS Free Tier

## 🧹 Cleanup

```bash
terraform destroy
```

## 📝 Example Queries

- "Tell me about The Dark Knight movie"
- "Recommend popular PS5 games"
- "What can you tell me about Japan for travel?"
- "Popular movies to watch"