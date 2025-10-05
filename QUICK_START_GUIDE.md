# Guide d'intégration rapide - Hospital Management API

## 🚀 Démarrage rapide pour l'équipe Frontend

### Étape 1: Configuration initiale

1. **URL de base de l'API:**
   ```
   http://127.0.0.1:8000
   ```

2. **Installation des dépendances React recommandées:**
   ```bash
   npm install axios react-router-dom
   ```

### Étape 2: Configuration Axios (Priorité 1)

Créez le fichier `src/utils/api.js` avec la configuration complète d'Axios incluant la gestion automatique des tokens.

### Étape 3: Implémentation par ordre de priorité

#### 🥇 **Phase 1 - Authentification (Semaine 1)**
- [ ] Login (`POST /api/auth/login/`)
- [ ] Register (`POST /api/auth/register/`)
- [ ] Logout (`POST /api/auth/logout/`)
- [ ] Refresh Token (`POST /api/auth/refresh/`)
- [ ] Profil utilisateur (`GET /api/accounts/me/`)

#### 🥈 **Phase 2 - Gestion des utilisateurs (Semaine 2)**
- [ ] Liste des départements (`GET /api/departments/`)
- [ ] Liste des docteurs (`GET /api/doctors/`)
- [ ] Création de profils docteurs/staff (Admin)

#### 🥉 **Phase 3 - Gestion des patients (Semaine 3)**
- [ ] Liste des patients (`GET /api/patients/`)
- [ ] Création de patients (`POST /api/patients/`)
- [ ] Modification de patients (`PUT /api/patients/{id}/`)

#### 🏆 **Phase 4 - Fonctionnalités avancées (Semaine 4)**
- [ ] Gestion des rendez-vous
- [ ] Gestion des dossiers médicaux
- [ ] Rapports et statistiques

### Étape 4: Structure de dossiers recommandée

```
src/
├── components/
│   ├── auth/
│   │   ├── LoginForm.jsx
│   │   ├── RegisterForm.jsx
│   │   └── ProtectedRoute.jsx
│   ├── patients/
│   │   ├── PatientList.jsx
│   │   ├── PatientForm.jsx
│   │   └── PatientDetail.jsx
│   └── common/
│       ├── Layout.jsx
│       └── Loading.jsx
├── services/
│   ├── authService.js
│   ├── patientService.js
│   └── doctorService.js
├── hooks/
│   ├── useAuth.js
│   └── usePatients.js
├── utils/
│   └── api.js
└── contexts/
    └── AuthContext.js
```

### Étape 5: Points d'attention importants

#### ⚠️ **Gestion des erreurs**
```javascript
// Toujours vérifier response.data.status
if (response.data.status) {
  // Succès - utiliser response.data.data
} else {
  // Erreur - utiliser response.data.error
}
```

#### ⚠️ **Permissions et rôles**
```javascript
// Vérifier le rôle utilisateur avant d'afficher certaines fonctionnalités
const user = JSON.parse(localStorage.getItem('user'));
if (user.role === 'admin') {
  // Afficher les fonctions admin
}
```

#### ⚠️ **Formatage des dates**
```javascript
// Les dates sont au format ISO 8601
"appointment_date": "2024-12-15T10:30:00Z"
```

### Étape 6: Tests recommandés

1. **Tester d'abord avec Postman/Insomnia**
2. **Vérifier l'authentification**
3. **Tester les permissions par rôle**
4. **Valider la gestion des erreurs**

### Étape 7: Checklist avant production

- [ ] Gestion des tokens sécurisée
- [ ] Intercepteurs Axios configurés
- [ ] Gestion des erreurs réseau
- [ ] Loading states sur toutes les requêtes
- [ ] Validation côté client
- [ ] Messages d'erreur utilisateur-friendly

## 📞 Contact Backend

Pour toute question technique :
- Demander les modèles de données complets
- Clarifications sur les permissions
- Ajout de nouveaux endpoints si nécessaire

---

**Conseil:** Commencez par implémenter l'authentification complètement avant de passer aux autres modules. C'est la base de tout le système.