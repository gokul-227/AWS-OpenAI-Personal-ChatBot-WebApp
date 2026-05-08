import json
import urllib.request
import urllib.parse

def lambda_handler(event, context):
    try:
        body = json.loads(event['body'])
        question = body.get('question', '').lower()
        
        response = ""
        
        if any(word in question for word in ['movie', 'film', 'actor', 'director']):
            response = handle_movie_query(question)
        elif any(word in question for word in ['game', 'ps5', 'xbox', 'gaming']):
            response = handle_game_query(question)
        elif any(word in question for word in ['travel', 'country', 'tourist', 'visit']):
            response = handle_tourist_query(question)
        else:
            response = "I can help you with movies, games (PS5/Xbox), or tourist destinations. What would you like to know?"
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'POST, OPTIONS'
            },
            'body': json.dumps({'response': response})
        }
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({'error': str(e)})
        }

def handle_movie_query(question):
    try:
        # Extract movie name or use popular movies
        if 'popular' in question or 'recommend' in question:
            movies = ['The Shawshank Redemption', 'The Godfather', 'The Dark Knight']
            results = []
            for movie in movies:
                movie_data = get_movie_data(movie)
                if movie_data:
                    results.append(f"🎬 {movie_data['Title']} ({movie_data['Year']}) - {movie_data['Plot'][:100]}...")
            return "\n\n".join(results)
        else:
            # Try to extract movie name from question
            words = question.split()
            movie_name = ' '.join([w for w in words if w not in ['movie', 'film', 'about', 'tell', 'me']])
            if movie_name:
                movie_data = get_movie_data(movie_name)
                if movie_data and movie_data.get('Response') == 'True':
                    return f"🎬 {movie_data['Title']} ({movie_data['Year']})\n📝 {movie_data['Plot']}\n⭐ IMDB: {movie_data['imdbRating']}\n🎭 Cast: {movie_data['Actors']}"
        return "Could you specify a movie name? Or ask for popular movie recommendations!"
    except:
        return "Sorry, I couldn't fetch movie information right now."

def handle_game_query(question):
    try:
        if 'popular' in question or 'recommend' in question:
            games = ['God of War', 'Spider-Man', 'Halo Infinite']
            results = []
            for game in games:
                game_data = get_game_data(game)
                if game_data:
                    results.append(f"🎮 {game_data['name']} - Rating: {game_data.get('rating', 'N/A')}/5")
            return "\n".join(results)
        else:
            words = question.split()
            game_name = ' '.join([w for w in words if w not in ['game', 'gaming', 'about', 'tell', 'me']])
            if game_name:
                game_data = get_game_data(game_name)
                if game_data:
                    return f"🎮 {game_data['name']}\n📝 {game_data.get('description_raw', 'No description available')[:200]}...\n⭐ Rating: {game_data.get('rating', 'N/A')}/5"
        return "Could you specify a game name? Or ask for popular game recommendations!"
    except:
        return "Sorry, I couldn't fetch game information right now."

def handle_tourist_query(question):
    try:
        if 'popular' in question or 'recommend' in question:
            countries = ['France', 'Japan', 'Italy']
            results = []
            for country in countries:
                country_data = get_country_data(country)
                if country_data:
                    results.append(f"🌍 {country_data['name']['common']} - Capital: {country_data['capital'][0]}")
            return "\n".join(results)
        else:
            words = question.split()
            country_name = ' '.join([w for w in words if w not in ['country', 'travel', 'tourist', 'visit', 'about', 'tell', 'me']])
            if country_name:
                country_data = get_country_data(country_name)
                if country_data:
                    return f"🌍 {country_data['name']['common']}\n🏛️ Capital: {country_data['capital'][0]}\n👥 Population: {country_data['population']:,}\n🗣️ Languages: {', '.join(country_data['languages'].values())}"
        return "Could you specify a country name? Or ask for popular travel recommendations!"
    except:
        return "Sorry, I couldn't fetch country information right now."

def get_movie_data(movie_name):
    try:
        url = f"http://www.omdbapi.com/?t={urllib.parse.quote(movie_name)}&apikey=trilogy"
        with urllib.request.urlopen(url) as response:
            return json.loads(response.read())
    except:
        return None

def get_game_data(game_name):
    try:
        url = f"https://api.rawg.io/api/games?search={urllib.parse.quote(game_name)}&key=DEMO_KEY"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
            return data['results'][0] if data['results'] else None
    except:
        return None

def get_country_data(country_name):
    try:
        url = f"https://restcountries.com/v3.1/name/{urllib.parse.quote(country_name)}"
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read())
            return data[0] if data else None
    except:
        return None