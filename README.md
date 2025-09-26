# ✈️ Django Flight Routes System

This project is a **Django web application** built as part of a machine test.  
It manages **airports and their routes** and provides features to search and analyze routes based on position and duration.  

---

## 🚀 Features Implemented

### 1. Find the Nth Left or Right Node in an Airport Route
- Users can search for a specific airport in a route based on **position from left or right**.  
- Example:  
  Route: `A → B → C → D → E`  
  - 2nd from Left → `B`  
  - 2nd from Right → `D`

---

### 2. Find the Longest Node Based on Duration
- The system finds the **airport route segment with the maximum duration**.  
- If multiple routes share the same longest duration, they are all displayed.  

---

### 3. Find the Shortest Route Between Two Airports
- Users can select two airports.  
- The system checks all available routes that include both airports.  
- For each route:
  - It finds the positions of the two airports.  
  - Calculates the **total duration of all route segments between them**.  
- The **shortest duration path** is displayed.  

---

## 🛠️ Models

### Airport
Represents an airport with details:
- `code` (unique, e.g., `DEL`, `LAX`)
- `name`, `city`, `country`
- Auto timestamps

### AirportRoute
Represents a **segment in a route**:
- `route_name` → groups multiple airports into one route  
- `airport_code` → the airport at this position  
- `position` → sequence in the route (1st, 2nd, …)  
- `duration` → travel duration (in minutes)  
- Ensures each position in a route is unique  

---

## 📑 Views

- **`search_nth_node`** → Handles Question 1 (Nth Left/Right node search).  
- **`longest_duration_node`** → Handles Question 2 (Find longest duration segment).  
- **`shortest_route_between_airports`** → Handles Question 3 (Find shortest path between two airports).  

---

## 📋 Forms

- **`RouteSearchForm`** → For Nth node search (route name, position, direction).  
- **`ShortestRouteForm`** → For shortest path search (from airport, to airport).  

---

## ⚡ How It Works

1. **Admin Setup**
   - Add airports (`Airport` model).  
   - Add routes (`AirportRoute` model) with route name, position, and duration.  

2. **User Actions**
   - Use the search form to find Nth nodes.  
   - View longest route segment.  
   - Find shortest path between two airports.  

3. **Templates**
   - Each view returns results to a simple HTML template under `routes/`.  

---

## ▶️ Running the Project

1. Clone this project and navigate to the folder.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
