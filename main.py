import spotipy
from spotipy.oauth2 import SpotifyOAuth
from urllib.parse import urlparse, parse_qs
import warnings

# --- 1. SET UP YOUR CREDENTIALS ---
# Paste your keys here before running the script
CLIENT_ID = "YOUR_CLIENT_ID_GOES_HERE"
CLIENT_SECRET = "YOUR_CLIENT_SECRET_GOES_HERE"
REDIRECT_URI = "https://www.google.com/"
# --- --------------------------- ---

# Suppress the deprecation warning for a cleaner terminal
warnings.filterwarnings("ignore", category=DeprecationWarning)

# Scope = what permission we are asking for.
scope = "user-top-read"

auth_manager = SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri=REDIRECT_URI,
    scope=scope,
    open_browser=False 
)

def get_auth_code():
    """
    Guides the user through the authentication process.
    """
    auth_url = auth_manager.get_authorize_url()
    
    print("Please open this URL in your browser:")
    print(auth_url)
    
    print("\nAfter authorizing, copy the full URL from your browser's address bar and paste it here:")
    redirected_url = input("Pasted URL: ")
    
    # Manually parse the URL to find the 'code'
    try:
        parsed_url = urlparse(redirected_url)
        query_params = parse_qs(parsed_url.query)
        
        if 'code' not in query_params:
            print(f"Error: Could not find 'code' parameter in the URL you pasted.")
            return None
            
        return query_params['code'][0] # Get the first code
    except Exception as e:
        print(f"Error parsing pasted URL: {e}")
        return None

def main():
    """
    Main function to get recommendations.
    """
    if CLIENT_ID == "YOUR_CLIENT_ID_GOES_HERE":
        print("Error: Please add your CLIENT_ID and CLIENT_SECRET to the script before running.")
        return

    try:
        # Get the authorization code from the user
        code = get_auth_code()
        if not code:
            return

        # Get the token info
        token_info = auth_manager.get_access_token(code=code, as_dict=True)
        
        # Robustly get the access_token string
        access_token = None
        if isinstance(token_info, dict):
            access_token = token_info.get('access_token')
        elif isinstance(token_info, tuple) and len(token_info) > 0:
            access_token = token_info[0]
        
        if not access_token:
            print(f"Error: Could not find access_token in the token info. Received: {token_info}")
            return
        
        # Create the authenticated Spotify client object
        sp = spotipy.Spotify(auth=access_token)

        print("\n" + "---" * 10)
        print("✅ Successfully authenticated!")
        print("---" * 10 + "\n")

        # --- Get Your Personal Recommendations ---
        
        # 1. Get your top 5 tracks
        top_tracks = sp.current_user_top_tracks(limit=5, time_range='short_term')
        
        if not top_tracks or not top_tracks['items']:
            print("Could not find any top tracks for your account.")
            return

        seed_track_ids = []
        
        print("--- Using your top 5 tracks as seeds: ---")
        for i, track in enumerate(top_tracks['items']):
            print(f" {i+1}. {track['name']} by {track['artists'][0]['name']}")
            seed_track_ids.append(track['id'])
            
        print("\n" + "---" * 10 + "\n")
        
        # 2. Get recommendations based on your #1 top track
        # (Using only the first track is more reliable)
        try:
            recommendations = sp.recommendations(seed_tracks=[seed_track_ids[0]], limit=10)
            
            print("--- Here are 10 recommendations based on your #1 top track! ---")
            for i, track in enumerate(recommendations['tracks']):
                print(f" {i+1}. {track['name']} by {track['artists'][0]['name']}")
                
        except spotipy.exceptions.SpotifyException as e:
            print(f"Spotify API Error: {e}")
            print("This can happen if your top tracks are too obscure or varied for the API to find matches.")

    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()