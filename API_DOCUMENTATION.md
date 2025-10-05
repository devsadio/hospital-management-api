# Hospital Management API Documentation

## 📋 Table des matières
1. [Configuration de base](#configuration-de-base)
2. [Format de réponse standardisé](#format-de-réponse-standardisé)
3. [Authentification](#authentification)
4. [Gestion des utilisateurs](#gestion-des-utilisateurs)
5. [Gestion des patients](#gestion-des-patients)
6. [Gestion des docteurs](#gestion-des-docteurs)
7. [Gestion du personnel](#gestion-du-personnel)
8. [Gestion des départements](#gestion-des-départements)
9. [Gestion des rendez-vous](#gestion-des-rendez-vous)
10. [Gestion des dossiers médicaux](#gestion-des-dossiers-médicaux)
11. [Codes d'erreur](#codes-derreur)
12. [Exemples d'intégration React](#exemples-dintégration-react)

---

## 🔧 Configuration de base

### URL de base
```
http://127.0.0.1:8000
```

### Headers requis
```javascript
{
  "Content-Type": "application/json",
  "Authorization": "Bearer <access_token>" // Pour les endpoints protégés
}
```

---

## 📝 Format de réponse standardisé

Toutes les réponses de l'API suivent ce format :

```javascript
{
  "status": boolean,    // true si succès, false si erreur
  "message": string,    // Message en majuscules (ex: "USER_CREATED_SUCCESSFULLY")
  "data": object|null,  // Données de la réponse (null si erreur)
  "error": object|null  // Détails de l'erreur (null si succès)
}
```

### Exemple de succès
```javascript
{
  "status": true,
  "message": "USER_CREATED_SUCCESSFULLY",
  "data": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John"
  },
  "error": null
}
```

### Exemple d'erreur
```javascript
{
  "status": false,
  "message": "VALIDATION_ERROR",
  "data": null,
  "error": {
    "email": ["This field is required."],
    "password": ["This field may not be blank."]
  }
}
```

---

## 🔐 Authentification

### 1. Inscription d'un utilisateur

**POST** `/api/auth/register/`

**Body:**
```javascript
{
  "email": "user@example.com",
  "password": "motdepasse123",
  "first_name": "John",
  "last_name": "Doe",
  "contact_number": "+1234567890"
}
```

**Réponse:**
```javascript
{
  "status": true,
  "message": "USER_REGISTERED_SUCCESSFULLY",
  "data": {
    "user": {
      "id": 1,
      "email": "user@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "contact_number": "+1234567890",
      "is_active": true,
      "is_admin": false
    },
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  },
  "error": null
}
```

### 2. Connexion

**POST** `/api/auth/login/`

**Body:**
```javascript
{
  "email": "user@example.com",
  "password": "motdepasse123"
}
```

**Réponse:**
```javascript
{
  "status": true,
  "message": "LOGIN_SUCCESSFUL",
  "data": {
    "user": {
      "id": 1,
      "email": "user@example.com",
      "first_name": "John",
      "last_name": "Doe",
      "role": "admin" // ou "doctor", "staff", "user"
    },
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  },
  "error": null
}
```

### 3. Rafraîchir le token

**POST** `/api/auth/refresh/`

**Body:**
```javascript
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

**Réponse:**
```javascript
{
  "status": true,
  "message": "TOKEN_REFRESHED_SUCCESSFULLY",
  "data": {
    "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
  },
  "error": null
}
```

### 4. Vérifier le token

**POST** `/api/auth/verify/`
> Requiert un token d'accès valide

**Réponse:**
```javascript
{
  "status": true,
  "message": "TOKEN_VALID",
  "data": {
    "user_id": 1,
    "email": "user@example.com",
    "is_authenticated": true
  },
  "error": null
}
```

### 5. Déconnexion

**POST** `/api/auth/logout/`
> Requiert un token d'accès valide

**Body:**
```javascript
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

---

## 👤 Gestion des utilisateurs

### 1. Profil de l'utilisateur connecté

**GET** `/api/accounts/me/`
> Requiert un token d'accès valide

**Réponse:**
```javascript
{
  "status": true,
  "message": "USER_PROFILE_RETRIEVED_SUCCESSFULLY",
  "data": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "contact_number": "+1234567890",
    "is_active": true,
    "is_admin": false,
    "profile": {
      "type": "doctor", // "doctor", "staff", "admin", "user"
      "details": {
        "id": 1,
        "specialty": "Cardiologie",
        "department": 1,
        "user": {...}
      }
    }
  },
  "error": null
}
```

### 2. Mettre à jour son profil

**PUT** `/api/accounts/update-profile/`
> Requiert un token d'accès valide

**Body:**
```javascript
{
  "first_name": "Jean",
  "last_name": "Dupont",
  "contact_number": "+33123456789"
}
```

### 3. Liste des utilisateurs (Admin seulement)

**GET** `/api/accounts/`
> Requiert un token d'accès valide et rôle admin

### 4. Créer un utilisateur (Admin seulement)

**POST** `/api/accounts/`
> Requiert un token d'accès valide et rôle admin

### 5. Détails d'un utilisateur

**GET** `/api/accounts/{id}/`
> Requiert un token d'accès valide

### 6. Modifier un utilisateur

**PUT** `/api/accounts/{id}/`
> Requiert un token d'accès valide (propriétaire ou admin)

### 7. Supprimer un utilisateur

**DELETE** `/api/accounts/{id}/`
> Requiert un token d'accès valide (propriétaire ou admin)

---

## 🏥 Gestion des patients

### 1. Liste des patients

**GET** `/api/patients/`
> Requiert un token d'accès valide (doctors, staff médical, admin)

**Réponse:**
```javascript
{
  "status": true,
  "message": "PATIENTS_RETRIEVED_SUCCESSFULLY",
  "data": [
    {
      "id": 1,
      "first_name": "Marie",
      "last_name": "Martin",
      "date_of_birth": "1990-05-15",
      "gender": "feminin",
      "address": "123 Rue de la Paix, Paris",
      "emergency_contact": "Pierre Martin - +33123456789",
      "blood_type": "O+"
    }
  ],
  "error": null
}
```

### 2. Créer un patient

**POST** `/api/patients/`
> Requiert un token d'accès valide (doctors, staff médical, admin)

**Body:**
```javascript
{
  "first_name": "Marie",
  "last_name": "Martin",
  "date_of_birth": "1990-05-15",
  "gender": "feminin",
  "address": "123 Rue de la Paix, Paris",
  "emergency_contact": "Pierre Martin - +33123456789",
  "blood_type": "O+"
}
```

### 3. Détails d'un patient

**GET** `/api/patients/{id}/`
> Requiert un token d'accès valide (doctors, staff médical, admin)

### 4. Modifier un patient

**PUT** `/api/patients/{id}/`
> Requiert un token d'accès valide (doctors, staff médical, admin)

### 5. Supprimer un patient

**DELETE** `/api/patients/{id}/`
> Requiert un token d'accès valide (doctors, staff médical, admin)

---

## 👨‍⚕️ Gestion des docteurs

### 1. Liste des docteurs

**GET** `/api/doctors/`
> Requiert un token d'accès valide

**Réponse:**
```javascript
{
  "status": true,
  "message": "DOCTORS_RETRIEVED_SUCCESSFULLY",
  "data": [
    {
      "id": 1,
      "specialty": "Cardiologie",
      "department": 1,
      "user": {
        "id": 2,
        "email": "doctor@example.com",
        "first_name": "Dr. Jean",
        "last_name": "Dubois"
      }
    }
  ],
  "error": null
}
```

### 2. Créer un profil docteur (Admin seulement)

**POST** `/api/doctors/`
> Requiert un token d'accès valide et rôle admin

**Body:**
```javascript
{
  "specialty": "Cardiologie",
  "department": 1,
  "user": 2
}
```

### 3. Détails d'un docteur

**GET** `/api/doctors/{id}/`

### 4. Modifier un docteur (Admin seulement)

**PUT** `/api/doctors/{id}/`

### 5. Supprimer un docteur (Admin seulement)

**DELETE** `/api/doctors/{id}/`

---

## 👩‍💼 Gestion du personnel

### 1. Liste du personnel (Admin seulement)

**GET** `/api/staff/`
> Requiert un token d'accès valide et rôle admin

**Réponse:**
```javascript
{
  "status": true,
  "message": "STAFF_RETRIEVED_SUCCESSFULLY",
  "data": [
    {
      "id": 1,
      "role": "nurse",
      "department": 1,
      "user": {
        "id": 3,
        "email": "nurse@example.com",
        "first_name": "Sophie",
        "last_name": "Laurent"
      }
    }
  ],
  "error": null
}
```

### 2. Créer un profil personnel (Admin seulement)

**POST** `/api/staff/`

**Body:**
```javascript
{
  "role": "nurse",
  "department": 1,
  "user": 3
}
```

### 3-5. Détails/Modifier/Supprimer du personnel (Admin seulement)

**GET/PUT/DELETE** `/api/staff/{id}/`

---

## 🏢 Gestion des départements

### 1. Liste des départements

**GET** `/api/departments/`
> Requiert un token d'accès valide

**Réponse:**
```javascript
{
  "status": true,
  "message": "DEPARTMENTS_RETRIEVED_SUCCESSFULLY",
  "data": [
    {
      "id": 1,
      "name": "Cardiologie",
      "description": "Département spécialisé dans les maladies cardiaques"
    }
  ],
  "error": null
}
```

### 2. Créer un département (Admin seulement)

**POST** `/api/departments/`

**Body:**
```javascript
{
  "name": "Cardiologie",
  "description": "Département spécialisé dans les maladies cardiaques"
}
```

### 3-5. Détails/Modifier/Supprimer un département

**GET** `/api/departments/{id}/` (Tous)
**PUT/DELETE** `/api/departments/{id}/` (Admin seulement)

---

## 📅 Gestion des rendez-vous

### 1. Liste des rendez-vous

**GET** `/api/appointments/`
> Requiert un token d'accès valide

### 2. Créer un rendez-vous

**POST** `/api/appointments/`

**Body:**
```javascript
{
  "patient": 1,
  "doctor": 1,
  "appointment_date": "2024-12-15T10:30:00Z",
  "reason": "Consultation de routine",
  "status": "scheduled"
}
```

### 3-5. Détails/Modifier/Supprimer un rendez-vous

**GET/PUT/DELETE** `/api/appointments/{id}/`

---

## 📋 Gestion des dossiers médicaux

### 1. Liste des dossiers

**GET** `/api/records/`

### 2. Créer un dossier

**POST** `/api/records/`

**Body:**
```javascript
{
  "patient": 1,
  "doctor": 1,
  "diagnosis": "Hypertension artérielle",
  "treatment": "Médicaments antihypertenseurs",
  "notes": "Patient à surveiller régulièrement"
}
```

### 3-5. Détails/Modifier/Supprimer un dossier

**GET/PUT/DELETE** `/api/records/{id}/`

---

## ❌ Codes d'erreur

| Code HTTP | Message | Description |
|-----------|---------|-------------|
| 200 | SUCCESS | Opération réussie |
| 201 | CREATED | Ressource créée |
| 400 | VALIDATION_ERROR | Erreur de validation |
| 401 | UNAUTHORIZED | Token manquant ou invalide |
| 403 | FORBIDDEN | Permissions insuffisantes |
| 404 | NOT_FOUND | Ressource non trouvée |
| 500 | SERVER_ERROR | Erreur serveur |

---

## ⚛️ Exemples d'intégration React

### Configuration Axios

```javascript
// src/utils/api.js
import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Intercepteur pour ajouter le token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Intercepteur pour gérer le refresh token
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    if (error.response?.status === 401) {
      const refreshToken = localStorage.getItem('refresh_token');
      if (refreshToken) {
        try {
          const response = await axios.post(`${API_BASE_URL}/api/auth/refresh/`, {
            refresh: refreshToken
          });
          
          if (response.data.status) {
            localStorage.setItem('access_token', response.data.data.access);
            localStorage.setItem('refresh_token', response.data.data.refresh);
            
            // Retry la requête originale
            error.config.headers.Authorization = `Bearer ${response.data.data.access}`;
            return api.request(error.config);
          }
        } catch (refreshError) {
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
          window.location.href = '/login';
        }
      }
    }
    return Promise.reject(error);
  }
);

export default api;
```

### Service d'authentification

```javascript
// src/services/authService.js
import api from '../utils/api';

export const authService = {
  async login(email, password) {
    try {
      const response = await api.post('/api/auth/login/', {
        email,
        password
      });
      
      if (response.data.status) {
        localStorage.setItem('access_token', response.data.data.access);
        localStorage.setItem('refresh_token', response.data.data.refresh);
        localStorage.setItem('user', JSON.stringify(response.data.data.user));
        return response.data;
      }
      throw new Error(response.data.message);
    } catch (error) {
      throw error.response?.data || error;
    }
  },

  async register(userData) {
    try {
      const response = await api.post('/api/auth/register/', userData);
      
      if (response.data.status) {
        localStorage.setItem('access_token', response.data.data.access);
        localStorage.setItem('refresh_token', response.data.data.refresh);
        localStorage.setItem('user', JSON.stringify(response.data.data.user));
        return response.data;
      }
      throw new Error(response.data.message);
    } catch (error) {
      throw error.response?.data || error;
    }
  },

  async logout() {
    try {
      const refreshToken = localStorage.getItem('refresh_token');
      await api.post('/api/auth/logout/', {
        refresh: refreshToken
      });
    } finally {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user');
    }
  },

  async getProfile() {
    try {
      const response = await api.get('/api/accounts/me/');
      return response.data;
    } catch (error) {
      throw error.response?.data || error;
    }
  }
};
```

### Hook personnalisé

```javascript
// src/hooks/useAuth.js
import { useState, useEffect, createContext, useContext } from 'react';
import { authService } from '../services/authService';

const AuthContext = createContext();

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem('access_token');
    const userData = localStorage.getItem('user');
    
    if (token && userData) {
      setUser(JSON.parse(userData));
    }
    setLoading(false);
  }, []);

  const login = async (email, password) => {
    setLoading(true);
    try {
      const response = await authService.login(email, password);
      setUser(response.data.user);
      return response;
    } finally {
      setLoading(false);
    }
  };

  const logout = async () => {
    await authService.logout();
    setUser(null);
  };

  const value = {
    user,
    login,
    logout,
    loading,
    isAuthenticated: !!user
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};
```

### Composant de connexion

```javascript
// src/components/LoginForm.jsx
import React, { useState } from 'react';
import { useAuth } from '../hooks/useAuth';

const LoginForm = () => {
  const [formData, setFormData] = useState({
    email: '',
    password: ''
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const { login } = useAuth();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      await login(formData.email, formData.password);
      // Redirection sera gérée par le routing
    } catch (err) {
      setError(err.message || 'Erreur de connexion');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  return (
    <form onSubmit={handleSubmit}>
      <div>
        <label>Email:</label>
        <input
          type="email"
          name="email"
          value={formData.email}
          onChange={handleChange}
          required
        />
      </div>
      
      <div>
        <label>Mot de passe:</label>
        <input
          type="password"
          name="password"
          value={formData.password}
          onChange={handleChange}
          required
        />
      </div>

      {error && <div style={{color: 'red'}}>{error}</div>}
      
      <button type="submit" disabled={loading}>
        {loading ? 'Connexion...' : 'Se connecter'}
      </button>
    </form>
  );
};

export default LoginForm;
```

### Service pour les patients

```javascript
// src/services/patientService.js
import api from '../utils/api';

export const patientService = {
  async getPatients() {
    try {
      const response = await api.get('/api/patients/');
      return response.data;
    } catch (error) {
      throw error.response?.data || error;
    }
  },

  async createPatient(patientData) {
    try {
      const response = await api.post('/api/patients/', patientData);
      return response.data;
    } catch (error) {
      throw error.response?.data || error;
    }
  },

  async updatePatient(id, patientData) {
    try {
      const response = await api.put(`/api/patients/${id}/`, patientData);
      return response.data;
    } catch (error) {
      throw error.response?.data || error;
    }
  },

  async deletePatient(id) {
    try {
      const response = await api.delete(`/api/patients/${id}/`);
      return response.data;
    } catch (error) {
      throw error.response?.data || error;
    }
  }
};
```

---

## 📞 Support

Pour toute question sur l'API, contactez l'équipe de développement backend.

**Version de l'API:** 1.0.0  
**Dernière mise à jour:** {{ current_date }}