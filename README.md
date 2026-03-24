1) faire un uv sync
2) builder le projet
    ```
    docker build -t mon-api-python .
    ```
3) Lancer le conteneur
    ```bash
    docker run -d -p 8000:8000 --name mon-api-instance mon-api-python
    ```
    explications :
        d : Lance le conteneur en arrière-plan (detached).
        -p 8000:8000 : Redirige le port 8000 de votre machine vers le port 8000 du conteneur.
        --name mon-api-instance : Donne un nom explicite au conteneur pour le manipuler plus facilement par la suite (arrêt, redémarrage).
        mon-api-python : Le nom de l'image que vous avez construite à l'étape 2.

4) Lancer la stack complète avec Docker Compose
Pour orchestrer l'API et Uptime Kuma ensemble, nous utilisons le fichier `docker-compose.yml`.
Utiliser Docker Compose. Cela vous permettra de lancer à la fois votre API et l'outil de monitoring (Uptime Kuma) sur le même réseau, comme défini dans votre fichier docker-compose.yml.

Supprimez d'abord le conteneur manuel pour libérer le port 8000 :
```bash
docker rm -f mon-api-instance
```

Lancez ensuite les services :
```bash
docker compose up -d
```
On aurait pu lancer cette commande dès le début (à la place des étapes 2 et 3). +> Comme le fichier docker-compose.yml contient l'instruction build: ., la commande docker compose up -d --build suffit à construire l'image et lancer tous les services en une seule fois.

5) Configuration du monitoring

- Accédez à Uptime Kuma : http://localhost:3001
- Créez un compte administrateur.(exemple nicolas/nico1975/nico1975)
- Cliquez sur le bouton vert **"Ajouter une sonde"** (Add New Monitor) en haut à gauche.
  C'est ici que nous allons connecter Uptime Kuma à votre API Python.
- Configurez la sonde pour surveiller votre API :
    - **Type de sonde** : HTTP(s)
    - **Nom** : API Health Check
    - **URL** : `http://fastapi_app:8000/health`
    - Laissez les autres options par défaut et cliquez sur **Enregistrer** (Save) tout en bas.

    > **Pourquoi cette URL ?**
    > Comme Uptime Kuma et l'API sont sur le même réseau Docker (`monitor_network`), Kuma ne peut pas utiliser `localhost` (qui serait lui-même). Il doit utiliser le **nom du conteneur** cible (dans docker-compose.yml), ici `fastapi_app`.
    Si on avait mis localhost, Uptime Kuma aurait essayé de se contacter lui-même sur le port 8000 et aurait échoué.

-Vérification
Si la barre devient verte ("Up"), c'est gagné ! Uptime Kuma communique bien avec votre API.

Pour voir les requêtes arriver en temps réel sur votre API, vous pouvez regarder les logs dans votre terminal :
```bash
docker compose logs -f app
```

6) Configurer les notifications Discord +Pour être alerté quand l'API tombe, nous allons utiliser un Webhook Discord. + +1. Allez dans Paramètres (Settings) -> Notifications. +2. Cliquez sur Configurer une notification (Setup Notification). +3. Remplissez le formulaire :

Type de notification : Discord
Nom (Friendly Name) : Mon Alerte Discord
URL du Webhook Discord : https://discord.com/api/webhooks/1483569054072443120/c4p9k-b2Z3_t5NU9Q9GrELCRRVkimnVKe66w20XJVa4oPnXRVClVD156g3QfbhRs7946
Cliquez sur Tester pour vérifier que vous recevez bien un message sur Discord.
Cliquez sur Enregistrer (Save).
+4. Associer la notification à votre sonde :

Retournez sur le Tableau de bord (Dashboard).
Cliquez sur le bouton Modifier (Edit) à côté de votre sonde "API Health Check" (l'icône crayon).
À droite, dans la section "Notifications", activez l'interrupteur pour "Mon Alerte Discord".
Cliquez sur Enregistrer en bas de page.

sur docker arreter le conteneur fastapi et voir si on a l alerte sur discord dans le salon du webhook discord