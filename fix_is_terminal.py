#!/usr/bin/env python3
"""
Script pour corriger les erreurs is_terminal dans test_hyperparams_simple.py
"""

# Lire le fichier
with open('test_hyperparams_simple.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Remplacer toutes les occurrences
content = content.replace('env_test.is_terminal(state)', 'state in env_test.terminal_states')

# Écrire le fichier corrigé
with open('test_hyperparams_simple.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("✅ Correction terminée : env_test.is_terminal(state) → state in env_test.terminal_states") 