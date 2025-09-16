import json
from typing import List, Dict, Optional

class TouristPlacesAgent:
    def __init__(self):
        pass
        
    def get_tourist_places(self, location: str) -> Dict:
        try:
            places = self._fetch_tourist_data(location)
            return {
                "status": "success",
                "location": location,
                "tourist_places": places,
                "total_places": len(places)
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Failed to fetch tourist places for {location}: {str(e)}"
            }
    
    def _fetch_tourist_data(self, location: str) -> List[Dict]:
        tourist_places = {
            "paris": [
                {"name": "Eiffel Tower", "type": "Monument", "rating": 4.6, "description": "Iconic iron lattice tower"},
                {"name": "Louvre Museum", "type": "Museum", "rating": 4.5, "description": "World's largest art museum"},
                {"name": "Notre-Dame Cathedral", "type": "Religious Site", "rating": 4.4, "description": "Medieval Catholic cathedral"},
                {"name": "Arc de Triomphe", "type": "Monument", "rating": 4.5, "description": "Famous triumphal arch"},
                {"name": "Champs-Élysées", "type": "Street", "rating": 4.2, "description": "Famous avenue for shopping"}
            ],
            "london": [
                {"name": "Big Ben", "type": "Monument", "rating": 4.5, "description": "Iconic clock tower"},
                {"name": "Tower of London", "type": "Historic Site", "rating": 4.4, "description": "Historic castle and fortress"},
                {"name": "British Museum", "type": "Museum", "rating": 4.6, "description": "World-famous museum"},
                {"name": "London Eye", "type": "Attraction", "rating": 4.3, "description": "Giant observation wheel"},
                {"name": "Buckingham Palace", "type": "Palace", "rating": 4.2, "description": "Royal residence"}
            ],
            "tokyo": [
                {"name": "Senso-ji Temple", "type": "Religious Site", "rating": 4.3, "description": "Ancient Buddhist temple"},
                {"name": "Tokyo Skytree", "type": "Observation Deck", "rating": 4.2, "description": "Tallest tower in Japan"},
                {"name": "Shibuya Crossing", "type": "Attraction", "rating": 4.1, "description": "World's busiest pedestrian crossing"},
                {"name": "Meiji Shrine", "type": "Religious Site", "rating": 4.4, "description": "Shinto shrine"},
                {"name": "Tsukiji Outer Market", "type": "Market", "rating": 4.3, "description": "Famous fish market"}
            ],
            "new york": [
                {"name": "Statue of Liberty", "type": "Monument", "rating": 4.5, "description": "Symbol of freedom"},
                {"name": "Central Park", "type": "Park", "rating": 4.6, "description": "Large public park"},
                {"name": "Times Square", "type": "Attraction", "rating": 4.2, "description": "Commercial intersection"},
                {"name": "Empire State Building", "type": "Skyscraper", "rating": 4.4, "description": "Art Deco skyscraper"},
                {"name": "Brooklyn Bridge", "type": "Bridge", "rating": 4.5, "description": "Historic suspension bridge"}
            ],
            "india": [
                {"name": "Taj Mahal", "type": "Monument", "rating": 4.7, "description": "Ivory-white marble mausoleum"},
                {"name": "Red Fort", "type": "Historic Site", "rating": 4.3, "description": "Mughal fortified palace"},
                {"name": "Gateway of India", "type": "Monument", "rating": 4.2, "description": "Arch monument"},
                {"name": "Hawa Mahal", "type": "Palace", "rating": 4.1, "description": "Palace of winds"},
                {"name": "India Gate", "type": "Monument", "rating": 4.3, "description": "War memorial"}
            ],
            "mumbai": [
                {"name": "Gateway of India", "type": "Monument", "rating": 4.2, "description": "Iconic arch monument"},
                {"name": "Marine Drive", "type": "Promenade", "rating": 4.4, "description": "Curved boulevard along coast"},
                {"name": "Elephanta Caves", "type": "Historic Site", "rating": 4.1, "description": "Ancient rock-cut caves"},
                {"name": "Chhatrapati Shivaji Terminus", "type": "Railway Station", "rating": 4.3, "description": "Historic railway station"},
                {"name": "Juhu Beach", "type": "Beach", "rating": 3.9, "description": "Popular beach destination"}
            ]
        }
        
        location_lower = location.lower().strip()
        
        if location_lower in tourist_places:
            return tourist_places[location_lower]

        return [
            {"name": f"Popular destination in {location}", "type": "General", "rating": 4.0, 
             "description": "Tourist attraction (limited data available)"}
        ]
    
    def format_response(self, data: Dict) -> str:
        if data["status"] == "error":
            return f"❌ Error: {data['message']}"
        
        result = f"🏛️ Tourist Places in {data['location'].title()}\n"
        result += f"📍 Found {data['total_places']} attractions:\n\n"
        
        for i, place in enumerate(data["tourist_places"], 1):
            result += f"{i}. {place['name']}\n"
            result += f"   Type: {place['type']}\n"
            result += f"   Rating: ⭐ {place['rating']}/5.0\n"
            result += f"   Description: {place['description']}\n\n"
        
        return result