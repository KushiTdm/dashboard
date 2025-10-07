# 🚀 Configuration Supabase + Prisma pour Travel Dashboard

## Étape 1: Créer un projet Supabase

1. Allez sur [https://supabase.com](https://supabase.com)
2. Créez un compte ou connectez-vous
3. Cliquez sur "New Project"
4. Remplissez les informations:
   - **Name**: travel-dashboard (ou votre choix)
   - **Database Password**: Créez un mot de passe fort (NOTEZ-LE!)
   - **Region**: Choisissez la région la plus proche
5. Cliquez sur "Create new project" et attendez quelques minutes

## Étape 2: Récupérer les informations de connexion

1. Dans votre projet Supabase, allez dans **Settings** > **Database**
2. Trouvez la section "Connection string"
3. Copiez l'URL de connexion (mode "URI"):
   ```
   postgresql://postgres.[project-ref]:[YOUR-PASSWORD]@aws-0-eu-central-1.pooler.supabase.com:5432/postgres
   ```
4. Remplacez `[YOUR-PASSWORD]` par le mot de passe que vous avez créé

5. Allez dans **Settings** > **API**
6. Copiez:
   - **Project URL**: `https://[project-ref].supabase.co`
   - **anon public key**: La clé publique anonyme
   - **service_role key**: La clé de service (GARDEZ-LA SECRÈTE!)

## Étape 3: Configurer le Backend

1. Copiez le fichier d'exemple:
   ```bash
   cd /app/backend
   cp .env.example .env
   ```

2. Éditez `/app/backend/.env` et remplissez:
   ```env
   DATABASE_URL="postgresql://postgres.[project-ref]:[YOUR-PASSWORD]@aws-0-eu-central-1.pooler.supabase.com:5432/postgres"
   SUPABASE_URL="https://[project-ref].supabase.co"
   SUPABASE_KEY="[YOUR-ANON-KEY]"
   SUPABASE_SERVICE_KEY="[YOUR-SERVICE-ROLE-KEY]"
   ```

## Étape 4: Générer et appliquer le schéma Prisma

1. Générer le client Prisma:
   ```bash
   cd /app/backend
   prisma generate
   ```

2. Créer les tables dans Supabase:
   ```bash
   prisma db push
   ```

3. Vérifier que les tables sont créées:
   - Allez dans Supabase Dashboard > **Table Editor**
   - Vous devriez voir: Destination, Flight, CostOfLiving, Analytics

## Étape 5: Peupler la base de données

1. Lancer le script de seed:
   ```bash
   cd /app/backend
   python seed.py
   ```

2. Vérifier dans Supabase:
   - **Destination**: 8 destinations
   - **Flight**: 5 vols
   - **CostOfLiving**: ~36 entrées
   - **Analytics**: 1 entrée

## Étape 6: Configurer le Frontend

1. Copiez le fichier d'exemple:
   ```bash
   cd /app/frontend
   cp .env.example .env
   ```

2. Éditez `/app/frontend/.env`:
   ```env
   REACT_APP_BACKEND_URL="https://travel-dash-4.preview.emergentagent.com"
   REACT_APP_SUPABASE_URL="https://[project-ref].supabase.co"
   REACT_APP_SUPABASE_ANON_KEY="[YOUR-ANON-KEY]"
   ```

## Étape 7: Démarrer l'application

1. Redémarrer le backend:
   ```bash
   sudo supervisorctl restart backend
   ```

2. Le frontend devrait automatiquement se recharger

## Vérification

1. Testez l'API:
   ```bash
   curl http://localhost:8001/api/health
   ```

2. Testez les destinations:
   ```bash
   curl http://localhost:8001/api/destinations
   ```

3. Ouvrez le frontend dans votre navigateur et vérifiez que les données s'affichent

## Troubleshooting

### Erreur de connexion Prisma
- Vérifiez que le DATABASE_URL est correct
- Vérifiez que votre IP est autorisée dans Supabase (Settings > Database > Connection pooling)

### Tables non créées
- Relancez `prisma db push`
- Vérifiez les logs: `tail -f /var/log/supervisor/backend.err.log`

### Données non affichées
- Vérifiez que le seed a fonctionné: `python seed.py`
- Vérifiez dans Supabase Table Editor
- Vérifiez les logs du backend

## Commandes Prisma utiles

```bash
# Générer le client
prisma generate

# Créer/mettre à jour les tables
prisma db push

# Ouvrir Prisma Studio (interface graphique)
prisma studio

# Créer une migration
prisma migrate dev --name init

# Réinitialiser la base de données
prisma migrate reset
```

## Structure de la base de données

### Destination
- id (UUID)
- name, country
- lat, lng
- popularity, averageCost
- monthlyRent, foodCost, transportCost
- imageUrl, description
- relations: flights[], costs[]

### Flight
- id (UUID)
- destinationId (FK)
- origin, airline
- price, duration, stops
- departureTime, arrivalTime
- isDirect

### CostOfLiving
- id (UUID)
- destinationId (FK)
- category, itemName
- cost, currency

### Analytics
- id (UUID)
- totalDestinations, totalFlights
- avgFlightPrice
- mostPopularDestination
