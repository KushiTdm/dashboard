# 🌍 Travel & Booking Analytics Dashboard

Dashboard d'analyse de voyages moderne avec React, FastAPI, Prisma et Supabase.

## 📋 Vue d'ensemble

Application full-stack complète avec:
- **Frontend React** moderne et animé
- **Backend FastAPI** structuré (MVC)
- **Prisma ORM** pour PostgreSQL
- **Supabase** comme BaaS
- **Architecture Services/Controllers/Routes**

## 🚀 Démarrage rapide

### 1. Configuration Supabase

Consultez [SUPABASE_SETUP.md](./SUPABASE_SETUP.md) pour:
- Créer un projet Supabase
- Récupérer les identifiants
- Configurer la base de données

### 2. Configuration Backend

```bash
cd /app/backend
cp .env.example .env
# Éditer .env avec vos identifiants Supabase

# Générer Prisma et créer les tables
prisma generate
prisma db push

# Peupler la base de données
python seed.py
```

### 3. Configuration Frontend

```bash
cd /app/frontend
cp .env.example .env
# Éditer .env avec votre backend URL
```

### 4. Démarrer les services

```bash
# Redémarrer tout avec supervisor
sudo supervisorctl restart all

# Vérifier l'état
sudo supervisorctl status
```

## 📁 Structure Backend (Nouvelle)

```
backend/
├── prisma/
│   └── schema.prisma          # Schéma DB (Destination, Flight, CostOfLiving)
├── services/                  # Logique métier
│   ├── destination_service.py
│   ├── flight_service.py
│   └── cost_service.py
├── controllers/               # Gestion des réponses
│   ├── destination_controller.py
│   ├── flight_controller.py
│   └── cost_controller.py
├── routes/                    # Endpoints API
│   ├── destination_routes.py
│   ├── flight_routes.py
│   └── cost_routes.py
├── server_new.py             # Application FastAPI avec Prisma
├── seed.py                   # Script de seed
└── .env                      # Variables d'environnement
```

## 🔌 API Endpoints principaux

```
GET /api/destinations          # Toutes les destinations
GET /api/destinations/top      # Top destinations
GET /api/flights/cheapest      # Vols les moins chers
GET /api/costs/destination/:id # Coûts par destination
GET /api/health                # Health check
```

Documentation complète: http://localhost:8001/docs

## 🎨 Frontend amélioré

- Intégration API complète
- Composants LoadingSpinner et ErrorMessage
- Hook useAPI pour les appels API
- Fallback automatique sur mock data
- Design amélioré avec compteurs et statistiques

## 📚 Fichiers de configuration

- `/app/backend/.env.example` - Variables backend à remplir
- `/app/frontend/.env.example` - Variables frontend à remplir
- `/app/SUPABASE_SETUP.md` - Guide complet Supabase
- `/app/contracts.md` - Contrats API (pour référence)

## 🛠️ Commandes utiles

```bash
# Prisma
cd backend
prisma generate       # Générer le client
prisma db push        # Appliquer le schéma
prisma studio         # Interface graphique DB
python seed.py        # Peupler la DB

# Supervisor
sudo supervisorctl restart backend
sudo supervisorctl restart frontend
sudo supervisorctl tail backend
```

## ✅ Checklist de déploiement

- [ ] Créer projet Supabase
- [ ] Copier et remplir `/app/backend/.env`
- [ ] Copier et remplir `/app/frontend/.env`
- [ ] Exécuter `prisma generate`
- [ ] Exécuter `prisma db push`
- [ ] Exécuter `python seed.py`
- [ ] Redémarrer les services
- [ ] Tester http://localhost:8001/api/health
- [ ] Tester http://localhost:3000

## 🐛 Dépannage

**Backend ne démarre pas**:
```bash
tail -f /var/log/supervisor/backend.err.log
```

**Prisma erreur de connexion**:
- Vérifier DATABASE_URL dans .env
- Tester: `prisma db push`

**Frontend ne charge pas les données**:
- Vérifier REACT_APP_BACKEND_URL
- Tester: `curl http://localhost:8001/api/health`

## 📦 Technologies

**Backend**: FastAPI • Prisma • Supabase • PostgreSQL  
**Frontend**: React 19 • TailwindCSS • GSAP • Recharts • Leaflet

---

Pour plus de détails, consultez:
- [SUPABASE_SETUP.md](./SUPABASE_SETUP.md) - Guide complet
- [contracts.md](./contracts.md) - Documentation API
