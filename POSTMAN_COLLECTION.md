# Collection Postman - Hospital Management API

## Import dans Postman

Copiez ce JSON dans Postman : File > Import > Raw Text

```json
{
  "info": {
    "name": "Hospital Management API",
    "description": "Collection complète pour tester l'API Hospital Management",
    "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
  },
  "variable": [
    {
      "key": "base_url",
      "value": "http://127.0.0.1:8000"
    },
    {
      "key": "access_token",
      "value": ""
    },
    {
      "key": "refresh_token",
      "value": ""
    }
  ],
  "item": [
    {
      "name": "Authentication",
      "item": [
        {
          "name": "Register",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"email\": \"test@example.com\",\n  \"password\": \"motdepasse123\",\n  \"first_name\": \"Test\",\n  \"last_name\": \"User\",\n  \"contact_number\": \"+33123456789\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/auth/register/",
              "host": ["{{base_url}}"],
              "path": ["api", "auth", "register", ""]
            }
          },
          "event": [
            {
              "listen": "test",
              "script": {
                "exec": [
                  "if (pm.response.json().status) {",
                  "  pm.collectionVariables.set('access_token', pm.response.json().data.access);",
                  "  pm.collectionVariables.set('refresh_token', pm.response.json().data.refresh);",
                  "}"
                ]
              }
            }
          ]
        },
        {
          "name": "Login",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"email\": \"test@example.com\",\n  \"password\": \"motdepasse123\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/auth/login/",
              "host": ["{{base_url}}"],
              "path": ["api", "auth", "login", ""]
            }
          },
          "event": [
            {
              "listen": "test",
              "script": {
                "exec": [
                  "if (pm.response.json().status) {",
                  "  pm.collectionVariables.set('access_token', pm.response.json().data.access);",
                  "  pm.collectionVariables.set('refresh_token', pm.response.json().data.refresh);",
                  "}"
                ]
              }
            }
          ]
        },
        {
          "name": "Refresh Token",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"refresh\": \"{{refresh_token}}\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/auth/refresh/",
              "host": ["{{base_url}}"],
              "path": ["api", "auth", "refresh", ""]
            }
          },
          "event": [
            {
              "listen": "test",
              "script": {
                "exec": [
                  "if (pm.response.json().status) {",
                  "  pm.collectionVariables.set('access_token', pm.response.json().data.access);",
                  "  pm.collectionVariables.set('refresh_token', pm.response.json().data.refresh);",
                  "}"
                ]
              }
            }
          ]
        },
        {
          "name": "Verify Token",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/auth/verify/",
              "host": ["{{base_url}}"],
              "path": ["api", "auth", "verify", ""]
            }
          }
        },
        {
          "name": "Logout",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"refresh\": \"{{refresh_token}}\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/auth/logout/",
              "host": ["{{base_url}}"],
              "path": ["api", "auth", "logout", ""]
            }
          }
        }
      ]
    },
    {
      "name": "Users",
      "item": [
        {
          "name": "My Profile",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/accounts/me/",
              "host": ["{{base_url}}"],
              "path": ["api", "accounts", "me", ""]
            }
          }
        },
        {
          "name": "Update Profile",
          "request": {
            "method": "PUT",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"first_name\": \"Nouveau Nom\",\n  \"last_name\": \"Nouveau Prénom\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/accounts/update-profile/",
              "host": ["{{base_url}}"],
              "path": ["api", "accounts", "update-profile", ""]
            }
          }
        },
        {
          "name": "List Users (Admin)",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/accounts/",
              "host": ["{{base_url}}"],
              "path": ["api", "accounts", ""]
            }
          }
        }
      ]
    },
    {
      "name": "Patients",
      "item": [
        {
          "name": "List Patients",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/patients/",
              "host": ["{{base_url}}"],
              "path": ["api", "patients", ""]
            }
          }
        },
        {
          "name": "Create Patient",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"first_name\": \"Marie\",\n  \"last_name\": \"Martin\",\n  \"date_of_birth\": \"1990-05-15\",\n  \"gender\": \"feminin\",\n  \"address\": \"123 Rue de la Paix, Paris\",\n  \"emergency_contact\": \"Pierre Martin - +33123456789\",\n  \"blood_type\": \"O+\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/patients/",
              "host": ["{{base_url}}"],
              "path": ["api", "patients", ""]
            }
          }
        },
        {
          "name": "Get Patient",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/patients/1/",
              "host": ["{{base_url}}"],
              "path": ["api", "patients", "1", ""]
            }
          }
        },
        {
          "name": "Update Patient",
          "request": {
            "method": "PUT",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"first_name\": \"Marie\",\n  \"last_name\": \"Dupont\",\n  \"date_of_birth\": \"1990-05-15\",\n  \"gender\": \"feminin\",\n  \"address\": \"456 Avenue des Champs, Lyon\",\n  \"emergency_contact\": \"Pierre Dupont - +33987654321\",\n  \"blood_type\": \"O+\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/patients/1/",
              "host": ["{{base_url}}"],
              "path": ["api", "patients", "1", ""]
            }
          }
        },
        {
          "name": "Delete Patient",
          "request": {
            "method": "DELETE",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/patients/1/",
              "host": ["{{base_url}}"],
              "path": ["api", "patients", "1", ""]
            }
          }
        }
      ]
    },
    {
      "name": "Doctors",
      "item": [
        {
          "name": "List Doctors",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/doctors/",
              "host": ["{{base_url}}"],
              "path": ["api", "doctors", ""]
            }
          }
        },
        {
          "name": "Create Doctor (Admin)",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"specialty\": \"Cardiologie\",\n  \"department\": 1,\n  \"user\": 2\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/doctors/",
              "host": ["{{base_url}}"],
              "path": ["api", "doctors", ""]
            }
          }
        }
      ]
    },
    {
      "name": "Departments",
      "item": [
        {
          "name": "List Departments",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/departments/",
              "host": ["{{base_url}}"],
              "path": ["api", "departments", ""]
            }
          }
        },
        {
          "name": "Create Department (Admin)",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"name\": \"Cardiologie\",\n  \"description\": \"Département spécialisé dans les maladies cardiaques\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/departments/",
              "host": ["{{base_url}}"],
              "path": ["api", "departments", ""]
            }
          }
        }
      ]
    },
    {
      "name": "Appointments",
      "item": [
        {
          "name": "List Appointments",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/appointments/",
              "host": ["{{base_url}}"],
              "path": ["api", "appointments", ""]
            }
          }
        },
        {
          "name": "Create Appointment",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"patient\": 1,\n  \"doctor\": 1,\n  \"appointment_date\": \"2024-12-15T10:30:00Z\",\n  \"reason\": \"Consultation de routine\",\n  \"status\": \"scheduled\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/appointments/",
              "host": ["{{base_url}}"],
              "path": ["api", "appointments", ""]
            }
          }
        }
      ]
    },
    {
      "name": "Medical Records",
      "item": [
        {
          "name": "List Medical Records",
          "request": {
            "method": "GET",
            "header": [
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "url": {
              "raw": "{{base_url}}/api/records/",
              "host": ["{{base_url}}"],
              "path": ["api", "records", ""]
            }
          }
        },
        {
          "name": "Create Medical Record",
          "request": {
            "method": "POST",
            "header": [
              {
                "key": "Content-Type",
                "value": "application/json"
              },
              {
                "key": "Authorization",
                "value": "Bearer {{access_token}}"
              }
            ],
            "body": {
              "mode": "raw",
              "raw": "{\n  \"patient\": 1,\n  \"doctor\": 1,\n  \"diagnosis\": \"Hypertension artérielle\",\n  \"treatment\": \"Médicaments antihypertenseurs\",\n  \"notes\": \"Patient à surveiller régulièrement\"\n}"
            },
            "url": {
              "raw": "{{base_url}}/api/records/",
              "host": ["{{base_url}}"],
              "path": ["api", "records", ""]
            }
          }
        }
      ]
    }
  ]
}
```

## Instructions d'utilisation

1. **Importez la collection** dans Postman
2. **Commencez par Register ou Login** pour obtenir les tokens
3. **Les tokens sont automatiquement sauvegardés** dans les variables de collection
4. **Testez les autres endpoints** dans l'ordre suggéré

## Variables de collection configurées

- `base_url`: URL de base de l'API
- `access_token`: Token d'accès (mis à jour automatiquement)
- `refresh_token`: Token de rafraîchissement (mis à jour automatiquement)

## Ordre de test recommandé

1. **Authentication** → Register → Login
2. **Users** → My Profile
3. **Departments** → List (puis Create si admin)
4. **Patients** → List → Create → Get → Update
5. **Doctors** → List
6. **Appointments** → List → Create
7. **Medical Records** → List → Create