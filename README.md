# knapsack_hackthon_ferox
Partie 1
Question 1 : calculs à la main (cours_3, K = 6, V = 10)
Décision	Poids	Valeur	Verdict
{A, B}	4+3 = 7	7+5 = 12	Invalide (7 > 6)
{A}	4	7	Invalide (7 < 10)
{B, C}	3+3 = 6	5+5 = 10	Valide

Probabilité de succès d'une tentative uniforme :

Si on tire A en premier (1/3) : poids 4, et ni B ni C ne tiennent (7 > 6). La liste est vide, donc échec.
Si on tire B en premier (1/3) : seul C tient encore (A donnerait 7), donc on le prend et on obtient 10, succès.
Si on tire C en premier (1/3) : de même avec B, succès.

P(succès) = 2/3 ≈ 0,667. Vos 900 tentatives (3 graines × 300) devraient donner environ 0,667 ± 0,016.

Question 2 : Ecriture fonction 