# Hadoop MapReduce — WordCount en Java et visualisation des ventes

## Description

Projet d'apprentissage **Hadoop MapReduce** (Hadoop 3.x, cluster Docker) contenant :

* Un job **MapReduce en Java** : `WordCountBasic.java`, l'exemple classique de
  comptage de mots — le Mapper émet chaque mot avec la valeur 1, le Reducer
  somme les occurrences. Le journal `Windows PowerShell hadoop commande.txt`
  montre une exécution réelle de cet exercice sur le cluster Docker.
* Les données d'un exercice de ventes : `sales.csv` (ventes) et `revenue.csv`
  (revenu total par produit, résultat déjà calculé).
* Un script **Python** de visualisation : `scrript_analyse/main.py` lit
  `revenue.csv` et affiche le tableau ainsi qu'un graphique du revenu par
  produit (pandas, matplotlib, seaborn).

⚠️ Le job Java qui a produit `revenue.csv` à partir de `sales.csv` n'est pas
inclus dans ce dépôt : seul le WordCount Java est fourni. Le revenu par
produit est uniquement visualisé côté Python.

## Technologies

* Java 8+
* Hadoop 3.x (HDFS, MapReduce)
* Docker Compose : cluster bde2020 (namenode, 2 datanodes, zookeeper, postgres)
* Python 3 (pandas, matplotlib, seaborn) pour la visualisation

## Structure du projet

```
Hadoop-MapReduce/
├── WordCountBasic.java                  # Job MapReduce WordCount
├── WordCount_Basique/
│   └── WordCountBasic.java              # Copie du même exemple
├── config/                              # core-site.xml, hdfs-site.xml
├── docker-compose.yml                   # Cluster Hadoop de test
├── sales.csv                            # Données de ventes
├── revenue.csv                          # Revenu total par produit (résultat)
├── scrript_analyse/
│   ├── main.py                          # Visualisation du revenu par produit
│   └── requirements.txt
├── Windows PowerShell hadoop commande.txt  # Journal d'exécution réel
└── README.md
```

## Instructions pour exécuter

### 1. Démarrer le cluster Hadoop (Docker)

```bash
docker compose up -d
docker exec -it namenode bash
```

### 2. Copier un fichier texte dans HDFS

```bash
hdfs dfs -mkdir -p /input
hdfs dfs -put input.txt /input/
```

### 3. Compiler le WordCount et créer le JAR

```bash
javac -cp $(hadoop classpath) WordCountBasic.java
jar -cvf wordcount.jar WordCountBasic*.class
```

### 4. Lancer le job WordCount

```bash
hadoop jar wordcount.jar WordCountBasic /input/input.txt /output/wordcount
hdfs dfs -cat /output/wordcount/part-r-00000
```

### 5. Visualiser le revenu par produit (Python)

```bash
pip install -r scrript_analyse/requirements.txt
python scrript_analyse/main.py
```

Le script lit `revenue.csv` (à la racine du dépôt) et affiche le tableau des
revenus par produit ainsi qu'un graphique en barres. Résultat contenu dans
`revenue.csv` :

```
P100    899.97
P200    249.95
P300    49.95
```

## Remarques

* Le projet peut être étendu : écrire le job MapReduce Java qui calcule le
  revenu par produit depuis `sales.csv` (mapper : émettre le produit et
  `price * quantity`, reducer : sommer par produit).
