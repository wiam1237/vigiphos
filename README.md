# 🚀 VIGIPHOS - Système de Gestion d'Incidents (OCP Group)

VIGIPHOS est une application web développée avec le framework **Django (Python)**, conçue spécifiquement pour le **Centre Minier de Khouribga - OCP Group**. Son objectif principal est de centraliser la gestion des incidents techniques, d'optimiser l'affectation des techniciens, d'assurer une traçabilité complète des interventions et de fournir des tableaux de bord statistiques détaillés.

---

## 🎯 **Fonctionnalités Principales**

- **👥 Gestion Multirôle** : Interfaces distinctes et sécurisées pour Administrateurs, Techniciens (Niveaux 1, 2, 3), et Utilisateurs classiques.
- **🛠️ Gestion Complète des Incidents** : Création de tickets avec détails, gestion des priorités (Basse à Urgente) et catégories (Hardware, Software, Réseau, Sécurité). Affectation et traitement par les techniciens avec suivi de statut (Nouveau, En cours, Résolu, Clôturé).
- **🔔 Système de Notifications intelligent** : Alertes automatiques en temps réel lors du changement de statut des incidents, de nouvelles affectations, de messages de contact, et pour les alertes de maintenance. Personnalisé par utilisateur.
- **📊 Tableaux de Bord & Statistiques** : Vues analytiques détaillées pour l'administration et pour les techniciens (taux de résolution, incidents en cours, performances, délais de résolution).
- **🗃️ Gestion des Fichiers & Équipements** : Support d'upload de pièces jointes aux incidents et un catalogue pour gérer différents équipements techniques.
- **✉️ Interface de Contact & Support** : Formulaire de contact avec validation en temps réel avec notifications urgentes directement signalées aux cadres administratifs.

---

## 🛠️ **Technologies Utilisées**

- **Backend** : Django 4.x (Python)
- **Base de Données** : SQLite3 (Environnement de Développement) / PostgreSQL (Recommandé en Production)
- **Frontend** : HTML5, CSS3, JavaScript Vanilla, Bootstrap 5
- **Gestion Statique** : Django Staticfiles
- **Sécurité** : Protection CSRF native par Django, authentification robuste basée sur le modèle RBAC (Role-Based Access Control).

---


## 🔒 **Autorisations et Rôles**

- **Administrateur** : Création/édition/suppression globale, affectation des tickets, config système et vision globale sur les indicateurs de performance.
- **Technicien** : Édite les statuts des tickets qui lui sont assignés, suit ses propres métriques et performances.
- **Utilisateur (Client/Demandeur)** : Crée les tickets d'incident, suit l'évolution et la progression sans pouvoir modifier l'état.

---



*Développé pour OCP Group - Centre Minier de Khouribga.*
