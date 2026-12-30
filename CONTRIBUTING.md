# Participer à l'arbre

*English: propose one invention per pull request, with a source and a freely licensed photo from Wikimedia Commons. The moderator (@stevennodock) reviews every request; nothing is merged automatically. You may write in English.*

L'arbre est libre : tout le monde peut proposer une pastille, corriger une date ou améliorer un texte. Un modérateur relit chaque proposition avant de l'ajouter.

## Proposer sans écrire de code

Ouvrez un ticket (« Issues », puis « New issue ») et choisissez « Proposer une invention ». Donnez le nom, la date, une source et une photo libre. Quelqu'un fera le dessin.

## Proposer une modification (« pull request »)

1. Copiez le dépôt chez vous (bouton « Fork »).
2. Dans `index.html`, ajoutez une ligne à la liste `N` :
   `['identifiant','parent','Nom','date','Texte court.',E+'Page_Wikipedia','d'],`
   - `E+` désigne Wikipédia en anglais, `F+` Wikipédia en français ; sinon, écrivez l'adresse complète.
   - `'d'` si la source dit que l'invention vient du parent, `'r'` si c'est votre rapprochement.
   - Laissez la date vide si aucune source ne la donne.
3. Ajoutez la photo dans `images/p/identifiant.jpg` (300 Ko au plus), puis une entrée dans `PHOTO` et une ligne dans `CREDITS.md`.
4. Lancez `python verifier_arbre.py`. Il doit répondre « Arbre valide ».
5. Ouvrez `index.html` et regardez le résultat, puis envoyez votre proposition. **Une invention par proposition.**

## Ce que le modérateur regarde

- C'est bien une glisse, ou une invention qui l'a rendue possible.
- La source existe et dit bien ce que la fiche affirme.
- La photo est libre, avec son auteur et sa licence.
- Le texte est court, exact, et ne fait pas de publicité.
- Rien d'autre n'est modifié dans la page, surtout pas son code.

Il répond de l'une de ces façons : accepté, à corriger, ou refusé avec la raison.

**Les liens rouges** disent ce que le Techno-Dirt a repris d'une invention. Seul son auteur peut les ajouter ou les changer.

## Qui décide

@stevennodock est le seul à pouvoir ajouter une proposition dans ce dépôt. Il peut nommer d'autres modérateurs. Un refus ne vous enlève rien : la licence vous permet de publier votre propre version de l'arbre, aux mêmes conditions.

## Licence de votre apport

Votre apport est placé sous la [Licence Éphénotype 0.4](LICENSE) (article 11). En l'envoyant, vous déclarez avoir le droit de le faire. Un pseudonyme suffit. Dites si une IA vous a aidé. Votre nom, ou votre pseudonyme, entre dans la trace `EPHENOTYPE.yml` de la version suivante.

Chaque nouvelle version est datée et signée par un tag. Les anciennes ne sont jamais réécrites.
